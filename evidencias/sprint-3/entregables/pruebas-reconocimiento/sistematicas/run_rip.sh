#!/usr/bin/env bash
# Exploración sistemática de Vinilos con RIP (TheSoftwareDesignLab, Uniandes).
#
# Uso:   ./run_rip.sh <minutos> [eventos-max] [nombre]
# Ej.:   ./run_rip.sh 60 1000 rip-60min
#
# Requisitos:
#  - RIP compilado en $RIP_HOME (por defecto ../../../RIP) con las adaptaciones descritas en README.md
#  - Emulador encendido, BackVynils en localhost:3000, JDK en $JAVA_BIN y build-tools con aapt.
#  - RIP no admite rutas con caracteres no ASCII, por eso trabaja en $WORK y luego copia los resultados.
# Nota: al terminar, RIP apaga el emulador (adb emu kill).
set -uo pipefail
export MSYS_NO_PATHCONV=1

MINUTES=${1:-60}
EVENTS=${2:-1000}
NAME=${3:-rip-${MINUTES}min}
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
SDK=${ANDROID_HOME:-${LOCALAPPDATA:-}/Android/Sdk}
RIP_HOME=${RIP_HOME:-"$REPO/../RIP"}
JAVA_BIN=${JAVA_BIN:-"/c/Program Files/Android/Android Studio/jbr/bin"}
WORK=${WORK:-/c/Users/User/rip-vinilos}
WORK_WIN=$(cd "$WORK" 2>/dev/null && pwd -W || echo "C:/Users/User/rip-vinilos")
PKG=com.example.misw4203_tsdc_vinilos
API=http://localhost:3000
export PATH="$SDK/platform-tools:$PATH"
export AAPT_LOCATION="$(ls -d "$SDK"/build-tools/* | tail -1)/aapt.exe"

STAMP=$(date +%Y-%m-%d_%H%M)
RUN="${STAMP}_${NAME}"
mkdir -p "$WORK"
APK=$(ls "$HERE"/vinilos-*.apk | tail -1)
cp "$APK" "$WORK/vinilos.apk"
cat > "$WORK/$RUN.json" <<EOF
{
  "apkPath": "$WORK_WIN/vinilos.apk",
  "outputFolder": "$WORK_WIN/resultados/$RUN",
  "isHybrid": false,
  "executionMode": "time",
  "executionParams": { "events": $EVENTS, "time": $MINUTES },
  "usesLogin": false
}
EOF
# Con executionMode "time" RIP se detiene al cumplir los minutos (su tope interno de eventos es 10 000).

snapshot() {
  curl -s -m 10 "$API/albums" | python -c "import json,sys
d=json.load(sys.stdin)
print(json.dumps({'albums':[{'id':a['id'],'name':a['name'],'tracks':len(a['tracks']),'comments':len(a['comments'])} for a in d]},ensure_ascii=False,indent=1))"
}

OUT="$HERE/resultados/$RUN"
mkdir -p "$OUT"
snapshot > "$OUT/backend-antes.json" || { echo "Backend no disponible"; exit 1; }
MODEL=$(adb shell getprop ro.product.model | tr -d '\r')
ANDROID=$(adb shell getprop ro.build.version.release | tr -d '\r')
SDKINT=$(adb shell getprop ro.build.version.sdk | tr -d '\r')
COMMIT=$(cd "$HERE" && git rev-parse --short HEAD)

adb reverse tcp:3000 tcp:3000 >/dev/null
adb shell pm clear $PKG >/dev/null 2>&1
adb shell settings put secure stylus_handwriting_enabled 0

START=$(date +%s)
( cd "$RIP_HOME" && "$JAVA_BIN/java" -cp "build/cls;lib/*" main.RIPBase "$WORK_WIN/$RUN.json" ) > "$OUT/rip.log" 2>&1
RC=$?
END=$(date +%s)

# RIP apaga el emulador al final; el backend sigue disponible
snapshot > "$OUT/backend-despues.json"
cp -r "$WORK/resultados/$RUN/." "$OUT/rip/" 2>/dev/null || mkdir -p "$OUT/rip"
cp "$WORK/$RUN.json" "$OUT/rip_config.json"

STATES=$(grep -ac "New state found" "$OUT/rip.log")
SUMMARY=$(grep -a "EXPLORATION FINISHED" "$OUT/rip.log" | tail -1)
EXC=$(grep -ac "Exception" "$OUT/rip.log")
FATAL=$(grep -c "FATAL EXCEPTION" "$OUT/rip/logcat.txt" 2>/dev/null; true)
ANR=$(grep -c "ANR in $PKG" "$OUT/rip/logcat.txt" 2>/dev/null; true)
cat > "$OUT/resumen.txt" <<EOF
Fecha:              $(date '+%Y-%m-%d %H:%M')
Dispositivo:        $MODEL · Android $ANDROID (API $SDKINT)
App:                $PKG · commit $COMMIT · $(basename "$APK")
Herramienta:        RIP (RIPBase) con adaptaciones para Android 12+
Límite:             $MINUTES min o $EVENTS eventos
Duración real:      $(( (END-START)/60 )) min (código $RC)
Resultado RIP:      ${SUMMARY:-sin línea final}
Estados nuevos:     $STATES
Excepciones en log: $EXC
FATAL EXCEPTION:    $FATAL · ANR: $ANR
EOF
cat "$OUT/resumen.txt"
echo "Evidencias en: $OUT"

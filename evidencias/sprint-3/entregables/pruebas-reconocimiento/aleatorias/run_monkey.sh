#!/usr/bin/env bash
# Pruebas aleatorias de Vinilos con Android Monkey.
#
# Uso:   ./run_monkey.sh <serial-adb> <semilla> [eventos] [throttle-ms]
# Ej.:   ./run_monkey.sh emulator-5554 4203 3000 300
#
# Requisitos: APK de Vinilos instalado, BackVynils escuchando en localhost:3000
# y adb en el PATH o en $ANDROID_HOME/platform-tools.
set -uo pipefail
export MSYS_NO_PATHCONV=1

SERIAL=${1:?serial adb}
SEED=${2:?semilla}
EVENTS=${3:-3000}
THROTTLE=${4:-300}
PKG=com.example.misw4203_tsdc_vinilos
API=http://localhost:3000

SDK=${ANDROID_HOME:-${LOCALAPPDATA:-}/Android/Sdk}
ADB=$(command -v adb || echo "$SDK/platform-tools/adb.exe")
adb_() { "$ADB" -s "$SERIAL" "$@"; }

MODEL=$(adb_ shell getprop ro.product.model | tr -d '\r ')
ANDROID=$(adb_ shell getprop ro.build.version.release | tr -d '\r')
SDKINT=$(adb_ shell getprop ro.build.version.sdk | tr -d '\r')
APPVER=$(adb_ shell dumpsys package $PKG | grep -m1 versionName | tr -d '\r ' | cut -d= -f2)
COMMIT=$(git -C "$(dirname "$0")/../.." rev-parse --short HEAD 2>/dev/null || echo "?")
STAMP=$(date +%Y-%m-%d_%H%M)
OUT="$(dirname "$0")/resultados/${STAMP}_${MODEL}_s${SEED}"
mkdir -p "$OUT"

snapshot() {  # estado del backend: álbumes (con nº de pistas y comentarios) y coleccionistas
  curl -s -m 10 "$API/albums" | python -c "import json,sys
d=json.load(sys.stdin)
print(json.dumps({'albums':[{'id':a['id'],'name':a['name'],'tracks':len(a['tracks']),'comments':len(a['comments'])} for a in d]},ensure_ascii=False,indent=1))"
}

echo "== Vinilos · Monkey · $MODEL (Android $ANDROID) · semilla $SEED · $EVENTS eventos"
snapshot > "$OUT/backend-antes.json" || { echo "Backend no disponible en $API"; exit 1; }

# Estado inicial idéntico en cada corrida: datos de la app borrados y backend accesible
adb_ reverse tcp:3000 tcp:3000 >/dev/null
adb_ shell am force-stop $PKG
adb_ shell pm clear $PKG >/dev/null
adb_ shell svc power stayon true
adb_ shell input keyevent 224                 # encender pantalla
adb_ shell wm dismiss-keyguard >/dev/null 2>&1
adb_ logcat -G 16M >/dev/null 2>&1           # buffer amplio para toda la corrida
adb_ logcat -c

# Captura de pantalla cada 20 s para saber a qué pantallas llegó Monkey
mkdir -p "$OUT/capturas"
( n=0; while true; do sleep 20; n=$((n+1)); adb_ exec-out screencap -p > "$OUT/capturas/$(printf %03d $n).png" 2>/dev/null; done ) &
SHOTS_PID=$!

START=$(date +%s)
adb_ shell monkey -p $PKG -s "$SEED" \
  --throttle "$THROTTLE" \
  --pct-syskeys 0 \
  --monitor-native-crashes \
  -v -v -v "$EVENTS" > "$OUT/monkey.txt" 2>&1
MONKEY_RC=$?
END=$(date +%s)

kill $SHOTS_PID 2>/dev/null; wait $SHOTS_PID 2>/dev/null
sleep 2
adb_ exec-out screencap -p > "$OUT/pantalla-final.png"
adb_ logcat -d -v threadtime > "$OUT/logcat.txt"
adb_ logcat -d -b crash -v threadtime > "$OUT/logcat-crash.txt"
snapshot > "$OUT/backend-despues.json"

# Resumen
INJECTED=$(grep -m1 -o "Events injected: [0-9]*" "$OUT/monkey.txt" | grep -o "[0-9]*$")
FINISHED=$(grep -c "// Monkey finished" "$OUT/monkey.txt")
CRASH=$(grep -c "// CRASH" "$OUT/monkey.txt")
ANR=$(grep -c "// NOT RESPONDING" "$OUT/monkey.txt")
FATAL=$(grep -c "FATAL EXCEPTION" "$OUT/logcat.txt")
ANRLOG=$(grep -c "ANR in $PKG" "$OUT/logcat.txt")
SWITCHES=$(grep -c "// Switch:\|:Switch:" "$OUT/monkey.txt")
cat > "$OUT/resumen.txt" <<EOF
Fecha:               $(date '+%Y-%m-%d %H:%M')
Dispositivo:         $MODEL · Android $ANDROID (API $SDKINT) · $SERIAL
App:                 $PKG $APPVER · commit $COMMIT
Comando:             monkey -p $PKG -s $SEED --throttle $THROTTLE --pct-syskeys 0 --monitor-native-crashes -v -v -v $EVENTS
Eventos solicitados: $EVENTS
Eventos inyectados:  ${INJECTED:-?}
Duración:            $((END-START)) s
Terminó completo:    $([ "$FINISHED" -gt 0 ] && echo sí || echo no) (código $MONKEY_RC)
Cierres (CRASH):     $CRASH  · FATAL EXCEPTION en logcat: $FATAL
ANR:                 $ANR  · ANR en logcat: $ANRLOG
Relanzamientos app:  $SWITCHES
Capturas periódicas: $(ls "$OUT/capturas" | wc -l) (cada 20 s)
EOF
cat "$OUT/resumen.txt"
echo "Evidencias en: $OUT"

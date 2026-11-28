#!/usr/bin/env bash
# Perfilamiento de Vinilos en un dispositivo Android (físico o emulador) conectado por adb.
#
# Requisitos: adb en el PATH, la depuración USB activa y la app ya instalada (APK release).
# En Windows se ejecuta desde Git Bash.
#
# Uso:
#   ./perfilar.sh inicio [recorrido]   Datos del dispositivo, 3 arranques en frío, reinicio de contadores y CPU inicial.
#   (Recorra la app siguiendo el guion del recorrido, a mano o con recorridos.py.)
#   ./perfilar.sh fin [recorrido]      Fluidez, memoria, CPU y captura de pantalla; imprime la fila de resultados.
#
# Variables opcionales:
#   ANDROID_SERIAL=<serial>  dispositivo a usar cuando hay varios conectados.
#   DEVICE_NAME=<nombre>     nombre del dispositivo en los reportes (por defecto, el modelo).
#   OUT_DIR=<carpeta>        carpeta de salida (por defecto ./perfil_<modelo>_<recorrido>/).

set -euo pipefail
export MSYS_NO_PATHCONV=1 # Evita que Git Bash convierta las rutas del teléfono en rutas de Windows.

PKG=com.example.misw4203_tsdc_vinilos
ACTIVITY="$PKG/.MainActivity"
FASE="${1:-}"
RECORRIDO="${2:-app}"

prop() { adb shell getprop "$1" | tr -d '\r'; }

adb get-state >/dev/null 2>&1 || { echo "No hay un dispositivo conectado (adb devices)." >&2; exit 1; }
adb shell pm path "$PKG" >/dev/null 2>&1 || { echo "La app $PKG no está instalada en el dispositivo." >&2; exit 1; }

MODELO="${DEVICE_NAME:-$(prop ro.product.model)}"
DIR="${OUT_DIR:-perfil_${MODELO// /_}_${RECORRIDO}}"
mkdir -p "$DIR"

# PID de la app. En Android 6 pidof devuelve todos los procesos, así que solo se acepta si trae uno.
pid_app() {
  local p
  p=$(adb shell pidof "$PKG" 2>/dev/null | tr -d '\r')
  [[ "$p" =~ ^[0-9]+$ ]] || p=$(adb shell ps -A 2>/dev/null | tr -d '\r' | awk -v k="$PKG" '$NF==k{print $2; exit}')
  [[ "$p" =~ ^[0-9]+$ ]] || p=$(adb shell ps 2>/dev/null | tr -d '\r' | awk -v k="$PKG" '$NF==k{print $2; exit}')
  echo "$p"
}

# Tiempo de CPU del proceso (utime + stime, en ticks) y tiempo de actividad del sistema (s).
cpu_muestra() {
  local p="$1"
  local ticks up
  ticks=$(adb shell cat "/proc/$p/stat" | tr -d '\r' | sed 's/.*) //' | awk '{print $12 + $13}')
  up=$(adb shell cat /proc/uptime | tr -d '\r' | awk '{print $1}')
  echo "$p $ticks $up"
}

case "$FASE" in
  inicio)
    ram_kb=$(adb shell cat /proc/meminfo | awk '/MemTotal/{print $2}')
    {
      echo "Fabricante: $(prop ro.product.manufacturer)"
      echo "Modelo: $MODELO"
      echo "Android: $(prop ro.build.version.release) (API $(prop ro.build.version.sdk))"
      echo "RAM: $(awk -v k="$ram_kb" 'BEGIN{printf "%.1f GB", k/1048576}')"
      echo "Pantalla: $(adb shell wm size | tr -d '\r' | tail -1 | awk '{print $NF}'), densidad $(adb shell wm density | tr -d '\r' | tail -1 | awk '{print $NF}')"
      echo "Versión de la app: $(adb shell dumpsys package "$PKG" | tr -d '\r' | awk -F= '/versionName/{print $2; exit}')"
      echo "Fecha: $(date '+%Y-%m-%d %H:%M')"
    } > "$DIR/dispositivo.txt"
    cat "$DIR/dispositivo.txt"

    : > "$DIR/arranque.txt"
    for i in 1 2 3; do
      adb shell am force-stop "$PKG"
      sleep 2
      t=$(adb shell am start -W -n "$ACTIVITY" | tr -d '\r' | awk -F': ' '/TotalTime/{print $2}')
      echo "$t" >> "$DIR/arranque.txt"
      echo "Arranque en frío $i: ${t} ms"
      sleep 3
    done

    adb shell dumpsys gfxinfo "$PKG" reset >/dev/null
    cpu_muestra "$(pid_app)" > "$DIR/cpu_inicio.txt"
    echo
    echo "Contadores reiniciados. Recorra la app según el guion y luego ejecute:"
    echo "  ./perfilar.sh fin $RECORRIDO"
    ;;

  fin)
    adb shell dumpsys gfxinfo "$PKG" | tr -d '\r' > "$DIR/gfxinfo.txt"
    adb shell dumpsys meminfo "$PKG" | tr -d '\r' > "$DIR/meminfo.txt"
    adb exec-out screencap -p > "$DIR/captura.png"

    # CPU consumida por el proceso entre el reinicio de contadores y el final del recorrido.
    read -r pid0 t0 u0 < "$DIR/cpu_inicio.txt"
    pid1=$(pid_app)
    if [ "$pid1" = "$pid0" ]; then
      read -r _ t1 u1 <<< "$(cpu_muestra "$pid1")"
      hz=$(adb shell getconf CLK_TCK 2>/dev/null | tr -d '\r'); [[ "$hz" =~ ^[0-9]+$ ]] || hz=100
      cpu_s=$(awk -v a="$t0" -v b="$t1" -v h="$hz" 'BEGIN{printf "%.2f", (b-a)/h}')
      dur_s=$(awk -v a="$u0" -v b="$u1" 'BEGIN{printf "%.1f", b-a}')
      cpu_pct=$(awk -v c="$cpu_s" -v d="$dur_s" 'BEGIN{printf "%.1f", (d>0)?100*c/d:0}')
      {
        echo "PID: $pid1"
        echo "Ticks de CPU (utime+stime): $t0 -> $t1 (CLK_TCK=$hz)"
        echo "Tiempo de CPU del proceso: $cpu_s s"
        echo "Duración del recorrido: $dur_s s"
        echo "Uso promedio de CPU: $cpu_pct % de un núcleo"
      } > "$DIR/cpu.txt"
      cpu_txt="$cpu_s s en $dur_s s ($cpu_pct % de un núcleo)"
    else
      echo "El proceso cambió durante el recorrido ($pid0 -> ${pid1:-ninguno})" > "$DIR/cpu.txt"
      cpu_txt="no disponible (el proceso se reinició)"; cpu_pct="?"
    fi

    campo() { awk -F': ' -v k="$1" '$1==k{print $2; exit}' "$DIR/gfxinfo.txt"; }
    kb()    { awk -v k="$1" -v c="$2" 'index($0,k){print $c; exit}' "$DIR/meminfo.txt"; }
    mb()    { awk -v x="${1:-0}" 'BEGIN{printf "%.1f MB", x/1024}'; }

    total_pss=$(kb "TOTAL PSS:" 3); [ -n "$total_pss" ] || total_pss=$(kb "TOTAL:" 2)
    java=$(kb "Java Heap:" 3); native=$(kb "Native Heap:" 3); graficos=$(kb "Graphics:" 2)
    arranque=$(sort -n "$DIR/arranque.txt" 2>/dev/null | sed -n '2p')
    android="$(prop ro.build.version.release) (API $(prop ro.build.version.sdk))"
    p50=$(campo "50th percentile"); p90=$(campo "90th percentile"); p99=$(campo "99th percentile")

    {
      echo "Dispositivo: $MODELO · Android $android"
      echo "Arranque en frío (mediana de 3): ${arranque:-?} ms"
      echo "Memoria total (PSS): $(mb "$total_pss")"
      echo "Java heap: $(mb "$java")"
      echo "Native heap: $(mb "$native")"
      echo "Gráficos: $(mb "$graficos")"
      echo "CPU del proceso durante el recorrido: $cpu_txt"
      echo "Cuadros dibujados: $(campo "Total frames rendered")"
      echo "Cuadros con jank: $(campo "Janky frames")"
      echo "Tiempo por cuadro p50 / p90 / p99: ${p50:--} / ${p90:--} / ${p99:--}"
      echo "Hilo de UI lento: $(campo "Number Slow UI thread")"
      echo "Cargas lentas de imágenes: $(campo "Number Slow bitmap uploads")"
      echo
      echo "Fila para la wiki:"
      echo "| $MODELO | $android | ${arranque:-?} ms | $(mb "$total_pss") | $(mb "$java") | ${cpu_pct} % | $(campo "Janky frames") | ${p50:--} / ${p90:--} / ${p99:--} |"
    } | tee "$DIR/resumen.txt"
    ;;

  *)
    sed -n '2,16p' "$0" | sed 's/^# \{0,1\}//'
    exit 1
    ;;
esac

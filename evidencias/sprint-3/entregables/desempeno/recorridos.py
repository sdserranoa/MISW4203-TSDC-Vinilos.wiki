"""Recorridos automatizados de las 8 historias de usuario de Vinilos para el perfilamiento.

Ubica cada elemento por su texto o su descripción de accesibilidad (el mismo árbol que usa TalkBack),
así que funciona en pantallas de cualquier tamaño y densidad.

Para que la medición no cargue el árbol de accesibilidad mientras se cuentan los cuadros, cada recorrido
se ejecuta en dos fases:
  1. Calibración (sin medir): recorre la app consultando el árbol de la interfaz y guarda las coordenadas.
  2. Medición: ./perfilar.sh inicio, repite 3 veces el recorrido con las coordenadas guardadas
     (solo toques, deslizamientos y texto) y ./perfilar.sh fin.
Al terminar comprueba que la app quedó en la pantalla esperada.

Uso (desde Git Bash o PowerShell, con la app release instalada y el backend en el puerto 3000):
  python recorridos.py <serial> <carpeta_dispositivo> [hu01 hu02 ... | all]
Ejemplo:
  python recorridos.py R5CY41NVALZ samsung-sm-s721b all
"""
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

PKG = "com.example.misw4203_tsdc_vinilos"
AQUI = os.path.dirname(os.path.abspath(__file__))
BASH = os.environ.get("BASH_EXE", r"C:\Program Files\Git\bin\bash.exe")
REPETICIONES = 3

SERIAL = sys.argv[1]
CARPETA = sys.argv[2]
HUS = sys.argv[3:] or ["all"]
os.environ["MSYS_NO_PATHCONV"] = "1"


def adb(*args, binary=False):
    res = subprocess.run(["adb", "-s", SERIAL, *args], capture_output=True)
    return res.stdout if binary else res.stdout.decode("utf-8", "replace")


def tamano_pantalla():
    w, h = re.findall(r"(\d+)x(\d+)", adb("shell", "wm", "size"))[-1]
    return int(w), int(h)


W, H = tamano_pantalla()


def arbol():
    for _ in range(6):
        adb("shell", "uiautomator", "dump", "/sdcard/vinilos_ui.xml")
        xml = adb("exec-out", "cat", "/sdcard/vinilos_ui.xml")
        if xml.strip().startswith("<?xml"):
            nodos = []
            for el in ET.fromstring(xml).iter("node"):
                b = list(map(int, re.findall(r"-?\d+", el.get("bounds", "[0,0][0,0]"))))
                nodos.append((el.get("text", ""), el.get("content-desc", ""), b, el.get("package", "")))
            return nodos
        time.sleep(1)
    raise RuntimeError("No se pudo leer el árbol de la interfaz")


def buscar(patron, n=0, reintentos=6):
    rx = re.compile(patron, re.I)
    for _ in range(reintentos):
        hits = [nd for nd in arbol() if nd[3] == PKG and (rx.search(nd[0]) or rx.search(nd[1]))
                and nd[2][3] > nd[2][1] and nd[2][2] > nd[2][0]]
        if len(hits) > n:
            return hits[n]
        time.sleep(1.5)
    raise RuntimeError(f"No se encontró '{patron}' en pantalla")


def teclado_visible():
    out = adb("shell", "dumpsys", "input_method")
    return "mInputShown=true" in out


# --- Acciones primitivas (las mismas en calibración y en medición) ---

def ejecutar(acc):
    tipo = acc[0]
    if tipo == "tap":
        adb("shell", "input", "tap", str(acc[1]), str(acc[2]))
    elif tipo == "swipe":
        x = W // 2
        y1, y2 = (int(H * 0.72), int(H * 0.32)) if acc[1] == "up" else (int(H * 0.32), int(H * 0.72))
        adb("shell", "input", "swipe", str(x), str(y1), str(x), str(y2), "350")
    elif tipo == "drag":
        # Arrastre lento, sin inercia: recorre siempre la misma distancia (sirve para llegar a un elemento).
        x = W // 2
        y1, y2 = (int(H * 0.66), int(H * 0.40)) if acc[1] == "up" else (int(H * 0.40), int(H * 0.66))
        adb("shell", "input", "swipe", str(x), str(y1), str(x), str(y2), "1500")
    elif tipo == "text":
        adb("shell", "input", "text", acc[1])
    elif tipo == "back":
        adb("shell", "input", "keyevent", "4")
    elif tipo == "hide_kb":
        # Se decide en cada repetición: el teclado no siempre queda abierto igual.
        if teclado_visible():
            adb("shell", "input", "keyevent", "4")
    time.sleep(acc[-1])


# --- Guiones de los recorridos (mismos pasos del Sprint 2) ---
# ("tap", patrón, espera[, n])   ("type", texto, espera)   ("swipe", up|down, espera)
# ("back", espera)  ("hide_kb",)  ("scroll_to", patrón, máx. deslizamientos)

ALBUMES, ARTISTAS, COLECCIONISTAS = r"^Álbumes$", r"^Artistas$", r"^Coleccionistas$"

GUIONES = {
    "hu01": {
        "descripcion": "Abrir catálogo, buscar «Buscando», limpiar búsqueda, desplazarse por la cuadrícula, cambiar a Artistas y volver a Álbumes",
        "pasos": [
            ("tap", r"^Buscar por nombre, género o artista", 1.0),
            ("type", "Buscando", 1.5), ("hide_kb",),
            ("tap", r"^Limpiar búsqueda$", 1.0), ("hide_kb",),
            ("swipe", "up", 1.5), ("swipe", "down", 1.5),
            ("tap", ARTISTAS, 1.5), ("hide_kb",), ("tap", ALBUMES, 1.5), ("hide_kb",),
        ],
        "final": r"Explora \d+ álbum",
    },
    "hu02": {
        "descripcion": "Abrir «Buscando América», desplazarse por las canciones, pestaña Intérpretes, abrir el artista, volver, pestaña Comentarios, desplazarse y regresar al catálogo",
        "pasos": [
            ("tap", r"^Buscando América$", 2.5),
            ("swipe", "up", 1.5), ("swipe", "down", 1.5),
            ("scroll_to", r"^Intérpretes$", 3),
            ("tap", r"^Intérpretes$", 1.0),
            ("scroll_to", r"^Fotografía de Rubén Blades", 3),
            ("tap", r"^Fotografía de Rubén Blades", 2.5),
            ("back", 1.5),
            ("scroll_to", r"^Comentarios$", 3),
            ("tap", r"^Comentarios$", 1.0),
            ("swipe", "up", 1.5),
            ("back", 1.5),
        ],
        "final": r"Explora \d+ álbum",
    },
    "hu03": {
        "descripcion": "Abrir Artistas, alternar los filtros Bandas, Solistas y Todos, buscar «Ruben», limpiar la búsqueda, desplazarse y volver a Álbumes",
        "pasos": [
            ("tap", ARTISTAS, 2.0), ("hide_kb",),
            ("tap", r"^Bandas$", 1.0), ("tap", r"^Solistas$", 1.0), ("tap", r"^Todos$", 1.0),
            ("tap", r"^Buscar artista o banda", 1.0),
            ("type", "Ruben", 1.5), ("hide_kb",),
            ("tap", r"^Limpiar búsqueda de artistas$", 1.0), ("hide_kb",),
            ("swipe", "up", 1.5), ("swipe", "down", 1.5),
            ("tap", ALBUMES, 1.5), ("hide_kb",),
        ],
        "final": r"Explora \d+ álbum",
    },
    "hu04": {
        "descripcion": "Abrir Artistas, entrar al detalle de «Rubén Blades», recorrer biografía y álbumes, abrir el coleccionista seguidor «Manolo Bellon», volver al artista y al catálogo",
        "pasos": [
            ("tap", ARTISTAS, 2.0), ("hide_kb",),
            ("tap", r"^Rubén Blades", 2.5),
            ("swipe", "up", 1.5),
            ("scroll_to", r"^Manolo Bellon$", 6),
            ("tap", r"^Manolo Bellon$", 2.5),
            ("back", 1.5), ("back", 1.5),
            ("tap", ALBUMES, 1.5), ("hide_kb",),
        ],
        "final": r"Explora \d+ álbum",
    },
    "hu05": {
        "descripcion": "Abrir Coleccionistas, buscar «Manolo», limpiar la búsqueda, desplazarse, cambiar a Álbumes y volver a Coleccionistas (restauración de estado)",
        "pasos": [
            ("tap", COLECCIONISTAS, 2.0), ("hide_kb",),
            ("tap", r"^Buscar por nombre…$", 1.0),
            ("type", "Manolo", 1.5), ("hide_kb",),
            ("tap", r"^Limpiar búsqueda de coleccionistas$", 1.0), ("hide_kb",),
            ("swipe", "up", 1.5), ("swipe", "down", 1.5),
            ("tap", ALBUMES, 1.5), ("hide_kb",), ("tap", COLECCIONISTAS, 1.5), ("hide_kb",),
        ],
        "final": r"coleccionistas? registrados?",
    },
    "hu06": {
        "descripcion": "Abrir el detalle de «Manolo Bellon», recorrer las pestañas Álbumes, Artistas y Comentarios desplazándose y volver al listado",
        "pasos": [
            ("tap", COLECCIONISTAS, 2.0), ("hide_kb",),
            ("tap", r"^Manolo Bellon$", 2.5),
            ("swipe", "up", 1.5), ("swipe", "down", 1.5),
            ("tap", r"^Artistas \(\d+\)$", 1.0),
            ("tap", r"^Comentarios \(\d+\)$", 1.0),
            ("swipe", "up", 1.5),
            ("back", 1.5),
        ],
        "final": r"coleccionistas? registrados?",
    },
    "hu07": {
        "descripcion": "Desde el catálogo, abrir Crear álbum con el botón (+), escribir el nombre, desplazarse por el formulario, cancelar y volver al catálogo",
        "pasos": [
            ("tap", r"^Agregar álbum$", 2.0),
            ("tap", r"^Nombre del álbum$", 1.0, 1),
            ("type", "AlbumPrueba", 1.5), ("hide_kb",),
            ("swipe", "up", 1.5), ("swipe", "up", 1.5), ("swipe", "down", 1.5), ("swipe", "down", 1.5),
            # Al cancelar aparece el aviso «Se canceló la creación del álbum» (4 s) sobre el botón (+).
            ("back", 5.5), ("hide_kb",),
        ],
        "final": r"Explora \d+ álbum",
    },
    "hu08": {
        "descripcion": "Abrir un álbum, pulsar «+ Agregar canción», escribir nombre y duración, cancelar y regresar al catálogo",
        "pasos": [
            ("tap", r"^Buscando América$", 2.5),
            ("scroll_to", r"^\+ Agregar canción$", 3),
            ("tap", r"^\+ Agregar canción$", 2.0),
            ("tap", r"^Come Together$", 1.0),
            ("type", "CancionPrueba", 1.0), ("hide_kb",),
            ("tap", r"^MM:SS", 1.0),
            ("type", "0420", 1.0), ("hide_kb",),
            ("back", 1.5), ("back", 1.5), ("hide_kb",),
        ],
        "final": r"Explora \d+ álbum",
    },
}


def visible(patron):
    """Indica si el elemento ya está dentro de la zona útil de la pantalla."""
    try:
        nd = buscar(patron, reintentos=1)
    except RuntimeError:
        return False
    y = (nd[2][1] + nd[2][3]) // 2
    return H * 0.12 < y < H * 0.82


def posicion(patron):
    """'visible', 'arriba' (oculto bajo la barra superior), 'abajo' o 'ausente'."""
    try:
        nd = buscar(patron, reintentos=1)
    except RuntimeError:
        return "ausente", None
    y = (nd[2][1] + nd[2][3]) // 2
    if y < H * 0.12:
        return "arriba", y
    if y > H * 0.82:
        return "abajo", y
    return "visible", y


def calibrar(guion):
    """Recorre una vez consultando el árbol y devuelve las acciones con coordenadas."""
    acciones = []

    def hacer(acc):
        ejecutar(acc)
        acciones.append(acc)

    for paso in guion["pasos"]:
        tipo = paso[0]
        if tipo == "tap":
            n = paso[3] if len(paso) > 3 else 0
            if n == -1:  # último de los elementos que coinciden
                rx = re.compile(paso[1], re.I)
                hits = [nd for nd in arbol() if nd[3] == PKG and (rx.search(nd[0]) or rx.search(nd[1]))]
                if not hits:
                    raise RuntimeError(f"No se encontró '{paso[1]}'")
                nd = hits[-1]
            else:
                nd = buscar(paso[1], n)
            x1, y1, x2, y2 = nd[2]
            hacer(("tap", (x1 + x2) // 2, (y1 + y2) // 2, paso[2]))
        elif tipo == "type":
            hacer(("text", paso[1], paso[2]))
        elif tipo == "hide_kb":
            hacer(("hide_kb", 1.0))
        elif tipo == "swipe":
            hacer(("swipe", paso[1], paso[2]))
        elif tipo == "back":
            hacer(("back", paso[1]))
        elif tipo == "scroll_to":
            y_previa = None
            for _ in range(paso[2] * 2):
                pos, y = posicion(paso[1])
                if pos == "visible":
                    break
                # Final del contenido: el elemento ya no sube más y queda sobre la barra inferior.
                if pos == "abajo" and y == y_previa and y < H * 0.9:
                    break
                y_previa = y
                direccion = "down" if pos == "arriba" else "up"
                hacer(("drag", direccion, 1.5))
            else:
                if posicion(paso[1])[0] != "visible":
                    raise RuntimeError(f"No se alcanzó '{paso[1]}' desplazando")
    return acciones


def bash(cmd, env_extra):
    env = dict(os.environ, ANDROID_SERIAL=SERIAL, **env_extra)
    res = subprocess.run([BASH, "-c", cmd], capture_output=True, text=True, encoding="utf-8",
                         errors="replace", env=env, cwd=AQUI)
    if res.returncode != 0:
        raise RuntimeError(f"Falló '{cmd}': {res.stderr.strip()}")
    return res.stdout


def asegurar_backend():
    """Mantiene el túnel al backend local (se pierde si el USB se reconecta)."""
    adb("reverse", "tcp:3000", "tcp:3000")


def reiniciar_app():
    asegurar_backend()
    adb("shell", "am", "force-stop", PKG)
    time.sleep(2)
    adb("shell", "am", "start", "-W", "-n", f"{PKG}/.MainActivity")
    time.sleep(4)


def perfilar(hu):
    guion = GUIONES[hu]
    salida = os.path.join(CARPETA, f"{hu}-release")
    print(f"\n=== {hu.upper()} en {CARPETA} ===")

    print("-> Calibración (sin medir)")
    reiniciar_app()
    acciones = calibrar(guion)

    asegurar_backend()
    env = {"OUT_DIR": salida.replace("\\", "/")}
    print("-> Inicio: arranques en frío y reinicio de contadores")
    print(bash(f"./perfilar.sh inicio {hu}", env))
    time.sleep(2)

    print(f"-> Recorrido medido ({REPETICIONES} repeticiones, {len(acciones)} acciones cada una)")
    for _ in range(REPETICIONES):
        asegurar_backend()
        for acc in acciones:
            ejecutar(acc)
        time.sleep(1.0)

    print("-> Fin: fluidez, memoria, CPU y captura")
    print(bash(f"./perfilar.sh fin {hu}", env))

    try:
        ok = bool(buscar(guion["final"], reintentos=2))
    except RuntimeError:
        ok = False
    with open(os.path.join(AQUI, salida, "recorrido.txt"), "w", encoding="utf-8") as f:
        f.write(f"Recorrido {hu.upper()}: {guion['descripcion']}\n")
        f.write(f"Repeticiones: {REPETICIONES}\n")
        f.write(f"Pantalla final esperada ({guion['final']}): {'sí' if ok else 'NO'}\n\n")
        f.write("Acciones de cada repetición (calibradas en este dispositivo):\n")
        for acc in acciones:
            f.write(f"  {json.dumps(acc, ensure_ascii=False)}\n")
    print(f"-> Pantalla final correcta: {'sí' if ok else 'NO'}")
    return ok


if __name__ == "__main__":
    lista = list(GUIONES) if HUS == ["all"] else HUS
    resultados = {}
    for hu in lista:
        try:
            resultados[hu] = perfilar(hu)
        except Exception as e:  # noqa: BLE001
            print(f"!! {hu}: {e}")
            resultados[hu] = False
    print("\nResumen:", ", ".join(f"{h}={'ok' if r else 'FALLÓ'}" for h, r in resultados.items()))

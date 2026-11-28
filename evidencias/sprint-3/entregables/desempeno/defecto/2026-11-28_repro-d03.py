"""Reproduce D-03 (foco y teclado en Android 6.0) y guarda capturas.
Uso: python repro_d03.py <serial> <prefijo-capturas>
Caso 1: tocar el buscador del catálogo, cerrar el teclado con Atrás y cambiar a la pestaña Artistas.
Caso 2: abrir Agregar canción, escribir, cancelar y volver al catálogo.
"""
import re
import subprocess
import sys
import time

S, PREF = sys.argv[1], sys.argv[2]
PKG = "com.example.misw4203_tsdc_vinilos"


def adb(*a, binary=False):
    r = subprocess.run(["adb", "-s", S, *a], capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def teclado():
    out = adb("shell", "dumpsys", "input_method")
    m = re.search(r"mInputShown=(\w+)", out)
    return m.group(1) if m else "?"


def nodo(texto, contiene=False):
    adb("shell", "uiautomator", "dump", "/sdcard/u.xml")
    xml = adb("shell", "cat", "/sdcard/u.xml")
    for n in re.findall(r"<node [^>]*>", xml):
        t = re.search(r'text="([^"]*)"', n).group(1)
        d = re.search(r'content-desc="([^"]*)"', n).group(1)
        if (texto in (t, d)) or (contiene and (texto in t or texto in d)):
            x1, y1, x2, y2 = map(int, re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n).groups())
            return (x1 + x2) // 2, (y1 + y2) // 2
    return None


def tocar(texto, contiene=False):
    p = nodo(texto, contiene)
    if not p:
        print("  no encontrado:", texto)
        return False
    adb("shell", "input", "tap", str(p[0]), str(p[1]))
    return True


def captura(nombre):
    open(f"{PREF}-{nombre}.png", "wb").write(adb("exec-out", "screencap", "-p", binary=True))


adb("shell", "am", "force-stop", PKG)
adb("shell", "pm", "clear", PKG)
adb("shell", "am", "start", "-W", "-n", f"{PKG}/.MainActivity")
time.sleep(6)

print("Caso 1")
tocar("Buscar por nombre", contiene=True)
time.sleep(2)
print("  teclado tras tocar el buscador:", teclado())
adb("shell", "input", "keyevent", "4")
time.sleep(2)
print("  teclado tras Atrás:", teclado())
tocar("Artistas")
time.sleep(3)
print("  teclado en Artistas (debe ser false):", teclado())
captura("caso1-artistas")

print("Caso 2")
if teclado() == "true":
    adb("shell", "input", "keyevent", "4")
    time.sleep(1)
tocar("Álbumes")
time.sleep(3)
if teclado() == "true":
    adb("shell", "input", "keyevent", "4")
    time.sleep(1)
tocar("Buscando América")
time.sleep(4)
if not tocar("+ Agregar canción"):
    adb("shell", "input", "swipe", "700", "1800", "700", "900", "300")
    time.sleep(1)
    tocar("+ Agregar canción")
time.sleep(4)
tocar("Come Together")
time.sleep(2)
adb("shell", "input", "text", "Prueba")
time.sleep(1)
print("  teclado escribiendo la canción:", teclado())
adb("shell", "input", "keyevent", "4")
time.sleep(1)
tocar("Cancelar")
time.sleep(3)
adb("shell", "input", "keyevent", "4")
time.sleep(3)
print("  teclado de vuelta en el catálogo (debe ser false):", teclado())
captura("caso2-catalogo")

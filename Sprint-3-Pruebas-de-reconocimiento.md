[Inicio](Home) › [Sprint 3](Sprint-3) › **Pruebas de reconocimiento**

---

# Pruebas de reconocimiento · Sprint 3

Pruebas **aleatorias** con Android Monkey y de **exploración sistemática** con RIP, para buscar cierres inesperados, ANR y problemas de navegación sin seguir un guion previo. Complementan las pruebas E2E automatizadas y manuales: no validan que los datos mostrados sean correctos, sino que la app resista interacciones no previstas.

| Dato | Valor |
|---|---|
| Fecha | 27 de noviembre de 2026 |
| Historias | HU01 a HU08 |
| Versión de la app | `develop`, commit `eea1df9` (APK debug, `versionName` 2.0) |
| Backend | API BackVynils real en Docker (`postgres:16`): 4 álbumes semilla, el álbum *SesionE2E Sprint 2*, 2 artistas y 2 coleccionistas |
| Entorno | Emulador Android Studio «Medium Phone» · Android 17 (API 37) · x86_64 · 1080 × 2400, con acceso al backend por `adb reverse tcp:3000 tcp:3000` |
| Estado inicial | Datos de la app borrados (`adb shell pm clear`) antes de cada corrida |
| Responsable | _(completar)_ |

## Resumen

| Técnica | Herramienta | Corridas | Eventos | Cierres (CRASH) | ANR | Cambios en el backend |
|---|---|:-:|:-:|:-:|:-:|:-:|
| Aleatoria | Android Monkey | 3 semillas | 9000 | 0 | 0 | Ninguno |
| Exploración sistemática | RIP | 3 (1 final válida) | 253 | 0 | 0 | Ninguno |

No se encontraron defectos nuevos. Se confirmaron dos observaciones ya registradas en la [Sesión E2E manual del Sprint 2](Sprint-2-Sesion-E2E-manual#observaciones) (O-01 y O-02).

---

## 1. Pruebas aleatorias · Android Monkey

Monkey viene con el SDK de Android y genera eventos pseudoaleatorios: toques, gestos, desplazamientos, teclas y rotaciones. Con una semilla fija, la misma corrida produce la misma secuencia de eventos.

### Configuración

```bash
adb shell monkey -p com.example.misw4203_tsdc_vinilos -s <semilla> \
  --throttle 300 --pct-syskeys 0 --monitor-native-crashes -v -v -v 3000
```

| Parámetro | Valor | Propósito |
|---|---|---|
| `-p` | `com.example.misw4203_tsdc_vinilos` | Restringe los eventos a la app |
| `-s` | 4203, 4204 y 4205 | Semilla para repetir la secuencia |
| `--throttle` | 300 ms | Pausa entre eventos para que la app alcance a cargar los datos |
| `--pct-syskeys` | 0 | Sin teclas del sistema (inicio, volumen, llamada), que sacan a Monkey de la app |
| `--monitor-native-crashes` | — | Reporta también los cierres de código nativo |
| Eventos | 3000 por corrida | — |

El script [`run_monkey.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/run_monkey.sh) borra los datos de la app, toma capturas cada 20 s, guarda el `logcat` (completo y el buffer de *crash*) y una foto del backend antes y después, y genera un resumen por corrida.

### Resultados

| Semilla | Eventos inyectados | Duración | Cierres (CRASH) | ANR | `FATAL EXCEPTION` en logcat | Cambios en el backend | Resumen · log |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|---|
| 4203 | 3000 de 3000 | 221 s | 0 | 0 | 0 | Ninguno | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4203-resumen.txt) · [monkey](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4203-monkey.txt) |
| 4204 | 3000 de 3000 | 199 s | 0 | 0 | 0 | Ninguno | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4204-resumen.txt) · [monkey](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4204-monkey.txt) |
| 4205 | 3000 de 3000 | 211 s | 0 | 0 | 0 | Ninguno | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4205-resumen.txt) · [monkey](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4205-monkey.txt) |
| | **Total** | **10,5 min** | **0** | **0** | **0** | | |

### Pantallas alcanzadas

Según las capturas periódicas, Monkey llegó al catálogo, al detalle de álbum, a los listados de artistas y coleccionistas y al formulario de crear álbum (HU07). En el formulario escribió valores inválidos y la app mostró las validaciones esperadas («Este campo es obligatorio.», «Ingresa una URL válida…»). No alcanzó los detalles de artista y coleccionista ni el formulario de agregar canción (HU08); esas pantallas se cubren con la exploración sistemática.

| s4203 · Fuera de la app | s4203 · Cargando artistas | s4204 · Búsqueda sin resultados | s4204 · Crear álbum |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4203-captura-003.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4203-captura-009.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4204-captura-005.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4204-captura-006.jpg" width="180"> |

| s4205 · URL inválida | s4205 · Campos obligatorios | s4203 · Final | s4204 · Final | s4205 · Final |
|:-:|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4205-captura-003.jpg" width="150"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4205-captura-008.jpg" width="150"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4203-final.jpg" width="150"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4204-final.jpg" width="150"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/2026-11-27_monkey-s4205-final.jpg" width="150"> |

### Observaciones

- El buffer de *crash* de `logcat` quedó vacío en las 3 corridas.
- Los únicos errores de la app en `logcat` son descargas de Glide canceladas (`StreamResetException: CANCEL`) cuando Monkey abandona una pantalla antes de que cargue la imagen. Es el comportamiento esperado al cancelar la petición, no un defecto.
- `-p` no impide que Monkey abra el panel de notificaciones o vuelva al inicio con gestos del sistema. Monkey regresa a la app con sus eventos de cambio de actividad (entre 12 y 16 por corrida).

---

## 2. Exploración sistemática · RIP

[RIP](https://github.com/TheSoftwareDesignLab/RIP) (The Software Design Lab, Universidad de los Andes) recorre la app de forma automática y metódica. En cada pantalla lee la jerarquía de vistas con `uiautomator`, ejecuta una acción posible (tocar, escribir, desplazar o volver), detecta si llegó a un estado nuevo y continúa desde allí. Como resultado entrega un grafo de estados con la captura de cada pantalla y de cada transición.

### Configuración

```json
{
  "isHybrid": false,
  "executionMode": "time",
  "executionParams": { "time": 60 },
  "usesLogin": false
}
```

Configuración completa: [rip-config.json](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-config.json) · script: [run_rip.sh](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/run_rip.sh)

### Adaptaciones a RIP para Android 17

RIP es de 2018 y su modo base no funciona tal cual en Android 12 o superior. Se compiló con `javac` (JDK 25), porque su Gradle 4.6 no corre con JDK actuales, y se aplicaron cuatro ajustes que no cambian su estrategia de exploración ([parche](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/rip-adaptaciones-android12.patch)):

| # | Problema en Android 17 | Ajuste |
|:-:|---|---|
| 1 | `dumpsys window` ya no expone `mAppTransitionState` y RIP esperaba indefinidamente a que la pantalla quedara quieta | Si el dato no existe, espera 1,5 s |
| 2 | El `adb` actual escribe en stderr mensajes informativos («1 file pulled»), que RIP trataba como error | Se ignoran esos mensajes |
| 3 | Al tocar «Compartir perfil» se abre el selector de Android (`ChooserActivityLauncher`), y RIP lo confundía con la pantalla de inicio | Solo se considera inicio el lanzador real |
| 4 | Cambió el formato de `dumpsys input_method` y RIP fallaba al leer el tipo de un campo de texto | Si no se puede leer, el campo se trata como texto |

RIP tampoco admite rutas con caracteres no ASCII, así que el script trabaja en una carpeta temporal y luego copia los resultados.

### Corridas

| Corrida | Ajustes | Estados | Eventos | Duración | Cómo terminó | Cierres / ANR | Resumen |
|---|:-:|:-:|:-:|:-:|---|:-:|---|
| 1 | 1 y 2 | 11 | 47 | 8 min | RIP confundió el selector de compartir con la pantalla de inicio | 0 / 0 | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-60min-resumen.txt) |
| 2 | 1 a 3 | 19 | 100 | 19 min | Excepción de RIP al leer el tipo de un campo de texto | 0 / 0 | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-60min-v2-resumen.txt) |
| **3** | **1 a 4** | **19** | **106** | **20 min** | **Natural:** agotó las acciones y «atrás» desde el catálogo cerró la app | **0 / 0** | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-60min-v3-resumen.txt) |

Las corridas 1 y 2 terminaron antes por limitaciones de RIP, no de la app. La corrida 3 es la de referencia: 95 transiciones (92 toques y 1 escritura en un campo de texto) entre 19 estados, con 72 conexiones distintas entre ellos ([grafo de estados](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-grafo-estados.json)). Ninguna corrida modificó el backend.

### Cobertura por historia · corrida 3

| Historia | Estados |
|---|---|
| HU01 · Catálogo de álbumes | 1, 4 |
| HU02 · Detalle de álbum | 8, 10, 12, 16, 17, 19 |
| HU03 · Listado de artistas | 3 |
| HU04 · Detalle de artista | 6, 9, 15, 18 |
| HU05 · Listado de coleccionistas | 2 |
| HU06 · Detalle de coleccionista | 5, 11, 14 |
| HU07 · Crear álbum | 7 |
| HU08 · Asociar canción | 13 |

### Estados descubiertos

| 1 · Catálogo (cargando) | 2 · Coleccionistas | 3 · Artistas | 4 · Catálogo, búsqueda |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-01.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-02.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-03.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-04.jpg" width="180"> |

| 5 · Jaime Monsalve · Álbumes | 6 · Queen | 7 · Nuevo Álbum | 8 · *Poeta del pueblo* |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-05.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-06.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-07.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-08.jpg" width="180"> |

| 9 · Queen · En favoritos | 10 · *A Day at the Races* | 11 · Manolo Bellon · Comentarios | 12 · *A Night at the Opera* |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-09.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-10.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-11.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-12.jpg" width="180"> |

| 13 · Agregar Canción | 14 · Manolo Bellon · Álbumes | 15 · Queen · descripción completa | 16 · *A Day at the Races* · Comentarios |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-13.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-14.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-15.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-16.jpg" width="180"> |

| 17 · *Buscando América* | 18 · Rubén Blades | 19 · *A Night at the Opera* · Comentarios |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-17.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-18.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/2026-11-27_rip-estado-19.jpg" width="180"> |

### Observaciones

- Sin cierres inesperados, ANR ni `FATAL EXCEPTION` de la app en ninguna corrida.
- **O-02 (confirmada):** la fotografía de Queen no carga (estados 6, 9 y 15) porque la URL que entrega BackVynils no responde. Es un dato del backend.
- **O-01 (confirmada):** el contador dice «1 reseñas» en los comentarios de *A Night at the Opera* (estado 19).

---

## 3. Limitaciones

- **Un solo dispositivo:** las pruebas se ejecutaron en el emulador Medium Phone (API 37).
- **Monkey** genera eventos sin conocer la app: no garantiza recorrer las 8 historias, pasa mucho tiempo escribiendo en los buscadores y no valida que los datos mostrados sean correctos.
- **RIP** explora una ruta en profundidad y no llena formularios con datos válidos, por lo que no llegó a crear álbumes ni canciones. Esos flujos están cubiertos por las pruebas E2E automatizadas y manuales.
- Al terminar, RIP apaga el emulador (`adb emu kill`).

## 4. Defectos

No se encontraron defectos nuevos, así que no se abrieron issues. Las dos observaciones confirmadas (O-01 y O-02) ya estaban documentadas en la sesión E2E manual del Sprint 2.

## 5. Cómo reproducir

1. Levantar BackVynils con Docker (ver [README](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos#readme)) y encender el emulador.
2. Compilar e instalar el APK: `./gradlew assembleDebug` y `adb install -r app/build/outputs/apk/debug/app-debug.apk`.
3. Pruebas aleatorias, una vez por semilla: `./run_monkey.sh emulator-5554 4203 3000 300`.
4. Exploración sistemática: clonar [RIP](https://github.com/TheSoftwareDesignLab/RIP), aplicar el [parche](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/rip-adaptaciones-android12.patch) (`git apply`), compilar con `javac` usando las librerías commons-io 2.6, jackson-annotations 2.9.0, json-simple 1.1.1, progressbar 0.5.5 y jline 2.12, y ejecutar `./run_rip.sh 60`.

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad) | [Sprint 3](Sprint-3) | [Análisis de desempeño](Sprint-3-Analisis-de-desempeno) |

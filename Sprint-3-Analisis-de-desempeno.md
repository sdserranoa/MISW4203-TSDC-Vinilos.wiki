[Inicio](Home) › [Sprint 3](Sprint-3) › **Análisis de desempeño**

---

# Análisis de desempeño · Sprint 3

El Sprint 3 consolida las **8 historias de usuario** del MVP e incorpora los ajustes de accesibilidad. En esta página se perfila la versión consolidada en un **dispositivo físico** y en dos emuladores, con el método del [Sprint 2](Sprint-2-Analisis-de-desempeno) ampliado con la medición de CPU, para verificar que la versión consolidada se mantiene fluida y estable en un teléfono real, en la versión más reciente de Android y en la versión mínima. Cada historia resume las micro-optimizaciones y buenas prácticas de memoria y de prevención de ANR que aplica, cómo se midió y qué resultados se obtuvieron.

Las buenas prácticas de accesibilidad de cada pantalla están en [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad); en esta página se indican las que también cambian el árbol de la interfaz que se mide.

**Versión evaluada:** rama `develop`, commit `eea1df9` (versión 2.0 de la app). Los emuladores se midieron el 27 de noviembre de 2026 y el Galaxy S24 FE, el 28 de noviembre.

| Historia | Desarrollo | Perfilamiento |
|---|---|---|
| [HU01](#hu01--albumlist) · Consultar catálogo de álbumes | Oliver Rodriguez y David Silva | Oliver Rodriguez |
| [HU02](#hu02--albumdetail) · Consultar la información detallada de un álbum | Andrés Romero y Santiago Serrano | Oliver Rodriguez |
| [HU03](#hu03--artistlist) · Consultar el listado de artistas | David Silva | Oliver Rodriguez |
| [HU04](#hu04--artistdetail) · Consultar el detalle de artistas | Andrés Romero | Oliver Rodriguez |
| [HU05](#hu05--collectorlist) · Consultar el listado de coleccionistas | Oliver Rodriguez | Oliver Rodriguez |
| [HU06](#hu06--collectordetail) · Consultar el detalle de un coleccionista | Oliver Rodriguez | Oliver Rodriguez |
| [HU07](#hu07--albumcreate) · Crear un álbum | Santiago Serrano | Oliver Rodriguez |
| [HU08](#hu08--addtrack) · Asociar tracks con un álbum | David Silva | Oliver Rodriguez |

---

## Método de medición

**1. Compilación.** Se mide la compilación **Release** con optimización R8 activa (`optimization { enable = true }` en `app/build.gradle.kts`), firmada con la llave de depuración del equipo, contra la API real de BackVynils en Docker con base de datos PostgreSQL:

```bash
# Backend: BackVynils en Docker; el dispositivo llega a él por el túnel de adb
adb reverse tcp:3000 tcp:3000

# Release con R8, firmada con la llave de depuración
./gradlew assembleRelease "-Pvinilos.apiBaseUrl=http://localhost:3000/" \
  "-Pandroid.injected.signing.store.file=$HOME/.android/debug.keystore" \
  "-Pandroid.injected.signing.store.password=android" \
  "-Pandroid.injected.signing.key.alias=androiddebugkey" \
  "-Pandroid.injected.signing.key.password=android"
adb install -r app/build/outputs/apk/release/app-release.apk
```

**2. Medición automatizada.** Dos scripts, publicados con la evidencia:

- [`perfilar.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/perfilar.sh) toma las métricas del sistema, igual que en el Sprint 2. En este sprint agrega el **tiempo de CPU** del proceso durante el recorrido y funciona también en Android 6.0.
- [`recorridos.py`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/recorridos.py) ejecuta el recorrido de cada historia. Ubica cada botón, campo o pestaña por su texto o por su descripción de accesibilidad, que es el mismo árbol que lee TalkBack. Por eso el mismo guion funciona en cualquier tamaño y densidad de pantalla, sin coordenadas fijas.

Cada recorrido se mide en dos fases:

1. **Calibración, sin medir.** El script recorre la app una vez leyendo la interfaz y guarda dónde está cada elemento. Así la lectura de la interfaz no se mezcla con los cuadros medidos.
2. **Medición.** `perfilar.sh inicio` hace tres arranques en frío y reinicia los contadores. Luego el recorrido se repite **3 veces** con toques, deslizamientos y texto, y `perfilar.sh fin` guarda las métricas y una captura de pantalla.

Al terminar, el script verifica que la app quedó en la pantalla esperada. Si no quedó ahí, la medición se descarta y se repite.

```bash
python recorridos.py <serial-adb> <carpeta-del-dispositivo> all   # o hu01 hu02 ...
```

| Métrica | Fuente en el dispositivo | Qué indica |
|---|---|---|
| **Arranque en frío** | `am start -W` (`TotalTime`), mediana de 3 arranques forzando el cierre de la app | Latencia hasta que la app dibuja el primer cuadro completo |
| **Memoria PSS, *Java heap* y *native heap*** | `dumpsys meminfo` al terminar el recorrido | Memoria física que ocupa la app |
| **Gráficos (memoria de GPU)** | `dumpsys meminfo` (`Graphics`) | Texturas y búferes de dibujo de la app; forma parte del PSS |
| **CPU del proceso** | `/proc/<pid>/stat` (`utime` + `stime`) al inicio y al final del recorrido | Tiempo de CPU que consumió la app y su uso promedio de un núcleo |
| **Cuadros con *jank*** | `dumpsys gfxinfo`, con los contadores reiniciados antes del recorrido | Cuadros que no se entregaron a tiempo para el refresco de la pantalla |
| **Tiempo por cuadro p50 / p90 / p99** | `dumpsys gfxinfo` | Tiempo de dibujo del 50 %, 90 % y 99 % de los cuadros |
| **Hilo de UI lento** | `dumpsys gfxinfo` (`Number Slow UI thread`) | Cuadros en los que el hilo principal tardó en componer o procesar eventos |
| **Cargas lentas de imágenes** | `dumpsys gfxinfo` (`Number Slow bitmap uploads`) | Cuadros que esperaron a subir imágenes a la GPU |

---

## Dispositivos de prueba evaluados

| Dispositivo | Tipo | Resolución | Densidad | Memoria RAM | Android |
|---|:---:|:---:|:---:|:---:|:---:|
| **Samsung Galaxy S24 FE** (SM-S721B) | Físico | 1080×2340 | 450 dpi | 8 GB | 17 (API 37) |
| **Medium Phone** | Emulador | 1080×2400 | 420 dpi | 4 GB | 17 (API 37) |
| **Nexus 6P** | Emulador | 1440×2560 (2K) | 560 dpi | 2 GB | 6.0 (API 23), versión mínima de la app |

El **Galaxy S24 FE es la referencia de fluidez**. En un emulador, el tiempo de cada cuadro depende del procesador y la GPU del computador que lo ejecuta, así que el *jank* de los emuladores sirve para comparar historias entre sí dentro del mismo emulador, no como valor absoluto. Sus métricas de memoria, CPU y arranque sí muestran cómo se comporta la app en otro tamaño de pantalla y en la versión mínima de Android. Los emuladores no reportan la memoria de gráficos, así que su PSS no incluye esa parte: para comparar con el Galaxy S24 FE hay que restarle a este sus gráficos.

Android 6.0 tiene dos diferencias en sus métricas. Cuenta como *jank* todo cuadro de más de 16 ms (la definición anterior a Android 12) y no reporta el percentil 50, por eso esa celda aparece vacía.

---

## Análisis estático (Android Lint)

Comando: `./gradlew lintDebug` sobre `develop` (commit `eea1df9`). Reporte completo: [2026-11-27_lint-develop.txt](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/2026-11-27_lint-develop.txt).

| Resultado | Sprint 2 | Sprint 3 |
|---|:-:|:-:|
| Errores | 0 | **0** |
| Advertencias | 27 | **27** |
| Advertencias de la categoría *Performance* | 0 | **3** |
| Tamaño del APK release | 2,8 MB (HU01, HU02 y HU04 a HU06) | **3,2 MB** (8 historias) |

| Advertencia | Cantidad | Origen |
|---|:-:|---|
| `NewerVersionAvailable`, `GradleDependency`, `AndroidGradlePluginVersion` | 16 | Versiones de dependencias en `gradle/libs.versions.toml` |
| `UnusedAttribute` | 7 | Ícono de la app (`ic_launcher_foreground.xml`): atributos que Android ignora por debajo de API 24, sin efecto en el funcionamiento |
| `UnusedResources` (*Performance*) | 3 | Recursos que ya no se usan: `drawable/ic_photo_library.xml` y los textos `tracks_sample_button` y `add_track_suggestions_label`. No afectan la ejecución, pero ocupan espacio en el APK |
| `Typos` | 1 | Falso positivo: Lint revisa la ortografía en inglés y marca la palabra «momento» |

Las tres advertencias de código que quedaban en el Sprint 2 (`DefaultLocale`, `ModifierParameter` y `RedundantLabel`) se corrigieron en este sprint, junto con los ajustes de accesibilidad.

---

## Tabla maestra consolidada · Sprint 3

| Historia | Dispositivo | Arranque (mediana) | Memoria PSS | Gráficos | Java heap | CPU (% de un núcleo) | Cuadros con jank | Tiempo por cuadro p50 / p90 / p99 | Hilo de UI lento |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| HU01 · Catálogo de álbumes | Galaxy S24 FE | 168 ms | 108,2 MB | 62,1 MB | 12,0 MB | 15,1 % | 42 (3,29 %) | 5ms / 10ms / 24ms | 36 |
| HU01 · Catálogo de álbumes | Medium Phone | 932 ms | 40,7 MB | - | 8,2 MB | 16,4 % | 197 (26,80 %) | 28ms / 46ms / 109ms | 129 |
| HU01 · Catálogo de álbumes | Nexus 6P | 1082 ms | 43,3 MB | - | 14,0 MB | 7,9 % | 485 (75,19 %) | - / 57ms / 73ms | 315 |
| HU02 · Detalle de álbum | Galaxy S24 FE | 152 ms | 131,2 MB | 66,5 MB | 26,1 MB | 20,7 % | 55 (2,16 %) | 5ms / 7ms / 17ms | 32 |
| HU02 · Detalle de álbum | Medium Phone | 916 ms | 46,1 MB | - | 8,7 MB | 23,6 % | 317 (24,86 %) | 31ms / 48ms / 97ms | 199 |
| HU02 · Detalle de álbum | Nexus 6P | 1390 ms | 47,2 MB | - | 15,4 MB | 10,4 % | 1251 (93,36 %) | - / 53ms / 77ms | 493 |
| HU03 · Listado de artistas | Galaxy S24 FE | 152 ms | 114,6 MB | 52,8 MB | 27,1 MB | 12,0 % | 47 (3,85 %) | 5ms / 7ms / 23ms | 43 |
| HU03 · Listado de artistas | Medium Phone | 1109 ms | 38,8 MB | - | 6,7 MB | 15,8 % | 319 (36,42 %) | 31ms / 46ms / 93ms | 169 |
| HU03 · Listado de artistas | Nexus 6P | 1162 ms | 43,0 MB | - | 14,1 MB | 6,0 % | 593 (75,54 %) | - / 53ms / 65ms | 308 |
| HU04 · Detalle de artista | Galaxy S24 FE | 142 ms | 103,0 MB | 55,0 MB | 10,2 MB | 18,0 % | 53 (3,15 %) | 5ms / 6ms / 27ms | 37 |
| HU04 · Detalle de artista | Medium Phone | 959 ms | 42,2 MB | - | 7,3 MB | 23,8 % | 223 (20,96 %) | 30ms / 48ms / 117ms | 142 |
| HU04 · Detalle de artista | Nexus 6P | 1207 ms | 47,0 MB | - | 15,6 MB | 8,9 % | 755 (95,45 %) | - / 57ms / 77ms | 395 |
| HU05 · Listado de coleccionistas | Galaxy S24 FE | 142 ms | 109,6 MB | 52,3 MB | 24,8 MB | 11,0 % | 42 (4,22 %) | 5ms / 9ms / 24ms | 36 |
| HU05 · Listado de coleccionistas | Medium Phone | 946 ms | 40,7 MB | - | 9,5 MB | 13,5 % | 196 (30,02 %) | 28ms / 48ms / 129ms | 97 |
| HU05 · Listado de coleccionistas | Nexus 6P | 1057 ms | 42,4 MB | - | 14,4 MB | 5,6 % | 421 (74,51 %) | - / 57ms / 69ms | 261 |
| HU06 · Detalle de coleccionista | Galaxy S24 FE | 154 ms | 118,9 MB | 61,8 MB | 23,9 MB | 15,3 % | 36 (2,59 %) | 5ms / 7ms / 20ms | 30 |
| HU06 · Detalle de coleccionista | Medium Phone | 973 ms | 38,5 MB | - | 6,4 MB | 17,7 % | 194 (22,45 %) | 29ms / 44ms / 101ms | 101 |
| HU06 · Detalle de coleccionista | Nexus 6P | 1085 ms | 41,2 MB | - | 13,3 MB | 7,1 % | 732 (74,92 %) | - / 48ms / 61ms | 324 |
| HU07 · Crear un álbum | Galaxy S24 FE | 146 ms | 104,0 MB | 62,5 MB | 8,7 MB | 13,7 % | 42 (2,60 %) | 5ms / 10ms / 17ms | 27 |
| HU07 · Crear un álbum | Medium Phone | 896 ms | 40,1 MB | - | 8,1 MB | 18,6 % | 321 (43,79 %) | 34ms / 57ms / 150ms | 234 |
| HU07 · Crear un álbum | Nexus 6P | 1054 ms | 43,7 MB | - | 14,6 MB | 6,9 % | 736 (78,30 %) | - / 48ms / 77ms | 343 |
| HU08 · Asociar tracks con álbum | Galaxy S24 FE | 172 ms | 112,1 MB | 53,2 MB | 23,8 MB | 20,4 % | 156 (6,92 %) | 5ms / 9ms / 28ms | 97 |
| HU08 · Asociar tracks con álbum | Medium Phone | 1115 ms | 42,9 MB | - | 8,5 MB | 20,6 % | 273 (34,56 %) | 32ms / 61ms / 150ms | 191 |
| HU08 · Asociar tracks con álbum | Nexus 6P | 1490 ms | 45,3 MB | - | 14,5 MB | 7,4 % | 757 (87,92 %) | - / 57ms / 81ms | 370 |

**Resultados en el dispositivo de referencia (Galaxy S24 FE, 120 Hz):**

- **Fluidez.** El *jank* va del 2,2 % (HU02) al 6,9 % (HU08). En las 8 historias la mitad de los cuadros se dibuja en 5 ms y el 90 %, entre 6 y 10 ms, dentro del presupuesto de 8,3 ms por cuadro o muy cerca de él. No hubo cargas lentas de imágenes en ninguna historia.
- **Memoria.** El PSS va de 103 a 131 MB, de los cuales entre 52 y 67 MB son gráficos. Sin esa parte, la app ocupa entre 42 y 65 MB, del mismo orden que en los emuladores (38 a 47 MB), que no reportan la memoria de gráficos.
- **CPU.** Entre el 11 % (HU05) y el 21 % (HU02) de un núcleo durante recorridos de alrededor de un minuto. Las llamadas a la API corren en `Dispatchers.IO` y las transformaciones en `Dispatchers.Default`, así que el hilo principal queda libre para dibujar.
- **Estabilidad.** Los 24 recorridos (8 historias en 3 dispositivos) terminaron en la pantalla esperada. En el teléfono, los registros del sistema no muestran cierres ni ANR de la app.
- **Arranque en frío.** Entre 142 y 172 ms en el teléfono; entre 0,9 y 1,1 s en el Medium Phone y entre 1,05 y 1,49 s en el Nexus 6P con Android 6.0.

**Emuladores.** El *jank* del Medium Phone (21 % a 44 %) y del Nexus 6P (75 % a 95 %) se debe al procesador y a la GPU del computador que los ejecuta: el mismo APK tiene entre 2 % y 7 % en el teléfono. En el Nexus 6P la cifra es todavía mayor porque Android 6.0 cuenta como *jank* todo cuadro de más de 16 ms. Lo que sí confirman los emuladores es que la app recorre las 8 historias sin cierres en la versión más reciente y en la versión mínima de Android, con una memoria estable entre 38 y 47 MB.

---

## HU01 · AlbumList

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | Toda llamada HTTP corre en `Dispatchers.IO` dentro del Service Adapter | `AlbumServiceAdapter.kt` | Que la red bloquee el hilo principal (ANR) |
| 2 | Filtro y cálculo de la página en `Dispatchers.Default`; cada búsqueda cancela el cálculo anterior (`pageJob?.cancel()`) | `AlbumListViewModel.kt` | Bloqueos al escribir en el buscador y trabajo desperdiciado |
| 3 | La página es una vista de la lista filtrada (`subList`), sin copiar elementos | `AlbumListViewModel.pageOf` | Una lista nueva por cada página o búsqueda |
| 4 | `LazyVerticalGrid` con `key` estable y `contentType` en tarjetas, mensaje y paginación | `AlbumListScreen.kt` | Recomponer toda la cuadrícula cuando cambia una parte |
| 5 | Carátulas decodificadas a 600 px con Glide; caché en memoria del tamaño de dos pantallas y 100 MB en disco | `AlbumCard.kt`, `VinilosGlideModule.kt` | Cargar imágenes a resolución completa y descargarlas otra vez |
| 6 | Cada pestaña conserva su estado al cambiar de pestaña (`saveState` / `restoreState`) | `VinilosNavHost.kt` | Repetir la consulta a la API al volver al catálogo |

Detalle técnico de cada optimización: [Sprint 2 · HU01](Sprint-2-Analisis-de-desempeno#hu01--albumlist).

### Análisis dinámico · HU01 (Consultar catálogo de álbumes)

**Recorrido evaluado:** abrir el catálogo, buscar «Buscando», limpiar la búsqueda, desplazarse por la cuadrícula, cambiar a la pestaña Artistas y volver a Álbumes (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 168 ms | 932 ms | 1082 ms |
| **Memoria total (PSS)** | 108,2 MB | 40,7 MB | 43,3 MB |
| **Java heap** | 12,0 MB | 8,2 MB | 14,0 MB |
| **Native heap** | 19,2 MB | 17,6 MB | 8,4 MB |
| **Gráficos (memoria de GPU)** | 62,1 MB | - | - |
| **CPU del proceso durante el recorrido** | 8,6 s en 57 s (15,1 %) | 9,7 s en 59 s (16,4 %) | 5,2 s en 65 s (7,9 %) |
| **Cuadros totales dibujados** | 1275 | 735 | 645 |
| **Cuadros con jank** | 42 (3,29 %) | 197 (26,80 %) | 485 (75,19 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 10ms / 24ms | 28ms / 46ms / 109ms | - / 57ms / 73ms |
| **Cuadros con hilo de UI lento** | 36 | 129 | 315 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 1 | 16 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu01-release/captura.png" width="200" alt="HU01 · Catálogo de álbumes en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu01-release/captura.png" width="200" alt="HU01 · Catálogo de álbumes en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu01-release/captura.png" width="200" alt="HU01 · Catálogo de álbumes en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, que dibuja a 120 Hz (8,3 ms por cuadro), la mitad de los cuadros tarda 5 ms y el 90 %, 10 ms. Solo el 3,3 % tiene *jank* y ninguna carátula tuvo una carga lenta.
- **Memoria.** El PSS es de 108 MB, pero 62 MB son gráficos: las texturas de las carátulas y los búferes de una pantalla de 1080×2340. Sin esa parte, la app ocupa 46 MB, en el mismo rango de los emuladores (41 y 43 MB).
- **CPU.** El recorrido de búsqueda, desplazamiento y cambio de pestaña usa el 15 % de un núcleo durante 57 s. El Medium Phone da un valor parecido (16 %). El Nexus 6P usa menos CPU (8 %) porque alcanza a dibujar la mitad de los cuadros.
- **Arranque.** 168 ms en frío en el teléfono, frente a 0,9 y 1,1 s en los emuladores.

---

## HU02 · AlbumDetail

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | Consulta del álbum en `Dispatchers.IO` desde el Service Adapter | `AlbumServiceAdapter.kt` | Bloquear el hilo principal mientras llega el detalle |
| 2 | Un `ViewModel` por álbum (`key = "album_detail_$albumId"`) y pestaña seleccionada con `rememberSaveable` | `AlbumDetailScreen.kt` | Volver a consultar el álbum o perder la pestaña al regresar de otra pantalla |
| 3 | Al volver de asociar una canción (HU08), el detalle se recarga solo si se agregó una pista (bandera `track_added` en `savedStateHandle`) | `VinilosNavHost.kt` | Recargas innecesarias al cancelar |
| 4 | Fotografías de intérpretes a 180 px y carátula a 700 px | `AlbumDetailScreen.kt` | Bitmaps más grandes que el área donde se dibujan |
| 5 | Sprint 3: pestañas con `selectable` y `Role.Tab`, y filas de canciones con `mergeDescendants` | `AlbumDetailScreen.kt` | Un nodo de accesibilidad por cada texto de la fila; TalkBack lee la fila completa |

Detalle técnico: [Sprint 2 · HU02](Sprint-2-Analisis-de-desempeno#hu02--albumdetail).

### Análisis dinámico · HU02 (Detalle de álbum)

**Recorrido evaluado:** abrir «Buscando América», desplazarse por las canciones, cambiar a la pestaña Intérpretes, abrir el detalle del artista, volver, cambiar a Comentarios, desplazarse y regresar al catálogo (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 152 ms | 916 ms | 1390 ms |
| **Memoria total (PSS)** | 131,2 MB | 46,1 MB | 47,2 MB |
| **Java heap** | 26,1 MB | 8,7 MB | 15,4 MB |
| **Native heap** | 23,3 MB | 21,5 MB | 10,4 MB |
| **Gráficos (memoria de GPU)** | 66,5 MB | - | - |
| **CPU del proceso durante el recorrido** | 13,8 s en 67 s (20,7 %) | 16,0 s en 68 s (23,6 %) | 8,1 s en 77 s (10,4 %) |
| **Cuadros totales dibujados** | 2548 | 1275 | 1340 |
| **Cuadros con jank** | 55 (2,16 %) | 317 (24,86 %) | 1251 (93,36 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 7ms / 17ms | 31ms / 48ms / 97ms | - / 53ms / 77ms |
| **Cuadros con hilo de UI lento** | 32 | 199 | 493 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 0 | 21 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu02-release/captura.png" width="200" alt="HU02 · Detalle de álbum en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu02-release/captura.png" width="200" alt="HU02 · Detalle de álbum en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu02-release/captura.png" width="200" alt="HU02 · Detalle de álbum en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** Es el recorrido más fluido en el Galaxy S24 FE: 2,2 % de *jank*, con el 90 % de los cuadros en 7 ms y el 99 % en 17 ms. Además, es el que más cuadros dibuja (2548), porque recorre las tres pestañas y abre el detalle del artista.
- **Memoria.** El PSS es de 131 MB, con 67 MB de gráficos; sin ellos, 65 MB. El *Java heap* (26 MB) es mayor que en HU01 porque el recorrido carga dos pantallas de detalle; la medición incluye objetos que el recolector de basura aún no había liberado. En los emuladores, el PSS es de 46 y 47 MB.
- **CPU.** El 21 % de un núcleo durante 67 s en el teléfono y el 24 % en el Medium Phone, porque el recorrido carga dos pantallas de detalle.
- **Arranque.** 152 ms en el teléfono.

---

## HU03 · ArtistList

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | Músicos y bandas se consultan **en paralelo** (`async`) y se unen en un solo listado en `Dispatchers.Default` | `ArtistRepository.getArtists` | Sumar las dos latencias de red y transformar las respuestas en el hilo principal |
| 2 | Filtro por tipo y texto, y paginación, en `Dispatchers.Default` con cancelación del cálculo anterior | `ArtistListViewModel.kt` | Bloqueos al cambiar de filtro o escribir rápido |
| 3 | Página como vista `subList` de la lista filtrada | `ArtistListViewModel.pageOf` | Copias de la lista en cada cambio de página |
| 4 | `LazyColumn` con claves estables por tipo (`band_<id>`, `musician_<id>`) y `contentType` | `ArtistListScreen.kt` | Choques de claves entre músicos y bandas con el mismo id, y recomposiciones de toda la lista |
| 5 | Fotografías de artistas decodificadas a 180 px | `ArtistCard.kt` | Bitmaps de resolución completa en la lista |

Detalle técnico: [Sprint 2 · HU03](Sprint-2-Analisis-de-desempeno#hu03--artistlist).

### Análisis dinámico · HU03 (Listado de artistas)

**Recorrido evaluado:** abrir la pestaña Artistas, alternar los filtros «Bandas», «Solistas» y «Todos», buscar «Ruben», limpiar la búsqueda, desplazarse por la lista y volver a Álbumes (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 152 ms | 1109 ms | 1162 ms |
| **Memoria total (PSS)** | 114,6 MB | 38,8 MB | 43,0 MB |
| **Java heap** | 27,1 MB | 6,7 MB | 14,1 MB |
| **Native heap** | 20,4 MB | 17,2 MB | 8,2 MB |
| **Gráficos (memoria de GPU)** | 52,8 MB | - | - |
| **CPU del proceso durante el recorrido** | 8,1 s en 68 s (12,0 %) | 11,1 s en 70 s (15,8 %) | 4,7 s en 79 s (6,0 %) |
| **Cuadros totales dibujados** | 1220 | 876 | 785 |
| **Cuadros con jank** | 47 (3,85 %) | 319 (36,42 %) | 593 (75,54 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 7ms / 23ms | 31ms / 46ms / 93ms | - / 53ms / 65ms |
| **Cuadros con hilo de UI lento** | 43 | 169 | 308 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 7 | 17 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu03-release/captura.png" width="200" alt="HU03 · Listado de artistas en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu03-release/captura.png" width="200" alt="HU03 · Listado de artistas en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu03-release/captura.png" width="200" alt="HU03 · Listado de artistas en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, el 3,9 % de los cuadros tiene *jank* y el 90 % se dibuja en 7 ms. Ninguna fotografía tuvo una carga lenta, porque los avatares se decodifican a 180 px.
- **Memoria.** El PSS es de 115 MB, con 53 MB de gráficos; sin ellos, 62 MB. El *Java heap* (27 MB) incluye objetos de los filtros y búsquedas que el recolector de basura aún no había liberado al medir.
- **CPU.** El 12 % de un núcleo durante 68 s, aunque el recorrido alterna tres filtros y hace una búsqueda. El filtro y la paginación trabajan sobre la lista ya cargada, sin volver a consultar la API.
- **Arranque.** 152 ms en el teléfono.

---

## HU04 · ArtistDetail

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | El detalle de un músico hace **4 consultas en paralelo** (músico, bandas, premios y coleccionistas) y el de una banda, 3; la unión se hace en `Dispatchers.Default` | `ArtistRepository.fetchMusicianDetail`, `fetchBandDetail` | Sumar cuatro latencias de red y cruzar listas en el hilo principal |
| 2 | Modelos y estado marcados con `@Immutable` | `ArtistDetail.kt`, `ArtistDetailUiState.kt` | Que Compose recomponga secciones cuyos datos no cambiaron |
| 3 | Listas horizontales de integrantes, álbumes y coleccionistas con `key` y `contentType` | `ArtistDetailScreen.kt` | Recomponer todo el carrusel al desplazarlo |
| 4 | Fotografía principal y carátulas a 350 px; avatares a 180 px | `ArtistDetailScreen.kt` | Bitmaps más grandes que su área de dibujo |
| 5 | El favorito se alterna en memoria, sin volver a consultar la API | `ArtistDetailViewModel.kt` | Una consulta de red por cada toque |

Detalle técnico: [Sprint 2 · HU04](Sprint-2-Analisis-de-desempeno#hu04--artistdetail).

### Análisis dinámico · HU04 (Detalle de artista)

**Recorrido evaluado:** abrir la pestaña Artistas, entrar al detalle de «Rubén Blades», recorrer la biografía, los álbumes y los premios hasta los coleccionistas que lo siguen, abrir a «Manolo Bellon», volver al artista y al catálogo (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 142 ms | 959 ms | 1207 ms |
| **Memoria total (PSS)** | 103,0 MB | 42,2 MB | 47,0 MB |
| **Java heap** | 10,2 MB | 7,3 MB | 15,6 MB |
| **Native heap** | 22,8 MB | 19,4 MB | 10,0 MB |
| **Gráficos (memoria de GPU)** | 55,0 MB | - | - |
| **CPU del proceso durante el recorrido** | 10,4 s en 58 s (18,0 %) | 16,2 s en 68 s (23,8 %) | 5,7 s en 64 s (8,9 %) |
| **Cuadros totales dibujados** | 1681 | 1064 | 791 |
| **Cuadros con jank** | 53 (3,15 %) | 223 (20,96 %) | 755 (95,45 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 6ms / 27ms | 30ms / 48ms / 117ms | - / 57ms / 77ms |
| **Cuadros con hilo de UI lento** | 37 | 142 | 395 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 8 | 28 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu04-release/captura.png" width="200" alt="HU04 · Detalle de artista en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu04-release/captura.png" width="200" alt="HU04 · Detalle de artista en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu04-release/captura.png" width="200" alt="HU04 · Detalle de artista en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, el 3,2 % de los cuadros tiene *jank*, con el 90 % de los cuadros en 6 ms. El detalle hace cuatro consultas en paralelo antes de mostrarse, y aun así el desplazamiento por biografía, álbumes, premios y coleccionistas no supera ese porcentaje.
- **Memoria.** El PSS es de 103 MB, con 55 MB de gráficos; sin ellos, 48 MB. El *Java heap* es de 10 MB.
- **CPU.** El 18 % de un núcleo durante 58 s en el teléfono y el 24 % en el Medium Phone, que incluyen abrir el detalle de un coleccionista y regresar.
- **Arranque.** 142 ms en el teléfono.

---

## HU05 · CollectorList

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | El listado usa el modelo liviano `CollectorSummary` (id, nombre, correo, cantidad de álbumes e iniciales), creado en `Dispatchers.Default` | `CollectorSummary.kt`, `CollectorRepository.getCollectors` | Mantener en memoria álbumes, comentarios y artistas que el listado no muestra |
| 2 | Filtro por nombre y paginación en `Dispatchers.Default`, con cancelación del cálculo anterior | `CollectorListViewModel.kt` | Bloqueos al escribir en el buscador |
| 3 | Página como vista `subList` | `CollectorListViewModel.pageOf` | Una lista nueva por página |
| 4 | `LazyColumn` con `key` y `contentType` en buscador, encabezado, tarjetas y paginación | `CollectorListScreen.kt` | Recomponer el listado completo al filtrar |
| 5 | El listado se consulta **una sola vez**; la pestaña conserva su `ViewModel` al cambiar de pestaña | `CollectorListViewModel.kt`, `VinilosNavHost.kt` | Una consulta HTTP por letra escrita o por cada regreso a la pestaña |

Detalle técnico: [Sprint 2 · HU05 y HU06](Sprint-2-Analisis-de-desempeno#hu05-y-hu06--coleccionistas).

### Análisis dinámico · HU05 (Listado de coleccionistas)

**Recorrido evaluado:** abrir Coleccionistas, buscar «Manolo», limpiar la búsqueda, desplazarse, cambiar a la pestaña Álbumes y volver a Coleccionistas, que se restaura sin consultar de nuevo la API (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 142 ms | 946 ms | 1057 ms |
| **Memoria total (PSS)** | 109,6 MB | 40,7 MB | 42,4 MB |
| **Java heap** | 24,8 MB | 9,5 MB | 14,4 MB |
| **Native heap** | 18,5 MB | 16,7 MB | 7,5 MB |
| **Gráficos (memoria de GPU)** | 52,3 MB | - | - |
| **CPU del proceso durante el recorrido** | 7,3 s en 67 s (11,0 %) | 9,4 s en 69 s (13,5 %) | 4,2 s en 75 s (5,6 %) |
| **Cuadros totales dibujados** | 996 | 653 | 565 |
| **Cuadros con jank** | 42 (4,22 %) | 196 (30,02 %) | 421 (74,51 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 9ms / 24ms | 28ms / 48ms / 129ms | - / 57ms / 69ms |
| **Cuadros con hilo de UI lento** | 36 | 97 | 261 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 3 | 19 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu05-release/captura.png" width="200" alt="HU05 · Listado de coleccionistas en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu05-release/captura.png" width="200" alt="HU05 · Listado de coleccionistas en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu05-release/captura.png" width="200" alt="HU05 · Listado de coleccionistas en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, el 4,2 % de los cuadros tiene *jank* y el 90 % se dibuja en 9 ms, sin cargas lentas de imágenes.
- **Memoria.** El PSS es de 110 MB, con 52 MB de gráficos; sin ellos, 57 MB. El listado usa el modelo liviano `CollectorSummary`, así que no guarda los álbumes ni los comentarios de cada coleccionista.
- **CPU.** Es la historia que menos CPU usa: el 11 % de un núcleo durante 67 s en el teléfono y el 14 % en el Medium Phone. El listado se consulta una sola vez; al volver a la pestaña, se restaura sin consultar de nuevo la API.
- **Arranque.** 142 ms en el teléfono.

---

## HU06 · CollectorDetail

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | Perfil y álbumes del coleccionista se consultan **en paralelo** (`async`); la unión y la depuración de duplicados (`distinctBy`) se hacen en `Dispatchers.Default` | `CollectorRepository.getCollectorDetail`, `CollectorDetail.kt` | Sumar dos latencias y trabajo de CPU en el hilo principal; claves repetidas en la lista |
| 2 | Un `ViewModel` por coleccionista y pestaña activa con `rememberSaveable`; al reintentar se cancela la carga anterior | `CollectorDetailScreen.kt`, `CollectorDetailViewModel.kt` | Repetir consultas o mezclar resultados de cargas distintas |
| 3 | Una sola `LazyVerticalGrid` para perfil, pestañas, álbumes, artistas y comentarios, con `key` y `contentType` | `CollectorDetailScreen.kt` | Listas anidadas y recomposiciones de toda la pantalla al cambiar de pestaña |
| 4 | Fotografías de artistas favoritos a 168 px | `CollectorDetailScreen.kt` | Bitmaps de resolución completa |
| 5 | Sprint 3: cada estadística del perfil se lee como un solo nodo (`mergeDescendants`) | `CollectorDetailScreen.CollectorStat` | Nodos de accesibilidad separados para el número y la etiqueta |

Detalle técnico: [Sprint 2 · HU05 y HU06](Sprint-2-Analisis-de-desempeno#hu05-y-hu06--coleccionistas).

### Análisis dinámico · HU06 (Detalle de coleccionista)

**Recorrido evaluado:** abrir el detalle de «Manolo Bellon», desplazarse por sus álbumes, cambiar a las pestañas Artistas y Comentarios, desplazarse y volver al listado (3 repeticiones consecutivas).

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 154 ms | 973 ms | 1085 ms |
| **Memoria total (PSS)** | 118,9 MB | 38,5 MB | 41,2 MB |
| **Java heap** | 23,9 MB | 6,4 MB | 13,3 MB |
| **Native heap** | 18,8 MB | 17,0 MB | 7,3 MB |
| **Gráficos (memoria de GPU)** | 61,8 MB | - | - |
| **CPU del proceso durante el recorrido** | 8,4 s en 55 s (15,3 %) | 9,7 s en 55 s (17,7 %) | 4,4 s en 62 s (7,1 %) |
| **Cuadros totales dibujados** | 1392 | 864 | 977 |
| **Cuadros con jank** | 36 (2,59 %) | 194 (22,45 %) | 732 (74,92 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 7ms / 20ms | 29ms / 44ms / 101ms | - / 48ms / 61ms |
| **Cuadros con hilo de UI lento** | 30 | 101 | 324 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 0 | 12 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu06-release/captura.png" width="200" alt="HU06 · Detalle de coleccionista en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu06-release/captura.png" width="200" alt="HU06 · Detalle de coleccionista en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu06-release/captura.png" width="200" alt="HU06 · Detalle de coleccionista en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, el 2,6 % de los cuadros tiene *jank*, con el 90 % de los cuadros en 7 ms y el 99 % en 20 ms, al cambiar entre las pestañas Álbumes, Artistas y Comentarios.
- **Memoria.** El PSS es de 119 MB, con 62 MB de gráficos; sin ellos, 57 MB.
- **CPU.** El 15 % de un núcleo durante 55 s en el teléfono y el 18 % en el Medium Phone. El perfil y los álbumes del coleccionista se consultan en paralelo.
- **Arranque.** 154 ms en el teléfono.

---

## HU07 · AlbumCreate

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | Validación del formulario en memoria; las expresiones regulares se compilan una sola vez a nivel de archivo | `AlbumCreateViewModel.kt` | Compilar expresiones regulares en cada tecla y enviar a la API datos inválidos |
| 2 | La creación (`POST /albums`) corre en `viewModelScope` y en `Dispatchers.IO` | `AlbumCreateViewModel.saveAlbum`, `AlbumServiceAdapter.kt` | Bloquear la interfaz mientras responde la API |
| 3 | La pantalla observa el estado con `collectAsStateWithLifecycle` | `AlbumCreateScreen.kt` | Recolectar estado y recomponer con la app en segundo plano |

Detalle técnico: [Sprint 2 · HU07](Sprint-2-Analisis-de-desempeno#hu07--albumcreate).

### Análisis dinámico · HU07 (Crear un álbum)

**Recorrido evaluado:** desde el catálogo, abrir el formulario con el botón (+), escribir el nombre del álbum, desplazarse por el formulario, cancelar y volver al catálogo (3 repeticiones consecutivas). No se crean álbumes, para no alterar los datos de las demás mediciones.

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 146 ms | 896 ms | 1054 ms |
| **Memoria total (PSS)** | 104,0 MB | 40,1 MB | 43,7 MB |
| **Java heap** | 8,7 MB | 8,1 MB | 14,6 MB |
| **Native heap** | 18,7 MB | 17,1 MB | 7,6 MB |
| **Gráficos (memoria de GPU)** | 62,5 MB | - | - |
| **CPU del proceso durante el recorrido** | 9,7 s en 71 s (13,7 %) | 14,0 s en 75 s (18,6 %) | 5,6 s en 81 s (6,9 %) |
| **Cuadros totales dibujados** | 1616 | 733 | 940 |
| **Cuadros con jank** | 42 (2,60 %) | 321 (43,79 %) | 736 (78,30 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 10ms / 17ms | 34ms / 57ms / 150ms | - / 48ms / 77ms |
| **Cuadros con hilo de UI lento** | 27 | 234 | 343 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 2 | 11 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu07-release/captura.png" width="200" alt="HU07 · Crear un álbum en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu07-release/captura.png" width="200" alt="HU07 · Crear un álbum en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu07-release/captura.png" width="200" alt="HU07 · Crear un álbum en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** En el Galaxy S24 FE, el 2,6 % de los cuadros tiene *jank* y el 99 % se dibuja en 17 ms, aunque el recorrido abre el teclado y escribe en el formulario.
- **Memoria.** Es la historia que menos memoria usa: 104 MB de PSS con 63 MB de gráficos, es decir, 42 MB sin ellos, y 9 MB de *Java heap*. El formulario no carga listas; solo valida los campos en memoria.
- **CPU.** El 14 % de un núcleo durante 71 s en el teléfono. En el Medium Phone sube al 19 % y su *jank* es el más alto de ese emulador (44 %), probablemente por la animación del teclado, que en el emulador depende de la GPU del computador.
- **Arranque.** 146 ms en el teléfono.

---

## HU08 · AddTrack

### Micro-optimizaciones y buenas prácticas

| # | Práctica | Dónde | Qué evita |
|:-:|---|---|---|
| 1 | El estado del formulario calcula si es válido (`isValid`) y el botón de envío solo se habilita entonces | `AddTrackUiState.kt`, `AddTrackScreen.kt` | Peticiones a la API con datos inválidos |
| 2 | La asociación (`POST /albums/{id}/tracks`) corre en `viewModelScope` y en `Dispatchers.IO` | `AddTrackViewModel.submitTrack`, `AlbumServiceAdapter.kt` | Bloquear la interfaz durante el envío |
| 3 | La carátula del encabezado se decodifica a 160 px | `AddTrackScreen.kt` | Un bitmap de resolución completa para una miniatura |
| 4 | Al volver, el detalle del álbum se recarga solo si se agregó la canción (`track_added`) | `VinilosNavHost.kt` | Recargar el detalle al cancelar |

Detalle técnico: [Sprint 2 · HU08](Sprint-2-Analisis-de-desempeno#hu08--addtrack).

### Análisis dinámico · HU08 (Asociar tracks con un álbum)

**Recorrido evaluado:** abrir «Buscando América», pulsar «+ Agregar canción», escribir el nombre y la duración, cancelar y regresar al catálogo (3 repeticiones consecutivas). No se envía la canción, para no alterar los datos de las demás mediciones.

#### Resultados en los 3 dispositivos

| Métrica | Galaxy S24 FE | Medium Phone | Nexus 6P |
|---|:---:|:---:|:---:|
| **Arranque en frío (mediana de 3)** | 172 ms | 1115 ms | 1490 ms |
| **Memoria total (PSS)** | 112,1 MB | 42,9 MB | 45,3 MB |
| **Java heap** | 23,8 MB | 8,5 MB | 14,5 MB |
| **Native heap** | 20,8 MB | 18,9 MB | 9,5 MB |
| **Gráficos (memoria de GPU)** | 53,2 MB | - | - |
| **CPU del proceso durante el recorrido** | 13,7 s en 68 s (20,4 %) | 12,4 s en 60 s (20,6 %) | 5,7 s en 77 s (7,4 %) |
| **Cuadros totales dibujados** | 2254 | 790 | 861 |
| **Cuadros con jank** | 156 (6,92 %) | 273 (34,56 %) | 757 (87,92 %) |
| **Tiempo por cuadro p50 / p90 / p99** | 5ms / 9ms / 28ms | 32ms / 61ms / 150ms | - / 57ms / 81ms |
| **Cuadros con hilo de UI lento** | 97 | 191 | 370 |
| **Cargas lentas de imágenes (*slow bitmaps*)** | 0 | 2 | 6 |

#### Evidencia de ejecución

- **Galaxy S24 FE**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/recorrido.txt)
- **Medium Phone**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/recorrido.txt)
- **Nexus 6P**: [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/meminfo.txt) · [CPU](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/cpu.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/arranque.txt) · [dispositivo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/dispositivo.txt) · [recorrido](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/recorrido.txt)

| Galaxy S24 FE | Medium Phone | Nexus 6P |
|:---:|:---:|:---:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/samsung-sm-s721b/hu08-release/captura.png" width="200" alt="HU08 · Asociar tracks con álbum en Galaxy S24 FE al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/medium-phone/hu08-release/captura.png" width="200" alt="HU08 · Asociar tracks con álbum en Medium Phone al final del recorrido"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/nexus-6p/hu08-release/captura.png" width="200" alt="HU08 · Asociar tracks con álbum en Nexus 6P al final del recorrido"> |

#### Interpretación de resultados

- **Fluidez.** Es el recorrido con más *jank* en el Galaxy S24 FE (6,9 %) y con más cuadros con hilo de UI lento (97). Combina dos navegaciones, la apertura y el cierre del teclado y la escritura en dos campos. Aun así, el 90 % de los cuadros se dibuja en 9 ms y ninguna imagen tuvo una carga lenta.
- **Memoria.** El PSS es de 112 MB, con 53 MB de gráficos; sin ellos, 59 MB. La carátula del encabezado se decodifica a 160 px.
- **CPU.** El 20 % de un núcleo durante 68 s, tanto en el teléfono como en el Medium Phone.
- **Arranque.** 172 ms en el teléfono, el más alto de las 8 historias, pero muy por debajo de un segundo.

---


## Defectos encontrados durante el análisis

### D-03 · En Android 6.0 el buscador de la pantalla destino toma el foco y abre el teclado

| Campo | Detalle |
|---|---|
| **Severidad** | **Baja**: el teclado cubre la mitad inferior de la pantalla hasta que el usuario lo cierra. No se pierden datos y la app no se cierra. |
| **Historias afectadas** | HU01, HU03 y HU05 (pantallas con buscador), al llegar a ellas desde otra pestaña o al volver de HU08 |
| **Entorno** | Emulador Nexus 6P · Android 6.0 (API 23), compilación *release* de `develop` (`eea1df9`) con BackVynils real. No ocurre en el Galaxy S24 FE ni en el Medium Phone (Android 17). |
| **Pasos** | 1. En el catálogo, tocar el buscador y cerrar el teclado con Atrás; el cursor queda en el campo. 2. Tocar la pestaña **Artistas**. También ocurre al cancelar **Agregar canción** y volver al catálogo. |
| **Esperado** | La pantalla destino se muestra sin teclado; el buscador solo toma el foco si el usuario lo toca. |
| **Obtenido** | El buscador de la pantalla destino recibe el foco y se abre el teclado. |
| **Causa** | Antes de Android 9, cuando el elemento enfocado sale de la pantalla, Android entrega el foco al primer elemento enfocable de la ventana. Esa era la vista de Compose, que a su vez enfocaba el buscador de la pantalla nueva. |
| **Corrección** | En `MainActivity`, la vista de Compose queda dentro de un contenedor enfocable (`FOCUS_BEFORE_DESCENDANTS`, sin relevancia para accesibilidad) que recibe ese foco. Los campos siguen enfocándose al tocarlos (PR [#126](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/126)). |
| **Issue asociado** | [#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124) |
| **Estado** | **Corregido y cerrado.** Verificado en el Nexus 6P con el [script de reproducción](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-28_repro-d03.py): el teclado queda cerrado al llegar a Artistas (`mInputShown=false`, antes `true`). Las 22 pruebas E2E pasan en los 3 dispositivos. |

| 1 · Catálogo con el cursor en el buscador | 2 · Artistas con el teclado abierto | 3 · Agregar canción | 4 · De vuelta en el catálogo |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-27_a6-foco-1-albumes-teclado-cerrado.png" width="170" alt="Catálogo en Android 6.0 con el cursor en el buscador"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-27_a6-foco-2-artistas-teclado-abierto.png" width="170" alt="Listado de artistas con el teclado abierto"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-27_a6-foco-3-agregar-cancion.png" width="170" alt="Formulario Agregar canción"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-27_a6-foco-4-catalogo-teclado-abierto.png" width="170" alt="Catálogo con el teclado abierto al volver"> |

| Antes · Android 6.0 | Corregido · Android 6.0 |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-28_a6-d03-antes-artistas.png" width="170" alt="Artistas con el buscador enfocado antes de la corrección"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-28_a6-d03-corregido-artistas.png" width="170" alt="Artistas sin foco ni teclado después de la corrección"> |


### D-04 · La pantalla Agregar canción muestra el título «Nuevo Álbum»

| Campo | Detalle |
|---|---|
| **Severidad** | **Baja**: el formulario funciona, pero la barra superior y TalkBack anuncian el título de otra pantalla. |
| **Historia afectada** | HU08 |
| **Entorno** | Todas las versiones de Android (encontrado en las capturas del recorrido de HU08). |
| **Causa** | El prototipo de HU08 dibuja el formulario como hoja inferior sobre una pantalla titulada «Nuevo Álbum» (diseño de HU07). Al implementarlo como pantalla completa, `add_track_screen_title` quedó con el mismo texto que `album_create_title`. |
| **Corrección** | El título pasa a «Nueva Canción». `AddTrackScreenTest` y `AddTrackFlowE2ETest` ahora verifican el título de la barra superior (PR [#125](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/125)). |
| **Issue asociado** | [#123](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/123) |
| **Estado** | **Corregido y cerrado.** Integrado a `develop` con el PR [#125](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/125). Verificado con la E2E en el Galaxy S24 FE (2 de 2). |

| Antes · Nexus 6P, Android 6.0 | Corregido · Galaxy S24 FE, Android 17 |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-27_a6-foco-3-agregar-cancion.png" width="170" alt="Agregar canción con el título Nuevo Álbum"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/defecto/2026-11-28_s24-d04-corregido-agregar-cancion.png" width="170" alt="Agregar canción con el título Nueva Canción"> |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Pruebas de reconocimiento](Sprint-3-Pruebas-de-reconocimiento) | [Sprint 3](Sprint-3) | [Planeación sprint 3](Sprint3-Planeacion) |

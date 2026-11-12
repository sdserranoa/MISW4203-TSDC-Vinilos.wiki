[Inicio](Home) › [Sprint 2](Sprint-2) › **Análisis de desempeño**

---

# Análisis de desempeño · Sprint 2

El tema de la iteración 2 es el **desempeño**: buenas prácticas de manejo de CPU y memoria, y evaluación de la app con análisis **estático** (Android Lint) y **dinámico** (medición en dispositivo). En esta página cada historia de usuario documenta las micro-optimizaciones que aplicó, cómo se midió y qué resultados se obtuvieron.

| Historia | Responsable | Pull request |
|---|---|---|
| [HU05](#hu05-y-hu06--coleccionistas) · Consultar listado de coleccionistas ([#20](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/20)) | Oliver Rodriguez | [#114](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/114) |
| [HU06](#hu05-y-hu06--coleccionistas) · Consultar la información detallada de coleccionista ([#21](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/21)) | Oliver Rodriguez | [#115](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/115) |

---

## HU05 y HU06 · Coleccionistas

Las dos historias forman el módulo de coleccionistas: el listado con búsqueda y paginación (HU05) y el detalle con perfil, álbumes, artistas favoritos y comentarios (HU06). Comparten el Service Adapter, el repositorio y el modelo, así que se analizan juntas.

### 1. Arquitectura y flujo de hilos

El módulo sigue **MVVM + Repository + Service Adapter**. Cada capa trabaja en el *dispatcher* que le corresponde, de modo que el hilo principal solo dibuja la interfaz:

```
UI (Compose, hilo principal)
  └─ collectAsStateWithLifecycle ← StateFlow ← ViewModel (viewModelScope)
       └─ CollectorRepository ── transformaciones en Dispatchers.Default
            └─ CollectorServiceAdapter ── red en Dispatchers.IO
                 └─ VinilosApiService (Retrofit + OkHttp) → BackVynils
```

| Capa | Archivo | Hilo |
|---|---|---|
| Service Adapter | [`data/network/CollectorServiceAdapter.kt`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/main/java/com/example/misw4203_tsdc_vinilos/data/network/CollectorServiceAdapter.kt) | `Dispatchers.IO` (`withContext`) |
| Repository | [`data/repository/CollectorRepository.kt`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/main/java/com/example/misw4203_tsdc_vinilos/data/repository/CollectorRepository.kt) | `Dispatchers.Default` para mapear y unir datos |
| ViewModel | `ui/screens/collectors/CollectorListViewModel.kt`, `ui/screens/collectordetail/CollectorDetailViewModel.kt` | `viewModelScope`; filtro y paginación en `Dispatchers.Default` |
| UI | `CollectorListScreen.kt`, `CollectorDetailScreen.kt`, `ui/components/CollectorCard.kt` | Principal, solo composición y dibujo |

Los *dispatchers* se inyectan por constructor, así las pruebas de unidad verifican en qué hilo corre cada paso (`CollectorRepositoryTest` usa un `CountingDispatcher` para comprobar que la unión del detalle pasa por `Default`).

### 2. Micro-optimizaciones aplicadas

#### Corrutinas: evitar bloqueos del hilo principal (ANR)

| # | Optimización | Dónde | Qué evita |
|:-:|---|---|---|
| C1 | Toda llamada HTTP se envuelve en `withContext(Dispatchers.IO)` dentro del Service Adapter. | `CollectorServiceAdapter` | Que una consulta lenta bloquee la interfaz, sin depender de que cada llamador recuerde cambiar de hilo. |
| C2 | El detalle hace **dos consultas en paralelo** (`GET /collectors/{id}` y `GET /collectors/{id}/albums`) con `async` dentro de `coroutineScope`. | `CollectorRepository.getCollectorDetail` | Sumar las dos latencias de red: el tiempo de carga es el de la consulta más lenta, no la suma. Si una falla, la otra se cancela. |
| C3 | Mapeo a modelos de UI y unión de datos en `Dispatchers.Default`. | `CollectorRepository` | Trabajo de CPU (recorrer listas, quitar duplicados) en el hilo principal. |
| C4 | Filtro por nombre y cálculo de la página en `Dispatchers.Default`. | `CollectorListViewModel.showPage` | Bloqueos al escribir en el buscador con listas grandes. |
| C5 | Antes de lanzar una búsqueda, cambio de página o recarga, se **cancela el Job anterior** (`pageJob`, `loadJob`). | ViewModels | Trabajo desperdiciado y resultados viejos que sobrescriben a los nuevos cuando el usuario escribe rápido o reintenta. |
| C6 | La UI observa con `collectAsStateWithLifecycle`. | Pantallas | Que la app siga recolectando estado y recomponiendo cuando está en segundo plano. |

#### Memoria

| # | Optimización | Dónde | Qué evita |
|:-:|---|---|---|
| M1 | El listado usa un modelo liviano **`CollectorSummary`** (id, nombre, correo, cantidad de álbumes, iniciales) en vez del `Collector` completo con sus álbumes, comentarios y artistas. | `model/CollectorSummary.kt` | Mantener en memoria grafos de objetos que el listado no muestra. |
| M2 | La página visible es una vista de la lista filtrada (`subList`), sin copiar elementos. | `CollectorListViewModel.pageOf` | Una lista nueva por cada cambio de página. |
| M3 | Las iniciales del avatar se calculan una sola vez al crear el modelo; la `Regex` de espacios se compila una vez a nivel de archivo. | `CollectorSummary`, `CollectorDetail` | Recalcular y compilar la expresión regular en cada recomposición. |
| M4 | Las imágenes de artistas se piden al tamaño en que se dibujan (56 dp); Coil reduce la imagen al decodificarla. | `CollectorDetailScreen` (`FavoritePerformerItem`) | Cargar fotografías a resolución completa en memoria. |
| M5 | Las colecciones del detalle se depuran con `distinctBy { it.id }` al unirlas. | `model/CollectorDetail.kt` | Elementos repetidos en memoria y claves duplicadas en las listas diferidas (que además provocan un cierre de la app). |
| M6 | El ViewModel de cada pestaña se conserva al cambiar de pestaña (`saveState` / `restoreState`). | `navigation/VinilosNavHost.kt` | Repetir las consultas a la API y perder la página o el filtro al volver. |

#### Interfaz (Jetpack Compose)

| # | Optimización | Dónde | Qué evita |
|:-:|---|---|---|
| U1 | Listas diferidas (`LazyColumn`, `LazyVerticalGrid`) con `key` estable y `contentType` en cada elemento. | Listado y detalle | Componer elementos fuera de pantalla; con `contentType` Compose reutiliza nodos del mismo tipo, y con `key` no recompone toda la lista cuando cambia una parte. |
| U2 | Paginación de 10 elementos (`PAGE_SIZE`). | `CollectorListViewModel` | Componer todo el listado de una vez. |
| U3 | Valores derivados con `remember` (estrellas de la calificación, iniciales, pestaña activa). | `CollectorDetailScreen`, `VinilosNavHost` | Recalcular cadenas en cada recomposición. |

#### Red y patrones

| # | Optimización | Dónde | Qué evita |
|:-:|---|---|---|
| R1 | **Service Adapter** explícito (`CollectorServiceAdapter` + `RetrofitCollectorServiceAdapter`), atendiendo la retroalimentación del Sprint 1. | `data/network` | Acoplar el repositorio a Retrofit; permite cambiar o simular la red en pruebas. |
| R2 | El listado se obtiene **una sola vez** y el filtro y la paginación se hacen en memoria. | `CollectorListViewModel` | Una consulta HTTP por cada letra escrita o por cada página. |

### 3. Análisis estático (Android Lint)

Comando: `./gradlew lintDebug` sobre `develop` después de integrar HU05 y HU06. Reporte completo: [2026-11-11_lint-develop.txt](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/2026-11-11_lint-develop.txt).

| Resultado | Valor |
|---|:-:|
| Errores | **0** |
| Advertencias | 27 |
| Advertencias de la categoría *Performance* | **0** |
| Advertencias en archivos de HU05 y HU06 | **0** |

| Advertencia | Cantidad | Origen |
|---|:-:|---|
| `NewerVersionAvailable`, `GradleDependency`, `AndroidGradlePluginVersion` | 16 | Versiones de dependencias en `gradle/libs.versions.toml` |
| `UnusedAttribute` | 7 | Ícono de la app (`ic_launcher_foreground.xml`): atributos que se ignoran por debajo de API 24 sin afectar el funcionamiento |
| `DefaultLocale`, `ModifierParameter` | 2 | `AlbumDetailScreen.kt`, `ArtistDetailScreen.kt` |
| `RedundantLabel` | 1 | `AndroidManifest.xml` |
| `Typos` | 1 | Falso positivo: Lint revisa la ortografía en inglés y marca la palabra «momento» |

### 4. Análisis dinámico

#### Dispositivos y entorno

| Dispositivo | Tipo | Android | Memoria | Uso |
|---|---|---|---|---|
| Samsung Galaxy S24 FE (SM-S721B) | Físico | 16 (API 36) | 8 GB | Mediciones de arranque, memoria y fluidez; recorridos con la API real |
| Nexus 6P | Emulador | 6.0 (API 23, versión mínima de la app) | 2 GB | Compatibilidad con la versión mínima y pruebas E2E |

Backend: BackVynils en Docker; el teléfono accede por `adb reverse tcp:3000 tcp:3000`.

#### Método

Para cada historia se midieron dos compilaciones del mismo código: **debug** (la que usa el equipo al desarrollar) y **release** con R8 activo (`optimization { enable = true }` en `app/build.gradle.kts`), firmada con la llave de depuración solo para poder instalarla en la medición.

| Métrica | Comando | Escenario |
|---|---|---|
| Arranque en frío | `adb shell am start -W -n com.example.misw4203_tsdc_vinilos/.MainActivity` (valor `TotalTime`) | App detenida con `am force-stop` antes de cada arranque |
| Fluidez (*jank* y percentiles de tiempo por cuadro) | `adb shell dumpsys gfxinfo <paquete> reset`, recorrido, luego `dumpsys gfxinfo <paquete>` | **HU05:** abrir Coleccionistas, desplazarse, buscar por nombre y cambiar de página. **HU06:** abrir el detalle, recorrer las pestañas Álbumes, Artistas y Comentarios, y desplazarse |
| Memoria | `adb shell dumpsys meminfo <paquete>` al terminar el recorrido | Mismo recorrido |

#### Resultados · HU05 (listado de coleccionistas)

| Métrica | Debug | Release | Cambio |
|---|:-:|:-:|:-:|
| Arranque en frío | 608 ms | **169 ms** | −72 % |
| Memoria total (PSS) | 150,4 MB | **97,6 MB** | −35 % |
| *Java heap* | 24,4 MB | **15,7 MB** | −36 % |
| Cuadros con *jank* | 4,32 % (84 de 1.944) | **3,08 %** (60 de 1.950) | −1,2 pp |
| Tiempo por cuadro p50 / p90 | 5 ms / 7 ms | **5 ms / 6 ms** | |
| Tiempo por cuadro p99 | 38 ms | **19 ms** | −50 % |
| Tamaño del APK | 14,1 MB | **2,6 MB** | −82 % |

#### Resultados · HU06 (detalle de coleccionista)

| Métrica | Debug | Release | Cambio |
|---|:-:|:-:|:-:|
| Arranque en frío | 695 ms | **169 ms** | −76 % |
| Memoria total (PSS) | 178,4 MB | **102,9 MB** | −42 % |
| *Java heap* | 33,5 MB | **19,4 MB** | −42 % |
| Cuadros con *jank* | 3,31 % (79 de 2.389) | **2,77 %** (67 de 2.419) | −0,5 pp |
| Tiempo por cuadro p50 / p90 | 5 ms / 8 ms | **5 ms / 6 ms** | |
| Tiempo por cuadro p99 | 46 ms | **19 ms** | −59 % |
| Cargas lentas de imágenes (*slow bitmap uploads*) | 0 | **0** | |

#### Interpretación

- **Fluidez.** El 90 % de los cuadros se dibuja en 6 ms o menos en release, muy por debajo de los 16,7 ms que permite una pantalla de 60 Hz. Menos del 3,1 % de los cuadros tiene *jank* en las dos historias, y no hay cargas lentas de imágenes, lo que confirma que las fotografías se decodifican al tamaño que se dibujan (M4).
- **Hilo principal.** Ningún recorrido produjo bloqueos ni ANR: la red, el mapeo, el filtro y la paginación corren fuera del hilo principal (C1 a C4).
- **Memoria.** El detalle (HU06) usa unos 5 MB más que el listado porque mantiene álbumes, artistas y comentarios, y sus imágenes. En release ninguna de las dos pantallas supera los 20 MB de *Java heap*.
- **Debug frente a release.** La compilación debug es depurable (el código no se optimiza igual en tiempo de ejecución) y no aplica R8; por eso arranca unas cuatro veces más lento y usa entre 35 % y 42 % más memoria. Por eso el APK de la entrega del Sprint 2 debe generarse en **release**.

### 5. Defecto encontrado durante el análisis

En el Nexus 6P (pantalla pequeña), la tarjeta del primer artista del detalle de coleccionista quedaba oculta por una franja vacía de unos 48 dp sobre la barra inferior. La causa era que los márgenes de las barras del sistema se sumaban dos veces (el `Scaffold` principal y el de cada pantalla). Afectaba a todas las pantallas de la app.

| Defecto | Corrección | Antes | Después |
|---|---|:-:|:-:|
| [#112 · D-02 Márgenes duplicados de las barras del sistema](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/112) | El `NavHost` marca los márgenes como consumidos con `consumeWindowInsets` (PR [#115](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/115)) | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/defectos/2026-11-09_a6-d02-antes-detalle-coleccionista.jpg" width="220" alt="Antes de la corrección del D-02"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/defectos/2026-11-09_a6-d02-corregido-detalle-coleccionista.jpg" width="220" alt="Después de la corrección del D-02"> |

### 6. Verificación

| Prueba | Resultado |
|---|---|
| Pruebas JVM (unidad, integración y UI con Robolectric en API 23, 26, 34, 35 y 36) | 703 ejecuciones, 0 fallas |
| E2E automatizadas con Compose UI Test (`CollectorFlowE2ETest`, `CollectorDetailE2ETest` y las de álbumes) | 11 de 11, tres corridas en el Samsung (Android 16) y tres en el Nexus 6P (Android 6.0) |
| Recorrido manual con la API real | Listado → detalle → artista favorito → volver, sin errores |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Acta semana 5](Sprint-2-Acta-semana-5) | [Sprint 2](Sprint-2) | [Planeación sprint 2](Sprint2-Planeacion) |

[Inicio](Home) › [Sprint 2](Sprint-2) › **Análisis de desempeño**

---

# Análisis de desempeño · Sprint 2

El tema de la iteración 2 es el **desempeño**: buenas prácticas de manejo de CPU y memoria, y evaluación de la app con análisis **estático** (Android Lint) y **dinámico** (medición en dispositivo). En esta página cada historia de usuario documenta las micro-optimizaciones que aplicó, cómo se midió y qué resultados se obtuvieron.

| Historia | Responsable | Pull request |
|---|---|---|
| [HU05](#hu05-y-hu06--coleccionistas) · Consultar listado de coleccionistas ([#20](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/20)) | Oliver Rodriguez | [#114](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/114) |
| [HU06](#hu05-y-hu06--coleccionistas) · Consultar la información detallada de coleccionista ([#21](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/21)) | Oliver Rodriguez | [#115](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/115) |

---

## Método de medición

Todas las historias se miden igual para que los resultados se puedan comparar.

**1. Compilación.** Se mide la compilación **release**, con R8 activo (`optimization { enable = true }` en `app/build.gradle.kts`), firmada con la llave de depuración del equipo solo para poder instalarla. Para comparar, se mide también la compilación debug.

```bash
# Backend: BackVynils en Docker; el teléfono lo alcanza por USB
adb reverse tcp:3000 tcp:3000

# Release con R8, firmada con la llave de depuración
./gradlew assembleRelease -Pvinilos.apiBaseUrl=http://localhost:3000/ \
  -Pandroid.injected.signing.store.file=$HOME/.android/debug.keystore \
  -Pandroid.injected.signing.store.password=android \
  -Pandroid.injected.signing.key.alias=androiddebugkey \
  -Pandroid.injected.signing.key.password=android
adb install -r app/build/outputs/apk/release/app-release.apk

# Debug, para la comparación
./gradlew assembleDebug -Pvinilos.apiBaseUrl=http://localhost:3000/
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

**2. Medición.** El script [`perfilar.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/perfilar.sh) (Git Bash en Windows) toma las métricas con `adb` y guarda la salida completa como evidencia:

```bash
./perfilar.sh inicio hu05   # datos del dispositivo, 3 arranques en frío, reinicia los contadores de cuadros
# ... recorrer la app ...
./perfilar.sh fin hu05      # fluidez, memoria y captura; imprime el resumen y la fila para la tabla
```

| Métrica | Fuente | Qué indica |
|---|---|---|
| Arranque en frío | `am start -W` (`TotalTime`), mediana de 3 arranques con la app detenida | Tiempo hasta el primer cuadro de la app |
| Cuadros con *jank* y percentiles p50 / p90 / p99 | `dumpsys gfxinfo`, contadores reiniciados antes del recorrido | Fluidez: cuadros que no alcanzaron a dibujarse a tiempo |
| Hilo de UI lento | `dumpsys gfxinfo` | Cuadros retrasados por trabajo en el hilo principal |
| Memoria total (PSS), *Java heap*, *native heap*, gráficos | `dumpsys meminfo` al terminar el recorrido | Consumo de memoria de la app |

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

Medido con el [método común](#método-de-medición) el 11 de noviembre de 2026 sobre `develop` con HU05 y HU06 integradas (commit `a471cd0`), con la API real.

#### Dispositivos

| Dispositivo | Tipo | Android | Memoria | Uso |
|---|---|---|---|---|
| Samsung Galaxy S24 FE (SM-S721B) | Físico | 16 (API 36) | 8 GB | Arranque, memoria y fluidez; recorridos con la API real |
| Nexus 6P | Emulador | 6.0 (API 23, versión mínima de la app) | 2 GB | Compatibilidad con la versión mínima y pruebas E2E |

#### Recorridos

| Recorrido | Pasos (se repiten 3 veces) |
|---|---|
| HU05 | Abrir Coleccionistas, buscar «Manolo», limpiar la búsqueda, desplazarse, cambiar a la pestaña Álbumes y volver a Coleccionistas (la pantalla se restaura sin consultar de nuevo la API) |
| HU06 | Abrir el detalle de cada coleccionista, recorrer las pestañas Álbumes, Artistas y Comentarios desplazándose en cada una, y volver al listado |

#### Resultados · HU05 (listado de coleccionistas)

| Métrica | Debug | Release | Cambio |
|---|:-:|:-:|:-:|
| Arranque en frío (mediana de 3) | 628 ms | **158 ms** | −75 % |
| Memoria total (PSS) | 158,2 MB | **98,2 MB** | −38 % |
| *Java heap* | 19,5 MB | **9,8 MB** | −50 % |
| Cuadros con *jank* | 4,16 % (97 de 2.329) | **3,03 %** (71 de 2.345) | −1,1 pp |
| Tiempo por cuadro p50 / p90 | 6 ms / 10 ms | **6 ms / 10 ms** | = |
| Tiempo por cuadro p99 | 36 ms | **19 ms** | −47 % |
| Cuadros con el hilo de UI lento | 85 | **41** | −52 % |
| Tamaño del APK | 14,1 MB | **2,8 MB** | −80 % |

#### Resultados · HU06 (detalle de coleccionista)

| Métrica | Debug | Release | Cambio |
|---|:-:|:-:|:-:|
| Arranque en frío (mediana de 3) | 628 ms | **150 ms** | −76 % |
| Memoria total (PSS) | 169,7 MB | **111,9 MB** | −34 % |
| *Java heap* | 33,8 MB | **22,6 MB** | −33 % |
| Cuadros con *jank* | 2,18 % (81 de 3.717) | **2,39 %** (90 de 3.769) | ≈ |
| Tiempo por cuadro p50 / p90 | 5 ms / 9 ms | **5 ms / 7 ms** | |
| Tiempo por cuadro p99 | 30 ms | **17 ms** | −43 % |
| Cuadros con el hilo de UI lento | 74 | **58** | −22 % |
| Cargas lentas de imágenes (*slow bitmap uploads*) | 0 | **0** | |

#### Evidencia

Salida completa de cada medición (datos del dispositivo, arranques, `gfxinfo`, `meminfo` y captura al final del recorrido):

| Recorrido | Release | Debug |
|---|---|---|
| HU05 | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-release/meminfo.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-release/arranque.txt) | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-debug/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-debug/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-debug/meminfo.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-debug/arranque.txt) |
| HU06 | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-release/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-release/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-release/meminfo.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-release/arranque.txt) | [resumen](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-debug/resumen.txt) · [gfxinfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-debug/gfxinfo.txt) · [meminfo](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-debug/meminfo.txt) · [arranques](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-debug/arranque.txt) |

| HU05 · release, al final del recorrido | HU06 · release, al final del recorrido |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu05-release/captura.png" width="220" alt="Listado de coleccionistas al final del recorrido de HU05"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/desempeno/samsung-sm-s721b/hu06-release/captura.png" width="220" alt="Detalle de coleccionista al final del recorrido de HU06"> |

#### Interpretación

- **Fluidez.** En release el 90 % de los cuadros se dibuja en 10 ms o menos, por debajo de los 16,7 ms de una pantalla de 60 Hz, y solo entre el 2,4 % y el 3,0 % de los cuadros tiene *jank*, una proporción que Android calcula contra la frecuencia real de la pantalla (hasta 120 Hz en este equipo). No hay cargas lentas de imágenes, lo que confirma que las fotografías se decodifican al tamaño en que se dibujan (M4).
- **Hilo principal.** Ningún recorrido produjo bloqueos ni ANR: la red, el mapeo, el filtro y la paginación corren fuera del hilo principal (C1 a C4). En release los cuadros con el hilo de UI lento bajan a la mitad en HU05.
- **Memoria.** El detalle (HU06) usa unos 14 MB más que el listado porque mantiene álbumes, artistas, comentarios y sus imágenes. En release el *Java heap* se queda por debajo de 23 MB en las dos pantallas, aun después de abrir seis veces el detalle.
- **Debug frente a release.** La compilación debug es depurable (el código no se optimiza igual en tiempo de ejecución) y no aplica R8: arranca unas cuatro veces más lento, usa entre 34 % y 38 % más memoria y duplica el p99 del tiempo por cuadro. El *jank* de HU06 es prácticamente igual en las dos (2,2 % y 2,4 %), porque esa pantalla ya se dibuja dentro del presupuesto de cuadro. Por eso el APK de la entrega del Sprint 2 debe generarse en **release**.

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
---
layout: default
title: "Informe Técnico de Micro-optimizaciones — HU04: Detalle de Artista"
description: "Informe de ingeniería sobre las micro-optimizaciones, concurrencia de corrutinas, gestión de memoria, caché con Glide y pruebas E2E para la HU04, basado en el commit 0d60610."
date: 2026-11-10
author: "Andres Romero"
commit: "0d60610b1fa102ebeb9ccc9fd5f611c3bab11638"
branch: "feature/HU04-detalle-artista"
tags:
  - android
  - jetpack-compose
  - coroutines
  - glide
  - micro-optimizations
  - performance
---

# Informe Técnico de Micro-optimizaciones — HU04: Detalle de Artista

| dato | Detalle |
| :--- | :--- |
| **Historia de Usuario** | **HU04**: Detalle de Artista / Músico y Agrupación Musical |
| **Rama Git** | `feature/HU04-detalle-artista` |
| **Autor** | Andres Romero (`ae.romeror1@uniandes.edu.co`) |

---

## 1. Micro-optimizaciones

### 1.1. Concurrencia de Corrutinas: Consultas Paralelas no Bloqueantes

#### Diagnóstico
Para armar la ficha consolidada de un artista (HU04), la aplicación requiere consultar cuatro endpoints independientes:
1. El detalle del músico o banda (`/musicians/{id}` o `/bands/{id}`).
2. La lista completa de bandas para identificar agrupaciones relacionadas (`/bands`).
3. El catálogo general de galardones (`/prizes`).
4. La lista de coleccionistas para identificar seguidores del artista (`/collectors`).

La ejecución secuencial tradicional generaba una latencia agregada acumulativa:
$$\text{Latencia Total} = T_{\text{artista}} + T_{\text{bandas}} + T_{\text{premios}} + T_{\text{coleccionistas}} = \sum_{i=1}^{4} T_i$$

Se reestructuraron los métodos `fetchMusicianDetail` y `fetchBandDetail` en `ArtistRepository.kt` utilizando `coroutineScope` y llamadas concurrentes con `async`:

```kotlin
// [data/repository/ArtistRepository.kt]
suspend fun getArtistDetail(id: Int, isBandHint: Boolean? = null): ArtistDetail = withContext(ioDispatcher) {
    when (isBandHint) {
        true -> fetchBandDetail(id)
        false -> {
            try { fetchMusicianDetail(id) } catch (_: Exception) { fetchBandDetail(id) }
        }
        null -> {
            try { fetchMusicianDetail(id) } catch (_: Exception) { fetchBandDetail(id) }
        }
    }
}

private suspend fun fetchMusicianDetail(musicianId: Int): ArtistDetail = coroutineScope {
    // Lanzamiento concurrente de las 4 peticiones a la API
    val musicianDeferred = async { serviceAdapter.getMusician(musicianId) }
    val allBandsDeferred = async {
        try { serviceAdapter.getAllBands() } catch (_: Exception) { emptyList() }
    }
    val allPrizesDeferred = async {
        try { serviceAdapter.getPrizes() } catch (_: Exception) { emptyList() }
    }
    val allCollectorsDeferred = async {
        try { serviceAdapter.getCollectors() } catch (_: Exception) { emptyList() }
    }

    // Espera simultánea de resultados
    val musician = musicianDeferred.await()
    val allBands = allBandsDeferred.await()
    val allPrizes = allPrizesDeferred.await()
    val allCollectors = allCollectorsDeferred.await()
    ...
}
```

> [!NOTE]
> **Beneficio:** La latencia percibida se reduce de la suma de tiempos a únicamente el tiempo de la petición más lenta:
> $$\text{Latencia Optimizada} = \max(T_{\text{artista}}, T_{\text{bandas}}, T_{\text{premios}}, T_{\text{coleccionistas}})$$
> Adicionalmente, `withContext(ioDispatcher)` garantiza que ninguna operación de red ni decodificación JSON ocurra en el hilo principal (*Main Thread*).

---

### 1.2. Complejidad Algorítmica $O(1)$ y Eliminación de Listas Intermedias

#### Diagnóstico
En la transformación de respuestas de red al modelo de dominio existían dos ineficiencias computacionales:
1. **Búsqueda lineal anidada $O(M \times P)$:** Para resolver la información descriptiva de cada premio otorgado ($M$), se recorría la lista completa de premios ($P$) con `allPrizes.firstOrNull { it.id == pp.id }`.
2. **Doble colección intermedia:** La búsqueda de bandas relacionadas encadenaba `.filter { ... }.map { ... }`, instanciando dos listas en memoria por cada consulta.

```kotlin
// [data/repository/ArtistRepository.kt]

// 1. Indexación Hash O(1) de premios mediante associateBy
val prizesById = if (allPrizes.isEmpty()) emptyMap() else allPrizes.associateBy { it.id }

val prizes = musician.performerPrizes.map { pp ->
    val prizeInfo = prizesById[pp.id] // Acceso O(1) en tabla Hash
    ArtistPrizeItem(
        id = pp.id,
        name = prizeInfo?.name ?: "Reconocimiento Musical",
        organization = prizeInfo?.organization ?: "",
        premiationDate = pp.premiationDate,
        description = prizeInfo?.description ?: "",
    )
}

// 2. Proyección en un solo paso con mapNotNull (elimina asignaciones intermedias)
val relatedBands = if (allBands.isEmpty()) {
    emptyList()
} else {
    allBands.mapNotNull { band ->
        if (band.musicians.any { it.id == musicianId }) {
            Performer(
                id = band.id,
                name = band.name,
                image = band.image,
                description = band.description,
                creationDate = band.creationDate,
            )
        } else null
    }
}
```

> [!IMPORTANT]
> * **Complejidad de Premios:** Reducida de $O(M \times P)$ a $O(P + M)$.
> * **Consumo de Heap:** Reducción del **50% en las asignaciones de colecciones** al proyectar agrupaciones relacionadas.

---

### 1.3. Estabilidad y Puntos de Salto en Compose (`@Immutable`)

#### Diagnóstico
El compilador de Jetpack Compose clasifica a cualquier clase de datos que contenga propiedades de tipo `List<T>` como **inestable** (*unstable*), debido a que en Kotlin la interfaz `List` puede respaldarse por una implementación mutable en tiempo de ejecución. 

Como consecuencia, composables que recibían `ArtistDetail` o `ArtistDetailUiState` no eran omitibles (*non-skippable*): cada cambio local de estado (como alternar el botón de favoritos o desplegar la biografía) forzaba la recomposición total de la jerarquía de vistas.


```kotlin
// [model/ArtistDetail.kt] y [ui/screens/artistdetail/ArtistDetailUiState.kt]

@Immutable
data class ArtistDetail(
    val id: Int,
    val name: String,
    val image: String = "",
    val description: String = "",
    val birthDate: String = "",
    val creationDate: String = "",
    val isBand: Boolean = creationDate.isNotBlank(),
    val albums: List<Album> = emptyList(),
    val relatedBands: List<Performer> = emptyList(),
    val members: List<Performer> = emptyList(),
    val prizes: List<ArtistPrizeItem> = emptyList(),
    val collectors: List<Collector> = emptyList(),
)

@Immutable
data class ArtistPrizeItem(...)

@Immutable
sealed interface ArtistDetailUiState {
    @Immutable data object Loading : ArtistDetailUiState
    @Immutable data object Error : ArtistDetailUiState
    @Immutable data class Success(
        val artist: ArtistDetail,
        val isFavorite: Boolean = false,
    ) : ArtistDetailUiState
}
```

> [!TIP]
> Al anotar contractualmente los modelos con `@Immutable`, el compilador de Compose genera código de omisión inteligente (*smart recomposition skips*): si las referencias de entrada no han cambiado, Compose reutiliza el resultado previo del slot table sin re-ejecutar el cuerpo del composable.

---

### 1.4. Precompilación de Expresiones Regulares y Valores Precalculados

#### Diagnóstico
La sanitización de URLs de miniaturas de Wikimedia Commons (`/thumb/`) se ejecutaba mediante una expresión regular declarada dentro de un getter dinámico:

```kotlin
// ANTES: Compilaba el autómata de la regex en CADA lectura del getter
val normalizedImage: String
    get() {
        if (image.contains("upload.wikimedia.org") && image.contains("/thumb/")) {
            return image.replace(Regex("/thumb/(.+)/[^/]+$"), "/$1")
        }
        return image
    }
```

Cada lectura compilaba un nuevo `Pattern` de Java. Igualmente, `formattedDate` y `year` realizaban subcadenas (`take(10)` y `take(4)`) recurrentemente.


```kotlin
// [model/ArtistDetail.kt]

// Expresión regular compilada una sola vez a nivel de archivo
private val WIKIMEDIA_THUMB_REGEX = Regex("/thumb/(.+)/[^/]+$")

@Immutable
data class ArtistDetail(...) {
    // Calculado una única vez durante la construcción del modelo
    val normalizedImage: String = if (image.contains("upload.wikimedia.org") && image.contains("/thumb/")) {
        image.replace(WIKIMEDIA_THUMB_REGEX, "/$1")
    } else {
        image
    }

    val dateLabel: String = if (isBand) "Creación" else "Nacimiento"
    val formattedDate: String = (if (isBand) creationDate else birthDate).take(10)
}

@Immutable
data class ArtistPrizeItem(...) {
    val year: String = premiationDate.take(4).ifBlank { "" }
}
```

---

### 1.5. Caching y Remuestreo de Imágenes con Glide (`GlideImage`)

#### Diagnóstico
Las imágenes remotas de artistas y carátulas de discos suelen tener resoluciones nativas de $800 \times 800$ hasta $1600 \times 1200$ píxeles. Decodificar un bitmap ARGB_8888 de $800 \times 800$ píxeles en memoria consume:
$$\text{RAM} = 800 \times 800 \times 4\text{ bytes} \approx 2.56\text{ MB por imagen}$$
Mostrar varios avatares y carátulas simultáneamente podía elevar el consumo del Bitmap Heap por encima de los 30-50 MB en una sola pantalla.


1. **Módulo de Caché en Disco y Memoria (`VinilosGlideModule.kt`)**:
   * Asignación de un caché en disco dedicado de **100 MB** (`vinilos_glide_cache`) mediante `InternalCacheDiskCacheFactory`.
   * Estrategia de caché completa `DiskCacheStrategy.ALL` (almacena tanto el archivo fuente descargado como la versión reescalada).
   * Conexión con `VinilosApi.httpClient` para reutilizar la infraestructura TLS y conexiones OkHttp compartidas.
2. **Componente Composable con Downsampling y Reciclaje (`GlideImage.kt`)**:
   * Downsampling inteligente en decodificación: `DownsampleStrategy.CENTER_INSIDE`.
   * Parámetros `override(overrideWidthPx, overrideHeightPx)`:
     * **Hero Avatar:** $350 \times 350\text{ px}$ ($\approx 0.49\text{ MB}$, ahorro del $\approx 81\%$).
     * **Integrantes de banda:** $180 \times 180\text{ px}$ ($\approx 0.13\text{ MB}$, ahorro del $\approx 95\%$).
     * **Carátulas de vinilos asociados:** $350 \times 350\text{ px}$.
   * **Liberación garantizada en Compose**: Se integró `DisposableEffect(model)` con llamada a `Glide.with(context).clear(target)` en `onDispose`, devolviendo la memoria del bitmap al `LruBitmapPool` inmediatamente cuando el composable se desvincula.

---

### 1.6. Eliminación Segura de Recursos Huérfanos (*Dead Resource Stripping*)

#### Diagnóstico
La auditoría de análisis estático (Android Lint) identificó recursos vectoriales XML y definiciones de colores heredadas de plantillas de Android Studio que no tenían ninguna referencia activa en el proyecto.

#### Implementación
* **Eliminación de Drawables Inutilizados:**
  * `ic_bookmark_border.xml` (9 líneas eliminadas).
  * `ic_clear.xml` (10 líneas eliminadas).
  * `ic_launcher_background.xml` (170 líneas de vectores de fondo eliminadas).
* **Purga de Colores Legados (`res/values/colors.xml`)**:
  * Eliminación de `purple_200`, `purple_500`, `purple_700`, `teal_200`, `teal_700`, `black` y `white`, conservando exclusivamente la paleta oficial del proyecto (`vinilos_background` y tonos ámbar).

> [!NOTE]
> La remoción de recursos no referenciados reduce la tabla de símbolos generada en `R.java`, aligera el empaquetado del APK final y acelera los tiempos de compilación incremental.

---



| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Acta semana 5](Sprint-2-Acta-semana-5) | [Sprint 2](Sprint-2) | [Planeación sprint 2](Sprint2-Planeacion) |

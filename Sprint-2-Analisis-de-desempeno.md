[Inicio](Home) › [Sprint 2](Sprint-2) › **Análisis de desempeño**

---

# Análisis de desempeño · Sprint 2

El tema de la iteración 2 es el **desempeño**: buenas prácticas de manejo de CPU y memoria, y evaluación de la app con análisis **estático** (Android Lint) y **dinámico** (medición en dispositivo). En esta página cada historia de usuario documenta las micro-optimizaciones que aplicó, cómo se midió y qué resultados se obtuvieron.

| Historia | Responsable |
|---|---|
| [HU01](#hu01--albumlist) · Consultar catálogo de álbumes | Oliver Rodriguez y David Silva |
| [HU02](#hu02--albumdetail) · Consultar la información detallada de un álbum | Andrés Romero y Santiago Serrano |
| [HU03](#hu03--artistlist) · Consultar el listado de artistas | David Silva |
| [HU04](#hu04--artistdetail) · Consultar el listado de artistas | Andrés Romero |
| [HU05](#hu05-y-hu06--coleccionistas) · Consultar listado de coleccionistas | Oliver Rodriguez |
| [HU06](#hu05-y-hu06--coleccionistas) · Consultar la información detallada de coleccionista | Oliver Rodriguez |
| [HU07](#hu07--albumcreate) · Crear un álbum | Santiago Serrano |
| [HU08](#hu08--addtrack) · Asociar tracks con un álbum | David Silva |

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

## HU01 · AlbumList
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU01: Consultar catálogo de álbumes


## 1. Resumen

La implementación actual de **AlbumList** aplica el patrón **MVVM + Repository + Service Adapter**, usa **corrutinas** para evitar bloqueos del hilo principal, optimiza el renderizado de listas en Compose y reutiliza la infraestructura de **caché de imágenes con Glide** ya presente en el proyecto. Los cambios documentados respecto a la versión anterior se orientan a reducir trabajo en UI, evitar procesamiento obsoleto y disminuir asignaciones/carga de memoria durante filtrado, paginación y scroll.

---

## 2. Corrutinas, dispatchers y prevención de ANR

### 2.1. Separación de responsabilidades por dispatcher
- **Service Adapter (`RetrofitAlbumServiceAdapter`)**: las operaciones de red se ejecutan en `ioDispatcher` (por defecto `Dispatchers.IO`) mediante `withContext`, evitando I/O en el hilo principal.
  - `getAlbums()`, `getAlbum(id)`, `createAlbum(...)`, `postTrack(...)` delegan a `api` dentro de `withContext(ioDispatcher)`.
- **ViewModel (`AlbumListViewModel`)**: el filtrado y el cálculo de la página se ejecutan en `defaultDispatcher` (inyectable, por defecto `Dispatchers.Default`) mediante `withContext(defaultDispatcher)`.
- **UI**: la pantalla observa `StateFlow<AlbumListUiState>` con `collectAsStateWithLifecycle()` y solo renderiza estado, sin lógica de negocio ni trabajo CPU intensivo.

### 2.2. Carga y recálculo cancelables
- `loadAlbums()` y `showPage()` cancelan el trabajo previo con `pageJob?.cancel()` antes de lanzar una nueva corrutina en `viewModelScope`.
- `onSearchQueryChange(...)` actualiza de inmediato la consulta visible en el estado actual y dispara un recálculo de página 1 en segundo plano, cancelando cálculos anteriores si el usuario sigue escribiendo.
- Se preserva `CancellationException` en la carga (`catch (e: CancellationException) { throw e }`) para respetar el ciclo de vida de corrutinas.

**Beneficio:** se evita bloquear el *Main Thread*, se descarta trabajo obsoleto (búsquedas/paginaciones rápidas) y se reduce consumo innecesario de CPU.

---

## 3. MVVM, Repository y Service Adapter

### 3.1. Capas y responsabilidades
- **View (`AlbumListScreen.kt`)**: composición de UI (`AlbumListContent`, header, buscador, grid, paginación, FAB) basada en `AlbumListUiState`.
- **ViewModel (`AlbumListViewModel.kt`)**: orquesta carga del catálogo, búsqueda, paginación y exposición de estado inmutable desde la perspectiva de la UI (`StateFlow`).
- **Repository (`AlbumRepository.kt`)**: fuente única de datos para la capa de presentación; delega en `AlbumServiceAdapter` (`getAlbums()`, `getAlbum(id)` con fallback a listado, creación y asociación de tracks).
- **Service Adapter (`AlbumServiceAdapter` / `RetrofitAlbumServiceAdapter`)**: abstrae el backend Retrofit/BackVynils y encapsula el dispatcher de I/O.

### 3.2. Estado de UI
- `AlbumListUiState` modela explícitamente `Loading`, `Empty`, `Error` y `Success(...)`.
- `Success` incluye metadatos necesarios para la UI (`albums`, `totalAlbums`, `currentPage`, `totalPages`, `searchQuery`) y propiedades derivadas (`hasPreviousPage`, `hasNextPage`), manteniendo lógica de presentación simple.

---

## 4. Micro-optimizaciones de filtrado, paginación y memoria

### 4.1. Cálculo de página sin copias innecesarias
- `AlbumListViewModel.pageOf(...)` filtra por nombre, género o intérprete (`contains(..., ignoreCase = true)`, `trim`) y calcula `totalPages`/`safePage`.
- La página se expone como **vista** de la lista filtrada con `filtered.subList(fromIndex, toIndex)` en lugar de `drop(...).take(...)`, evitando crear una nueva colección intermedia con los elementos de la página.
- Si no hay resultados, se retorna `Success` con lista vacía y metadatos coherentes (`totalAlbums = 0`, `searchQuery` preservado), permitiendo mostrar el mensaje de “sin resultados” sin estados ambiguos.

### 4.2. Reutilización y estabilidad en listas (Compose)
- `LazyVerticalGrid` conserva estado de scroll con `rememberSaveable(saver = LazyGridState.Saver)` por página (`currentPage`).
- Ítems con claves estables: `items(items = state.albums, key = { it.id }, ...)`.
- `contentType` definido para mejorar reutilización de slots/composables:
  - tarjetas de álbum: `"album"`
  - mensaje de sin resultados: `"message"`
  - bloque de paginación: `"pagination"`

**Beneficio:** menos asignaciones durante el cambio de página/filtrado y mejor comportamiento de reciclaje/recomposición durante scroll y actualizaciones de UI.

---

## 5. Carga y caché de imágenes (Glide)

### 5.1. Uso en catálogo
- `AlbumCard` carga carátulas con `GlideImage`:
  - `model = album.cover`
  - `contentDescription` accesible por álbum
  - `contentScale = ContentScale.Crop`
  - `overrideWidthPx = 600`, `overrideHeightPx = 600` (decodificación acotada al tamaño visual)

### 5.2. Infraestructura de caché y manejo de memoria (`GlideImage`)
- **Caché en disco**: estrategia `DiskCacheStrategy.ALL` (configurable en el componente; usada en tarjetas).
- **Caché en memoria (LRU)** y reutilización de bitmaps gestionadas por Glide.
- **Downsampling**: `DownsampleStrategy.CENTER_INSIDE` y `override(...)` para reducir memoria de bitmaps.
- **Prevención de fugas/carga innecesaria**:
  - ignora modelos nulos o en blanco antes de invocar la canalización de Glide,
  - limpia el target en `DisposableEffect.onDispose` (`Glide.with(context).clear(target)`).
- **Accesibilidad/pruebas**: el contenedor expone `contentDescription` vía semántica en todos los estados (cargando/error/éxito).

> La caché en memoria/disco y la integración con el cliente HTTP compartido se apoyan en la configuración global de Glide del proyecto (`VinilosGlideModule`), de la cual se beneficia `AlbumList` a través de `AlbumCard`.

---

## 6. Impacto esperado

- **Menor riesgo de ANR**: red en `Dispatchers.IO` y filtrado/paginación en `Dispatchers.Default`.
- **UI más responsiva**: cancelación de recálculos obsoletos y actualización inmediata del texto de búsqueda.
- **Menor presión de memoria/GC**: paginación por `subList`, decodificación de imágenes acotada y reciclaje de bitmaps.
- **Mejor rendimiento de scroll/recomposición**: claves estables y `contentType` en `LazyVerticalGrid`.

---

## HU02 · AlbumDetail
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU02: Consultar la información detallada de un álbum

---

## HU03 · ArtistList
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU03: Listado de Artistas

## 1. Resumen

La funcionalidad **ArtistList** implementa el patrón **MVVM + Repository + Service Adapter** con carga concurrente de músicos y bandas, filtrado/paginación fuera del hilo principal y renderizado eficiente en Compose. El consumo de imágenes se apoya en `GlideImage` con downsampling, caché y liberación de recursos, reduciendo memoria y latencia percibida en el catálogo.

## 2. Corrutinas, concurrencia y prevención de ANR

### 2.1. Carga de catálogo en paralelo y mapeo fuera de UI
- **`ArtistRepository.getArtists()`** usa `coroutineScope` + `async` para obtener músicos y bandas en paralelo:
  - `async { serviceAdapter.getMusicians() }`
  - `async { serviceAdapter.getAllBands() }`
- Tras `await()`, la consolidación y transformación a `Performer` se ejecuta en `withContext(defaultDispatcher)` (por defecto `Dispatchers.Default`), evitando trabajo de mapeo en el hilo principal.
- **`RetrofitArtistServiceAdapter`** ejecuta cada llamada de red en `withContext(ioDispatcher)` (`Dispatchers.IO` por defecto), desacoplando I/O de cómputo y UI.

### 2.2. Filtrado y paginación cancelables en el ViewModel
- **`ArtistListViewModel`** inyecta `defaultDispatcher` y mantiene `pageJob` para cancelar recálculos previos:
  - `loadArtists()`, `onFilterTypeChange(...)`, `onSearchQueryChange(...)` y `showPage(...)` cancelan `pageJob` antes de iniciar un nuevo trabajo.
- El filtrado por texto/tipo y el cálculo de la sublista paginada se realizan en `withContext(defaultDispatcher)` (`computePage`).
- `onSearchQueryChange(...)` actualiza el estado visible con la consulta y recalcula la página 1 en background, mejorando respuesta ante escritura rápida.
- Se preserva `CancellationException` en la carga para no interferir con la cancelación estructurada.

**Beneficio:** latencia de carga reducida por concurrencia de red, menor riesgo de ANR y descarte de cómputo obsoleto en interacciones frecuentes (búsqueda/filtros/paginación).
\## 3. MVVM, Repository y Service Adapter

### 3.1. Separación de capas
- **View (`ArtistListScreen.kt`)**: UI declarativa con `Scaffold`, búsqueda, filtros (`ArtistFilterType`), lista paginada y barra de paginación; consume `uiState` vía `collectAsStateWithLifecycle()`.
- **ViewModel (`ArtistListViewModel.kt`)**: estado en `StateFlow<ArtistListUiState>`, control de búsqueda/filtro/paginación y reglas de presentación (p. ej. mensaje vacío contextual).
- **UiState (`ArtistListUiState.kt`)**: `Loading`, `Empty`, `Error`, `Success(...)` con metadatos y flags de navegación (`hasPreviousPage`, `hasNextPage`).
- **Repository (`ArtistRepository.kt`)**: consolida fuentes remotas y aplica transformaciones/ensamblado en `defaultDispatcher`.
- **Service Adapter (`ArtistServiceAdapter` / `RetrofitArtistServiceAdapter`)**: contrato de acceso a API (músicos, bandas, premios, coleccionistas) y ejecución en `Dispatchers.IO`.

### 3.2. Modelado para consumo eficiente en UI
- El catálogo se maneja como `List<Performer>` unificado (músicos y bandas), simplificando el renderizado y el filtrado.
- `Performer` incluye propiedades derivadas (`isBand`, `performerType`, `featuredAlbum`, `year`, `shortDescription`) que evitan repetir lógica de presentación en la vista.

## 4. Micro-optimizaciones de filtrado, paginación y listas

### 4.1. Paginación por vista (`subList`)
- `pageOf(...)` calcula filtrado y paginación en una función pura de apoyo:
  - filtro por tipo (`ALL`, `BANDS`, `MUSICIANS`) y por nombre (`trim`, `contains(ignoreCase = true)`),
  - cálculo de `totalPages` y página segura,
  - retorno de la página con `filtered.subList(fromIndex, min(fromIndex + PAGE_SIZE, filtered.size))`, evitando copias de los elementos mostrados.

### 4.2. `LazyColumn` con claves y tipos de contenido
- `ArtistListContent` usa `LazyColumn` con estado `rememberSaveable(saver = LazyListState.Saver)`.
- Elementos con `contentType` para reutilización: `"artist"`, `"empty"`, `"pagination"`.
- Ítems de artista con clave estable: `items(items = state.artists, key = { it.id }, contentType = { "artist" })`.
- Cambio de página ejecuta scroll al inicio (`listState.scrollToItem(0)`), evitando estados de scroll inconsistentes.

**Beneficio:** menor presión de memoria en paginación y mejor reciclaje/rendimiento de composición en listas.

## 5. Optimización de imágenes y caché (Glide)

### 5.1. Tarjetas de artista (`ArtistCard`)
- Las imágenes se cargan con `GlideImage` usando el retrato normalizado del artista (`performer.normalizedImage`).
- Se solicita decodificación acotada: `overrideWidthPx = 240`, `overrideHeightPx = 240`, adecuada al tamaño del avatar circular en la tarjeta.
- Se proveen `placeholderRes` y `errorRes` específicos, evitando estados visuales inconsistentes durante carga/fallo.

### 5.2. Componente `GlideImage` y prevención de fugas
- Uso de caché de Glide (memoria LRU y disco, estrategia por defecto `DiskCacheStrategy.ALL`).
- `DownsampleStrategy.CENTER_INSIDE` + `override(...)` para reducir tamaño de bitmaps en memoria.
- `DisposableEffect` limpia el target al desmontar el composable (`Glide.with(context).clear(target)`), ayudando a reciclar recursos.
- Filtrado temprano de `model` nulo/vacío para no invocar innecesariamente la canalización de carga.
- Exposición de `contentDescription` en semántica para accesibilidad y pruebas.

## 6. Optimizaciones adicionales en el dominio de artistas (repositorio)

Aunque el foco de HU03 es el listado, `ArtistRepository` incluye mejoras de desempeño reutilizables en el dominio:
- **Índice hash para premios (`associateBy`)** en detalle de artista, reduciendo búsquedas repetidas al resolver premios.
- **Proyección en un solo paso (`mapNotNull`)** para relaciones derivadas (p. ej. bandas relacionadas), evitando colecciones intermedias innecesarias.
- **Carga concurrente** de recursos complementarios en detalle (`async`/`await`) con tolerancia a fallos parciales en fuentes auxiliares.

Estas prácticas mantienen consistencia de rendimiento y patrones con otras funcionalidades.

## 7. Impacto esperado

- **Carga más rápida del catálogo**: petición paralela de músicos y bandas.
- **UI fluida**: filtrado/paginación en `Dispatchers.Default`, I/O en `Dispatchers.IO`.
- **Menor trabajo obsoleto**: cancelación de jobs ante cambios de búsqueda/filtro/página.
- **Menor uso de memoria y mejor scroll**: `subList`, claves/contentType en lista, imágenes con downsampling y limpieza de targets Glide.

----

## HU04 · ArtistDetail
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU04: Detalle de Artista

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

## HU07 · AlbumCreate
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU07: Crear un álbum

---

## HU08 · AddTrack
## Informe Técnico de Micro-optimizaciones y Mejoras de Desempeño — HU08: Asociar tracks con un álbum


## 1. Resumen

La funcionalidad **AddTrack** sigue el patrón **MVVM + Repository + Service Adapter**, ejecuta operaciones de red mediante **corrutinas** y separa el estado de UI en `Loading`, `ErrorLoadingAlbum` y `Form`. Aunque es una pantalla de formulario (sin listas grandes), incorpora prácticas de desempeño y robustez: I/O fuera del hilo principal, validaciones derivadas del estado, carga eficiente de imagen del encabezado del álbum con Glide y actualización del detalle del álbum tras un alta exitosa.

---

## 2. Corrutinas y prevención de ANR

### 2.1. Operaciones asíncronas en el ViewModel
- **`AddTrackViewModel`** usa `viewModelScope.launch` para:
  - `loadAlbumHeader()`: obtiene el álbum (`repository.getAlbum(albumId)`) y publica `Loading -> Form` o `ErrorLoadingAlbum`.
  - `submitTrack(...)`: envía la asociación (`repository.addTrackToAlbum(...)`), actualiza flags de envío/éxito/error y dispara navegación de retorno.
- Se preserva `CancellationException` en ambos flujos para respetar la cancelación del ciclo de vida.

### 2.2. Red en dispatcher de I/O
- **`AlbumRepository`** delega en `AlbumServiceAdapter`.
- **`RetrofitAlbumServiceAdapter`** ejecuta llamadas Retrofit dentro de `withContext(ioDispatcher)` (`Dispatchers.IO` por defecto):
  - `getAlbums()`, `getAlbum(albumId)`, `createAlbum(album)`, `postTrack(albumId, track)`.
- Esto evita bloqueos del hilo principal durante carga del encabezado y envío del formulario.

**Beneficio:** interfaz responsiva durante operaciones de red y manejo correcto de estados de carga/error/envío.

---

## 3. MVVM, Repository y Service Adapter

### 3.1. Separación de responsabilidades
- **View (`AddTrackScreen.kt` / `AddTrackContent`)**:
  - observa `uiState` con `collectAsStateWithLifecycle()`,
  - renderiza top bar, estados y formulario,
  - delega eventos al ViewModel (`onRetry`, `onNameChange`, `onDurationChange`, `onSubmit`).
- **ViewModel (`AddTrackViewModel.kt`)**:
  - mantiene estado en `MutableStateFlow/AddTrackUiState`,
  - aplica reglas de edición (límite de longitud del nombre, limpieza de error al editar),
  - controla envío (`isSubmitting`, `isSuccess`, `errorMessage`) y callbacks de navegación.
- **UiState (`AddTrackUiState.kt`)**:
  - estado sellado con `Form` que encapsula datos y validaciones derivadas.
- **Repository/Service Adapter**:
  - `AlbumRepository.addTrackToAlbum(...)` construye `TrackRequest` y delega al adaptador;
  - `AlbumServiceAdapter` abstrae el backend para facilitar pruebas y desacoplamiento.

### 3.2. Validación y consistencia de estado
- `AddTrackUiState.Form` calcula propiedades derivadas sin recomputar lógica dispersa en la UI:
  - `isNameValid` (no vacío tras `trim`, máximo 60),
  - `isDurationValid` (formato `MM:SS`, minutos >= 0, segundos 0..59),
  - `isValid` (`isNameValid && isDurationValid && !isSubmitting`).
- El botón de envío se habilita según `formState.isValid`, evitando solicitudes inválidas y reduciendo errores/llamadas innecesarias.

---

## 4. Micro-optimizaciones de UI y memoria

### 4.1. Composición y estado local
- La pantalla usa `rememberScrollState()` y `verticalScroll(...)` para un formulario simple, con estructura declarativa clara y estado centralizado en el ViewModel.
- `onNameChange` limita la entrada a 60 caracteres en el ViewModel, reduciendo correcciones tardías y cambios de estado inválidos.
- Se reutilizan componentes comunes (`LoadingMessage`, `StateMessage`) para estados transitorios/errores.

### 4.2. Carga eficiente de imagen del encabezado
- El resumen del álbum (`AlbumHeaderSummary`) muestra la carátula con `GlideImage` cuando `album.cover` no está en blanco:
  - `overrideWidthPx = 160`, `overrideHeightPx = 160` (miniatura del formulario),
  - `ContentScale.Crop`, tamaño visual fijo (`52.dp`).
- Si no hay carátula, se usa un placeholder gráfico local (sin invocar carga remota).
- `GlideImage` aporta caché en memoria/disco, downsampling, limpieza de target en `onDispose` y manejo seguro de modelos vacíos/nulos, disminuyendo uso de memoria y riesgo de fugas.

---

## 5. Flujo de actualización tras asociar canción (consistencia y experiencia)

- Al completar exitosamente la asociación, la navegación establece `track_added = true` en el `savedStateHandle` de la entrada previa (`AlbumDetail`) y realiza `popBackStack()` (flujo implementado en `VinilosNavHost`).
- `AlbumDetailScreen` observa ese flag, ejecuta `viewModel.loadAlbum()` y consume el estado (`remove("track_added")`), garantizando que el detalle muestre las pistas actualizadas (incluida la nueva) sin requerir recarga manual.

**Beneficio:** consistencia de datos percibida por el usuario y evitación de navegación/reconstrucciones adicionales innecesarias.

---

## 6. Patrones y prácticas de desempeño aplicadas

- **MVVM**: UI reactiva a `StateFlow`, sin lógica de negocio en composables.
- **Repository + Service Adapter**: acceso a datos desacoplado y testeable.
- **Corrutinas estructuradas**: `viewModelScope` + preservación de cancelación.
- **Dispatcher correcto para I/O**: Retrofit en `Dispatchers.IO` vía adaptador.
- **Uso eficiente de imágenes**: Glide con dimensiones acotadas para miniatura.
- **Reducción de errores/operaciones inválidas**: validación derivada y botón deshabilitado cuando el formulario no es válido.

> Nota: `AddTrackViewModel` no inyecta `defaultDispatcher` porque su lógica es principalmente de orquestación de I/O y validaciones ligeras sobre el estado del formulario; el trabajo de red pesado permanece encapsulado en la capa de adaptador (`Dispatchers.IO`).

---

## 7. Impacto esperado

- **Menor riesgo de ANR** durante carga del álbum y envío del track.
- **Menor consumo de memoria** en encabezado gracias a decodificación acotada de imagen.
- **Menos solicitudes inválidas** por validación centralizada en `UiState`/ViewModel.
- **Actualización inmediata y coherente** del detalle del álbum tras la operación exitosa.

---


| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Acta semana 5](Sprint-2-Acta-semana-5) | [Sprint 2](Sprint-2) | [Planeación sprint 2](Sprint2-Planeacion) |

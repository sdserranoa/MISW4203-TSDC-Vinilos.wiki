[Inicio](Home) › [Sprint 3](Sprint-3) › **Artefactos de prueba**

---

# Artefactos de prueba · Sprint 3

Inventario, scripts, resultados y defectos de la iteración 3 (**HU01 a HU08**), según la [Estrategia de pruebas](Estrategia-Pruebas-Sprint3). Ejecución del **27 y 28 de noviembre de 2026** sobre `develop`, con las correcciones de los defectos D-03 y D-04 del sprint.

---

## 1. Inventario de pruebas automatizadas

### 1.1 Pruebas en la JVM (unidad, integración y UI de Compose)

Código: [`app/src/test`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/tree/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos). Las clases que usan Robolectric se ejecutan en 5 niveles de API (23, 26, 34, 35 y 36), así que los **218 casos** suman **982 ejecuciones** por corrida.

| Historia o módulo | Clase de prueba | Nivel | Casos |
|---|---|---|:-:|
| **HU01** · Catálogo de álbumes | `AlbumListViewModelTest` | Unidad (filtro, paginación y estados) | 15 |
| | `AlbumListScreenTest` | UI en JVM (Compose UI Test + Robolectric) | 13 |
| **HU02** · Detalle de álbum | `AlbumDetailViewModelTest` | Unidad | 5 |
| | `AlbumDetailScreenTest` | UI en JVM | 13 |
| **HU03** · Listado de artistas | `ArtistListViewModelTest` | Unidad (filtros por tipo y búsqueda) | 7 |
| | `ArtistListScreenTest` | UI en JVM | 8 |
| **HU04** · Detalle de artista | `ArtistDetailViewModelTest` | Unidad | 4 |
| | `ArtistDetailScreenTest` | UI en JVM | 10 |
| **HU05** · Listado de coleccionistas | `CollectorListViewModelTest` | Unidad | 18 |
| | `CollectorListScreenTest` | UI en JVM | 13 |
| **HU06** · Detalle de coleccionista | `CollectorDetailViewModelTest` | Unidad | 5 |
| | `CollectorDetailScreenTest` | UI en JVM | 14 |
| **HU07** · Crear un álbum | `AlbumCreateViewModelTest` | Unidad (validación del formulario) | 14 |
| | `AlbumCreateScreenTest` | UI en JVM | 8 |
| **HU08** · Asociar tracks | `AddTrackViewModelTest` | Unidad (validación `MM:SS` y envío) | 4 |
| | `AddTrackScreenTest` | UI en JVM | 4 |
| Repositorios y modelos | `AlbumRepositoryAddTrackTest`, `ArtistRepositoryTest`, `CollectorRepositoryTest`, `CollectorSummaryTest`, `CollectorDetailTest` | Unidad | 18 |
| Red y certificados | `AlbumJsonParsingTest`, `CollectorJsonParsingTest`, `CollectorServiceAdapterTest`, `TrustedRootCertificatesTest` | Integración (contrato JSON y TLS) | 15 |
| Flujos entre pantallas | `AlbumFlowIntegrationTest`, `ArtistFlowIntegrationTest`, `CollectorFlowIntegrationTest`, `CollectorDetailFlowIntegrationTest` | Integración de flujo en JVM | 24 |
| Navegación | `VinilosNavHostTest`, `VinilosBottomBarTest` | UI en JVM | 5 |
| Plantilla del proyecto | `ExampleUnitTest` | Unidad | 1 |
| | | **Total** | **218** |

### 1.2 Pruebas E2E instrumentadas (Compose UI Test sobre Espresso)

Código: [`app/src/androidTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/tree/develop/app/src/androidTest/java/com/example/misw4203_tsdc_vinilos). Inyectan un servicio falso (`VinilosApi.customService`), así que su resultado no depende del backend.

| Suite | Historias | Casos | Qué valida |
|---|---|:-:|---|
| `AlbumFlowE2ETest` | HU01 · HU02 | 2 | Catálogo con búsqueda, navegación al detalle, pestañas Canciones, Intérpretes y Comentarios, regreso al catálogo y álbum sin pistas |
| `AlbumPaginatedE2ETest` | HU01 | 1 | Paginación en el cliente: segunda página y regreso |
| `ArtistListFlowE2ETest` | HU03 · HU04 | 4 | Listado con filtro y búsqueda, navegación al detalle del artista y regreso, paginación, listado vacío y error con reintento |
| `CollectorFlowE2ETest` | HU05 · HU06 | 4 | Listado con búsqueda, navegación al detalle y regreso, paginación en ambas direcciones, listado vacío y error con reintento |
| `CollectorDetailE2ETest` | HU06 | 3 | Detalle con álbumes, artistas y comentarios, navegación al álbum, coleccionista sin registros y error con reintento |
| `AlbumCreateE2ETest` | HU07 | 5 | Creación completa, formulario incompleto, cancelación con el botón y con Atrás, y error del servidor |
| `AddTrackFlowE2ETest` | HU08 | 2 | Asociación exitosa con regreso al detalle actualizado y cancelación; verifica el título «Nueva Canción» de la barra superior |
| `ExampleInstrumentedTest` | — | 1 | Contexto de la app (plantilla) |
| | | **22** | |

### 1.3 Pruebas no funcionales

| Tipo | Artefactos | Resultados |
|---|---|---|
| Reconocimiento aleatorio | [`run_monkey.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/aleatorias/run_monkey.sh): Android Monkey con 3 semillas fijas y 3000 eventos por corrida | [Pruebas de reconocimiento](Sprint-3-Pruebas-de-reconocimiento#1-pruebas-aleatorias--android-monkey) |
| Exploración sistemática | [`run_rip.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/run_rip.sh) y el [parche de RIP para Android 12+](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/pruebas-reconocimiento/sistematicas/rip-adaptaciones-android12.patch) | [Pruebas de reconocimiento](Sprint-3-Pruebas-de-reconocimiento#2-exploración-sistemática--rip) |
| Accesibilidad | Reportes y capturas de Accessibility Scanner; `./gradlew :app:lintDebug` | [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad) |
| Desempeño | [`perfilar.sh`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/perfilar.sh) y [`recorridos.py`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/desempeno/recorridos.py): un recorrido por historia, con calibración y 3 repeticiones medidas | [Análisis de desempeño](Sprint-3-Analisis-de-desempeno) |

---

## 2. Resultados consolidados de ejecución

| Entorno | Suite | Ejecutadas | Exitosas | Fallidas | Estado |
|---|---|:-:|:-:|:-:|:-:|
| JVM · Robolectric (API 23, 26, 34, 35 y 36) | Unidad, integración y UI de Compose (`testDebugUnitTest`) | 982 | 982 | 0 | ✅ Aprobado |
| Samsung Galaxy S24 FE · Android 17 (físico) | E2E instrumentadas (`am instrument`) | 22 | 22 | 0 | ✅ Aprobado |
| Medium Phone · Android 17 (API 37) | E2E instrumentadas (`am instrument`) | 22 | 22 | 0 | ✅ Aprobado |
| Nexus 6P · Android 6.0 (API 23) | E2E instrumentadas (`am instrument`) | 22 | 22 | 0 | ✅ Aprobado |
| Medium Phone · API 37 | Monkey, 3 corridas de 3000 eventos | 9000 eventos | 0 cierres · 0 ANR | — | ✅ Aprobado |
| Medium Phone · API 37 | RIP, exploración sistemática | 3 corridas, 19 estados en la final | 0 cierres · 0 ANR | — | ✅ Aprobado |
| Xiaomi POCO X6 Pro · Android 16 | Accessibility Scanner | 4 pantallas (HU02, HU04, HU06 y HU07) | 7 hallazgos corregidos · 3 justificados | — | ✅ Corregido |
| Samsung Galaxy S24 FE · Android 17 | Accessibility Scanner 2.5.1 | 4 pantallas (HU01, HU03, HU05 y HU08) | Sin defectos · 5 sugerencias justificadas | — | ✅ Aprobado |
| JVM | Android Lint (`lintDebug`) | — | 0 errores | — | ✅ Aprobado |
| Galaxy S24 FE, Medium Phone y Nexus 6P | Perfilamiento de desempeño (8 historias × 3 dispositivos) | 24 | 24 | 0 | ✅ Aprobado |

**Prueba ajustada en Android 6.0.** En la primera corrida en el Nexus 6P, las 2 pruebas de `AddTrackFlowE2ETest` no encontraban la pantalla del formulario: en esa pantalla alta, el botón «+ Agregar canción» queda debajo de la descripción del álbum, y la prueba lo tocaba sin desplazarse hasta él. Se agregó `performScrollTo()` antes de tocar los botones, igual que en `AlbumFlowE2ETest`, y la suite pasó 22 de 22 en los tres dispositivos.

---

## 3. Cobertura de código (JaCoCo)

Comando: `./gradlew createDebugUnitTestCoverageReport` sobre las pruebas en la JVM (reporte en `app/build/reports/coverage/test/debug`), ejecutado el 28 de noviembre de 2026.

| Dimensión | Cubiertas | Cobertura (meta ≥ 60 %) | Estado |
|---|:-:|:-:|:-:|
| Líneas | 4901 de 5399 | **90,8 %** | ✅ Cumple |
| Ramas | 864 de 1283 | **67,3 %** | ✅ Cumple |
| Métodos | 807 de 1011 | **79,8 %** | ✅ Cumple |

---

## 4. Reporte de defectos del sprint

| ID | Defecto | Severidad | Historias | Encontrado en | Estado |
|---|---|:-:|---|---|---|
| D-03 | En Android 6.0 el buscador de la pantalla destino toma el foco y abre el teclado · [#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124) | Baja | HU01, HU03, HU05 | Análisis de desempeño (Nexus 6P, Android 6.0) | **Corregido y cerrado** · PR [#126](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/126) |
| D-04 | La pantalla Agregar canción muestra el título «Nuevo Álbum» · [#123](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/123) | Baja | HU08 | Análisis de desempeño (capturas de HU08) | **Corregido y cerrado** · PR [#125](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/125) |

El detalle de cada defecto (pasos, causa, corrección y evidencia antes y después) está en su issue y en [Análisis de desempeño](Sprint-3-Analisis-de-desempeno#defectos-encontrados-durante-el-análisis). Los 7 hallazgos de Accessibility Scanner y su corrección están en [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad). Las pruebas de reconocimiento no encontraron defectos nuevos.

---

## 5. Cómo reproducir

```bash
# 1. Pruebas en la JVM y cobertura
./gradlew testDebugUnitTest
./gradlew createDebugUnitTestCoverageReport

# 2. Pruebas E2E instrumentadas (dispositivo o emulador conectado)
./gradlew installDebug installDebugAndroidTest
adb shell am instrument -w -r com.example.misw4203_tsdc_vinilos.test/androidx.test.runner.AndroidJUnitRunner

# 3. Análisis estático
./gradlew lintDebug

# 4. Pruebas de reconocimiento y perfilamiento: ver los scripts y los pasos en sus páginas
```

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Estrategia de pruebas](Estrategia-Pruebas-Sprint3) | [Sprint 3](Sprint-3) | [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad) |

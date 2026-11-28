[Inicio](Home) › [Sprint 3](Sprint-3) › **Estrategia de pruebas**

---

# Estrategia de pruebas · Sprint 3

**Documento completo:** [PDF](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/2026-11-28_estrategia-pruebas-vinilos-v3.0.pdf) · [Word](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/2026-11-28_estrategia-pruebas-vinilos-v3.0.docx) · versión 3.0 · noviembre de 2026

Esta página resume el documento. El inventario, los resultados y los defectos están en [Artefactos de prueba](Sprint-3-Artefactos-de-prueba). La ejecución de cada tipo de prueba no funcional está en [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad), [Pruebas de reconocimiento](Sprint-3-Pruebas-de-reconocimiento) y [Análisis de desempeño](Sprint-3-Analisis-de-desempeno).

## Enfoque de la iteración 3

La iteración 3 consolida el MVP. Las 8 historias de usuario (HU01 a HU08) quedaron implementadas en la iteración 2 y, según la [planeación del sprint](Sprint-3-Acta-semana-7), en esta iteración no se agregan historias nuevas. Los cambios de código del sprint son los ajustes de accesibilidad. Por eso la estrategia tiene cuatro frentes:

1. **Regresión funcional de HU01 a HU08.** Comprobar que los ajustes de accesibilidad no introducen daños colaterales en las funcionalidades existentes. La suite en JVM se ejecuta en cada push y la suite E2E instrumentada, en un dispositivo físico, en la versión más reciente de Android y en la versión mínima soportada.
2. **Revisión de accesibilidad.** Auditoría con Accessibility Scanner en un dispositivo físico y con Android Lint, y corrección de los hallazgos según WCAG 2.1, nivel AA.
3. **Pruebas de reconocimiento.** Pruebas aleatorias con Android Monkey y de exploración sistemática con RIP, para buscar cierres inesperados, ANR y problemas de navegación que los guiones no cubren.
4. **Análisis de desempeño.** Perfilamiento de los recorridos de HU01 a HU08 en un dispositivo físico y en dos emuladores, con análisis estático (Lint) y dinámico (arranque, memoria, CPU y fluidez).

### Cobertura por historia de usuario

| Historia | Pruebas E2E automatizadas | Accesibilidad | Reconocimiento | Desempeño |
|---|---|:-:|:-:|:-:|
| [HU01](Inception-Backlog-de-producto#hu01) · Consultar catálogo de álbumes (FC-01) | `AlbumFlowE2ETest`, `AlbumPaginatedE2ETest` | ✓ | ✓ | ✓ |
| [HU02](Inception-Backlog-de-producto#hu02) · Consultar la información detallada de un álbum (FC-02) | `AlbumFlowE2ETest` | ✓ | ✓ | ✓ |
| [HU03](Inception-Backlog-de-producto#hu03) · Consultar el listado de artistas (FC-03) | `ArtistListFlowE2ETest` | ✓ | ✓ | ✓ |
| [HU04](Inception-Backlog-de-producto#hu04) · Consultar la información detallada de un artista (FC-04) | `ArtistListFlowE2ETest` | ✓ | ✓ | ✓ |
| [HU05](Inception-Backlog-de-producto#hu05) · Consultar listado de coleccionistas (FC-05) | `CollectorFlowE2ETest` | ✓ | ✓ | ✓ |
| [HU06](Inception-Backlog-de-producto#hu06) · Consultar la información detallada de un coleccionista (FC-06) | `CollectorDetailE2ETest`, `CollectorFlowE2ETest` | ✓ | ✓ | ✓ |
| [HU07](Inception-Backlog-de-producto#hu07) · Crear un álbum (FC-07) | `AlbumCreateE2ETest` | ✓ | ✓ | ✓ |
| [HU08](Inception-Backlog-de-producto#hu08) · Asociar tracks con un álbum (FC-08) | `AddTrackFlowE2ETest` | ✓ | ✓ | ✓ |

Las pruebas de unidad, integración y UI en JVM se mantienen como red de seguridad en CI para las 8 historias.

## Arquitectura bajo prueba

La app sigue MVVM con Repository y Service Adapter. Los diagramas de componentes, clases y paquetes están en [Diseño arquitectónico](Diseno-Arquitectonico-Sprint3). Cada nivel de prueba cubre una parte:

| Nivel | Qué cubre |
|---|---|
| Unidad | ViewModels, modelos, repositorios y adaptadores con dependencias controladas o falsas |
| Integración | Serialización de datos y flujos entre navegación, pantallas y capas de la aplicación |
| UI en JVM | Pantallas y componentes Compose mediante Robolectric |
| Instrumentadas | Recorridos desde `MainActivity` hasta un servicio falso inyectado; no verifican la comunicación con el backend real |

Los ajustes de accesibilidad del sprint están en la capa de UI: descripciones de contenido, nodos fusionados con `semantics(mergeDescendants = true)`, nodos ocultos a los lectores de pantalla con `clearAndSetSemantics` y colores con mayor contraste. Las pruebas de Compose UI Test ubican los elementos sobre ese mismo árbol semántico, así que también verifican que los cambios no rompen la interacción.

## Herramienta E2E: Jetpack Compose UI Test sobre Espresso

Las pruebas E2E usan **Jetpack Compose UI Test** (`createAndroidComposeRule`), que se ejecuta con `AndroidJUnitRunner` y se sincroniza con la infraestructura de **Espresso** (`espresso-core 3.7.0`, incluida en el proyecto). La interfaz de Vinilos está hecha completamente con Jetpack Compose y no usa vistas XML. Los `ViewMatchers` clásicos de Espresso (`onView`, `withId`) no encuentran composables, mientras que Compose UI Test aplica el mismo modelo de Espresso (buscar, actuar y verificar) sobre el árbol semántico (`onNodeWithText`, `onNodeWithContentDescription`, `performClick`, `assertIsDisplayed`).

## Objetivos

| ID | Objetivo |
|---|---|
| OBJ-01 | **Regresión funcional.** Mantener al menos 2 casos automatizados (positivos y negativos) por funcionalidad core, con una tasa de éxito ≥ 95 % y **cobertura de líneas ≥ 60 %**, y ejecutar la suite completa en JVM después de cada cambio de accesibilidad |
| OBJ-02 | **E2E automatizadas.** Las 21 pruebas E2E de las 7 suites, que cubren de HU01 a HU08, pasan en el Samsung Galaxy S24 FE (Android 17), en el emulador Medium Phone (API 37) y en el emulador Nexus 6P con Android 6.0 (API 23, versión mínima soportada), antes del release del sprint |
| OBJ-03 | **Aceptación manual.** Se cumplió en las iteraciones 1 y 2 con sesiones E2E manuales contra BackVynils. En la iteración 3, la exploración se hace con las pruebas de reconocimiento (OBJ-06) y la auditoría de accesibilidad (OBJ-05) |
| OBJ-04 | **Desempeño.** Perfilar la compilación *release* en los recorridos de HU01 a HU08 en el Samsung Galaxy S24 FE (dispositivo físico) y en los emuladores Medium Phone (API 37) y Nexus 6P (API 23): análisis estático con Lint y mediciones de arranque en frío, memoria, CPU y fluidez, con 3 repeticiones por recorrido. Documentar por historia las micro-optimizaciones y las buenas prácticas de memoria y de prevención de ANR |
| OBJ-05 | **Accesibilidad.** Auditar con Accessibility Scanner las pantallas de HU01 a HU08 en un dispositivo físico y con Lint (categoría *Accessibility*). Corregir o justificar cada hallazgo según WCAG 2.1 AA (contraste ≥ 4,5:1, áreas táctiles ≥ 48 dp y etiquetas únicas para los lectores de pantalla) y registrarlo como issue |
| OBJ-06 | **Reconocimiento.** Ejecutar al menos 3 corridas de Android Monkey con semilla fija (3000 eventos cada una) y una exploración sistemática completa con RIP que alcance las pantallas de las 8 historias, sin cierres inesperados ni ANR. Registrar cada defecto como issue |

## Niveles y técnicas

| Nivel o tipo | Técnica | Herramienta | Objetivo |
|---|---|---|---|
| Unidad | Funcional · caja blanca · positiva y negativa | JUnit 4 + kotlinx-coroutines-test | OBJ-01 |
| Integración | Funcional · caja blanca · positiva y negativa | JUnit 4 + kotlinx.serialization (contrato JSON) y Compose UI Test + Robolectric | OBJ-01 |
| UI en JVM | Funcional · interacción y verificación de pantallas y componentes | Compose UI Test + Robolectric | OBJ-01 |
| Sistema (E2E automatizada) | Funcional · caja negra · positiva y negativa | Jetpack Compose UI Test + AndroidJUnitRunner/Espresso | OBJ-01, OBJ-02 |
| Reconocimiento aleatorio | Funcional · caja negra · eventos pseudoaleatorios con semilla | Android Monkey (SDK de Android) | OBJ-06 |
| Exploración sistemática | Funcional · caja negra · exploración automática del modelo de la GUI | RIP (The Software Design Lab, Uniandes) | OBJ-06 |
| Accesibilidad | No funcional · inspección dinámica y estática | Accessibility Scanner y Android Lint | OBJ-05 |
| Desempeño | No funcional · análisis estático y dinámico | Android Lint, `am start -W`, `dumpsys meminfo`, `dumpsys gfxinfo` y `/proc/<pid>/stat` | OBJ-04 |

### Matriz de trazabilidad

| Técnica | OBJ-01 | OBJ-02 | OBJ-04 | OBJ-05 | OBJ-06 | FC cubiertas |
|---|:-:|:-:|:-:|:-:|:-:|---|
| Unidad, integración y UI en JVM | ✓ | | | | | FC-01 a FC-08 |
| E2E instrumentadas | ✓ | ✓ | | | | FC-01 a FC-08 |
| Android Monkey | | | | | ✓ | FC-01 a FC-08 |
| RIP | | | | | ✓ | FC-01 a FC-08 |
| Accessibility Scanner y Lint | | | | ✓ | | FC-01 a FC-08 |
| Perfilamiento (Lint y métricas del sistema) | | | ✓ | | | FC-01 a FC-08 |

## Pruebas de reconocimiento

| Técnica | Configuración | Qué se verifica |
|---|---|---|
| **Aleatoria · Android Monkey** | `adb shell monkey -p com.example.misw4203_tsdc_vinilos -s <semilla> --throttle 300 --pct-syskeys 0 --monitor-native-crashes -v -v -v 3000`, con las semillas 4203, 4204 y 4205. Antes de cada corrida se borran los datos de la app (`pm clear`) | Cierres (`CRASH`), ANR y `FATAL EXCEPTION` en `logcat`, y que el backend no cambie (foto antes y después). Capturas cada 20 s para saber qué pantallas se alcanzaron |
| **Exploración sistemática · RIP** | Modo por tiempo (60 min) sobre el APK de depuración. RIP lee la jerarquía de vistas de cada pantalla, ejecuta las acciones posibles (tocar, escribir, desplazar, volver) y construye un grafo de estados | Cierres y ANR, estados alcanzados por historia y transiciones entre pantallas |

Las dos técnicas se complementan: Monkey genera volumen de eventos sin conocer la app, y RIP recorre de forma metódica las pantallas a las que Monkey no llega. Ninguna valida que los datos mostrados sean correctos; eso lo cubren las pruebas E2E.

## Revisión de accesibilidad

- **Dinámica:** Google Accessibility Scanner en un dispositivo físico, sobre cada pantalla de HU01 a HU08 con datos reales de BackVynils. Revisa el contraste de texto e imágenes, el tamaño de las áreas táctiles, las etiquetas de los elementos y las descripciones duplicadas.
- **Estática:** `./gradlew :app:lintDebug`, categorías *Accessibility*, *Correctness* e *Internationalization*.
- **Regresión:** `./gradlew testDebugUnitTest` y la suite E2E después de cada corrección, porque los cambios de semántica modifican el árbol que usan las pruebas.
- **Criterio:** WCAG 2.1, nivel AA. Los hallazgos que no aplican (por ejemplo, texto impreso en una carátula detectado por OCR) se justifican con el criterio WCAG correspondiente.

## Análisis de desempeño

- **Versión medida:** compilación *release* con R8, contra BackVynils en Docker (`adb reverse tcp:3000 tcp:3000`).
- **Recorridos:** uno por historia, automatizado con un script que ubica los elementos por su texto o su descripción de accesibilidad, de modo que el mismo guion sirve en cualquier tamaño de pantalla. Cada recorrido tiene una pasada de calibración y 3 repeticiones medidas.
- **Métricas:** arranque en frío (`am start -W`), memoria PSS y *heaps* (`dumpsys meminfo`), tiempo de CPU del proceso (`/proc/<pid>/stat`) y fluidez (`dumpsys gfxinfo`: cuadros lentos y percentiles).
- **Análisis estático:** Android Lint, categoría *Performance*.
- **Dispositivos:** el Samsung Galaxy S24 FE es la referencia; los emuladores sirven de comparación entre la versión más reciente y la versión mínima de Android.

## Entornos de ejecución

| Entorno | Dispositivo y versión | Suites | Comando |
|---|---|---|---|
| Dispositivo físico · referencia | Samsung Galaxy S24 FE (SM-S721B) · Android 17 (API 37) · 1080 × 2340 | E2E automatizadas y perfilamiento de desempeño | `./gradlew connectedDebugAndroidTest` · `adb install` |
| Dispositivo físico · accesibilidad | Xiaomi POCO X6 Pro · Android 16 (HyperOS 2.0) · 1220 × 2712 | Accessibility Scanner | `adb install` |
| Emulador · versión más reciente | Medium Phone (AVD) · Android 17 (API 37) · 1080 × 2400 | E2E automatizadas, Monkey, RIP y perfilamiento | `adb shell am instrument` |
| Emulador · versión mínima | Nexus 6P (AVD) · Android 6.0 (API 23) · 1440 × 2560 | E2E automatizadas y perfilamiento | `adb shell am instrument` |
| JVM local y GitHub Actions | Sin dispositivo; las pruebas con Robolectric se ejecutan en API 23, 26, 34, 35 y 36 | Unidad, integración y UI en JVM, con cobertura JaCoCo | `./gradlew testDebugUnitTest` · `createDebugUnitTestCoverageReport` |

> **Ejecución en emuladores:** `connectedDebugAndroidTest` ejecuta las pruebas, pero se bloquea al final, en el paso de UTP que descarga `additional_test_output`. En los emuladores se usa:
> ```bash
> ./gradlew installDebug installDebugAndroidTest
> adb shell am instrument -w -r com.example.misw4203_tsdc_vinilos.test/androidx.test.runner.AndroidJUnitRunner
> ```

**Datos de prueba:** las E2E automatizadas inyectan un servicio falso (`VinilosApi.customService`), así que no dependen del backend. Las pruebas de reconocimiento, la revisión de accesibilidad y el perfilamiento se ejecutan contra la API BackVynils real en Docker; el dispositivo accede a ella con `adb reverse tcp:3000 tcp:3000`.

## Riesgos principales

| ID | Riesgo | Plan de manejo |
|---|---|---|
| R-01 | Pruebas inestables (*flaky*) | Esperas de Compose UI Test en lugar de tiempos fijos, servicio falso para aislar la red y hasta 3 ejecuciones por suite |
| R-02 | Fragilidad de las E2E ante cambios de UI | Selectores semánticos (texto y descripción de contenido) |
| R-03 | Curva de aprendizaje de las herramientas nuevas (Monkey, RIP, Accessibility Scanner) | Material del curso y documentación oficial |
| R-04 | Carga académica del equipo en la semana 8 (examen final y coevaluación) | Fecha objetivo del jueves 26 de noviembre para el perfilamiento y las pruebas de reconocimiento ([acta de la semana 8](Sprint-3-Acta-semana-8)) |
| R-05 | Fallos propios de Android 6.0 que no aparecen en versiones recientes | Suite E2E y perfilamiento en el emulador Nexus 6P con Android 6.0 antes del release; cada fallo se registra como issue con dispositivo y versión. **Se materializó:** defecto D-03 ([#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124)), corregido con el PR [#126](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/126) |
| R-06 | Inestabilidad de los emuladores | Arranque en frío, `am instrument`, hasta 3 corridas y confirmación en el dispositivo físico |
| R-07 | Los ajustes de accesibilidad cambian el árbol semántico y rompen funcionalidades o pruebas existentes | Suite completa en JVM en el pull request de cada ajuste y suite E2E antes del release |
| R-08 | Las herramientas de reconocimiento no funcionan en versiones recientes de Android (RIP es de 2018) | Adaptar la herramienta sin cambiar su estrategia de exploración y documentar los ajustes. **Se materializó:** se aplicaron cuatro ajustes para Android 17 ([detalle](Sprint-3-Pruebas-de-reconocimiento#adaptaciones-a-rip-para-android-17)) |
| R-09 | Monkey no alcanza todas las pantallas | Complementar con la exploración sistemática de RIP y verificar la cobertura por historia |
| R-10 | El rendimiento del computador anfitrión distorsiona las métricas de fluidez en los emuladores | Tomar el dispositivo físico como referencia y usar los emuladores solo como comparación entre versiones de Android |

## Criterios de finalización

- 100 % de los casos en JVM ejecutados, al menos 95 % exitosos y cobertura de líneas ≥ 60 %.
- Las 21 pruebas E2E pasan en el Samsung Galaxy S24 FE, en el emulador Medium Phone (API 37) y en el emulador Nexus 6P (API 23).
- Accessibility Scanner aplicado a las pantallas de HU01 a HU08, con cada hallazgo corregido o justificado, y Lint sin errores de accesibilidad.
- 3 corridas de Monkey y una exploración completa con RIP sin cierres inesperados ni ANR.
- Análisis de desempeño documentado para los recorridos de HU01 a HU08 en el dispositivo físico y en los dos emuladores, con las micro-optimizaciones y buenas prácticas de cada historia.
- Sin defectos de severidad Alta abiertos y todos los defectos registrados como issues.
- La app se instala y se ejecuta sin cierres inesperados en Android 6.0 (versión mínima soportada) y en la versión más reciente.

> **Nota** — El cumplimiento se verifica con los reportes de pruebas en JVM y de cobertura, los resultados instrumentados por dispositivo, los reportes de Accessibility Scanner, los registros de Monkey y RIP, las mediciones de desempeño y los issues de defectos.

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Diseño arquitectónico](Diseno-Arquitectonico-Sprint3) | [Sprint 3](Sprint-3) | [Artefactos de prueba](Sprint-3-Artefactos-de-prueba) |

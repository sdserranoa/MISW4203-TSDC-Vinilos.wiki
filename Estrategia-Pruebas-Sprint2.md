[Inicio](Home) › [Sprint 2](Sprint-2) › **Estrategia de pruebas**

---

# Estrategia de pruebas · Sprint 2

**Documento completo:** [PDF](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/2026-11-01_estrategia-pruebas-vinilos-v1.0.pdf) · [Word](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/2026-11-01_estrategia-pruebas-vinilos-v1.0.docx) · versión 2.0 · noviembre de 2026

Esta página resume el documento. Los resultados, el inventario y los defectos están en [Artefactos de prueba](Sprint-2-Artefactos-de-prueba), y la evidencia de las pruebas manuales en [Sesión E2E manual](Sprint-2-Sesion-E2E-manual).

## Enfoque de la iteración 2

La estrategia del Sprint 2 contempla pruebas funcionales de HU03 a HU08 y pruebas de regresión de HU01 y HU02. Se emplean pruebas unitarias, de integración, de interfaz en JVM y recorridos instrumentados en Android. La estrategia se complementa con análisis estático y dinámico de desempeño, documentado en [Análisis de desempeño](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Sprint-2-Analisis-de-desempeno).

Las historias seleccionadas:

| Historia | Funcionalidad |
|---|---|
| [HU03](Inception-Backlog-de-producto#hu03) | Consultar el listado de artistas (FC-01) |
| [HU04](Inception-Backlog-de-producto#hu04) | Consultar la información detallada de un artista (FC-02) |
| [HU05](Inception-Backlog-de-producto#hu05) | Consultar listado de coleccionistas (FC-03) |
| [HU06](Inception-Backlog-de-producto#hu06) | Consultar la información detallada de coleccionista (FC-04) |
| [HU07](Inception-Backlog-de-producto#hu07) | Crear un álbum (FC-05) |
| [HU08](Inception-Backlog-de-producto#hu08) | Asociar tracks con un álbum (FC-06) |

Las pruebas de unidad e integración se mantienen como red de seguridad en CI.

## Arquitectura bajo prueba

La app sigue MVVM con Repository y Service Adapter; los diagramas de componentes, clases y paquetes están en [Diseño arquitectónico](Diseno-Arquitectonico-Sprint2). Cada nivel de prueba cubre una parte:

Nivel | Qué cubre
-- | --
Unidad | ViewModels, modelos, repositorios y adaptadores con dependencias controladas o falsas.
Integración | Serialización de datos y flujos entre navegación, pantallas y capas de la aplicación.
UI en JVM | Pantallas y componentes Compose mediante Robolectric.
Instrumentadas | Recorridos desde MainActivity hasta un servicio falso inyectado; no verifican la comunicación con el backend real.

## Herramienta E2E: Jetpack Compose UI Test sobre Espresso

Las pruebas E2E usan **Jetpack Compose UI Test** (`createAndroidComposeRule`), que se ejecuta con `AndroidJUnitRunner` y se sincroniza con la infraestructura de **Espresso** (`espresso-core 3.7.0`, incluida en el proyecto).

La interfaz de Vinilos está hecha completamente con Jetpack Compose y no usa vistas XML. Los `ViewMatchers` clásicos de Espresso (`onView`, `withId`) no encuentran composables, mientras que Compose UI Test aplica el mismo modelo de Espresso —buscar, actuar y verificar— sobre el árbol semántico (`onNodeWithText`, `onNodeWithContentDescription`, `performClick`, `performScrollTo`, `assertIsDisplayed`).

> **Nota** — Estas pruebas se ejecutan en Android con Compose UI Test y un servicio falso. Su aprobación no sustituye la validación manual de la conexión y persistencia con BackVynils.

## Objetivos

| ID | Objetivo |
|---|---|
| OBJ-01 | Al menos 2 casos automatizados (positivos y negativos) por funcionalidad core, tasa de éxito ≥ 95 % y **cobertura de líneas ≥ 60 %** |
| OBJ-02 | Al menos 8 pruebas E2E automatizadas con Compose UI Test que pasen en Android 6.0, en el Samsung Galaxy S24 FE y en un emulador API 37|
| OBJ-03 | Al menos 2 sesiones de pruebas E2E manuales, una de ellas en Android 6.0, con los defectos registrados como issues |
| OBJ-04 | Evaluar el desempeño de los recorridos de HU01 a HU08 mediante análisis estático con Android Lint y mediciones reproducibles de arranque en frío, memoria y fluidez. Documentar por recorrido las optimizaciones aplicadas, el dispositivo, la versión evaluada, los resultados y sus evidencias. |




## Niveles y técnicas (pirámide de automatización)

| Nivel | Técnica | Herramienta | Objetivo |
|---|---|---|---|
| Unidad | Caja blanca, positiva y negativa | JUnit 4 + kotlinx-coroutines-test | OBJ-01 |
| Integración | Caja blanca, positiva y negativa | JUnit 4 + kotlinx.serialization (contrato JSON) y Compose UI Test + Robolectric | OBJ-01 |
| Sistema (E2E automatizada) | Caja negra, positiva y negativa | Jetpack Compose UI Test + AndroidJUnitRunner/Espresso | OBJ-01, OBJ-02 |
| Aceptación (E2E manual) | Caja negra, positiva | Escenarios guiados contra la API BackVynils real | OBJ-03 |
| UI en JVM | Interacción y verificación de pantallas y componentes | Compose UI Test + Robolectric | OBJ-01 |




## Entornos de ejecución

| Entorno | Dispositivo y versión | Suites | Comando |
|---|---|---|---|
| Emulador — versión mínima | Nexus 6P (AVD) · Android 6.0 Marshmallow (API 23) | E2E automatizadas y manuales | `adb shell am instrument` |
| Dispositivo físico | Samsung Galaxy S24 FE (SM-S721B) · Android 16 (API 36) | E2E automatizadas y manuales | `./gradlew connectedDebugAndroidTest` |
| Emulador — versión reciente | Medium Phone (AVD) · API 37 | E2E automatizadas | `adb shell am instrument` |
| JVM local y GitHub Actions | Robolectric simula API 23, 26, 34, 35 y 36 | Unidad, integración y UI en JVM, con cobertura | `./gradlew testDebugUnitTest` · `createDebugUnitTestCoverageReport` |

> **Nota — versión mínima SDK 23 (Android 6.0 Marshmallow):** la app usa `minSdk = 23` y no Android 5.0 Lollipop (API 21). Vinilos está construida con Jetpack Compose, y las versiones actuales de sus librerías (Compose UI, `androidx.core` 1.19 y `androidx.activity` 1.13) exigen como mínimo Android 6.0. Los tutores del curso confirmaron que en las aplicaciones desarrolladas con Jetpack Compose se puede usar SDK 23 como versión mínima. Por eso Android 6.0 es la versión de referencia para las pruebas de compatibilidad.

> **Ejecución en emuladores:** `connectedDebugAndroidTest` ejecuta las pruebas, pero se bloquea al final, en el paso de UTP que descarga `additional_test_output`. En los emuladores se usa:
> ```bash
> ./gradlew installDebug installDebugAndroidTest
> adb shell am instrument -w -r com.example.misw4203_tsdc_vinilos.test/androidx.test.runner.AndroidJUnitRunner
> ```

**Datos de prueba:** las E2E automatizadas inyectan un servicio falso (`VinilosApi.customService`), así que no dependen del backend. Las sesiones manuales se ejecutan contra la API BackVynils real: el teléfono accede con `adb reverse tcp:3000 tcp:3000` y `-Pvinilos.apiBaseUrl=http://localhost:3000/`, y el emulador con `10.0.2.2`.

## Riesgos principales

| ID | Riesgo | Plan de manejo |
|---|---|---|
| R-01 | Pruebas inestables (*flaky*) | Esperas de Compose UI Test en lugar de tiempos fijos, servicio falso para aislar la red, hasta 3 ejecuciones por suite |
| R-02 | Fragilidad ante cambios de UI | Selectores semánticos |
| R-03 | Curva de aprendizaje | Codelabs del curso y documentación oficial |
| R-04 | Carga académica del equipo | Priorizar FC-03 a FC-05; criterios de suspensión |
| R-05 | Fallos propios de Android 6.0 | Suite E2E y sesión manual en el emulador con Android 6.0 antes de cada release. **Se materializó:** defecto D-01 y documentación |
| R-06 | Inestabilidad de los emuladores | Arranque en frío, `am instrument`, hasta 3 corridas y confirmación en el teléfono físico |

## Criterios de finalización

- 100 % de los casos ejecutados y al menos 95 % exitosos; cobertura de líneas ≥ 60 %.
- Mínimo 8 pruebas E2E automatizadas que pasen en Android 6.0, Android 16 y API 37.
- Mínimo 2 sesiones E2E manuales, una en Android 6.0.
- Sin defectos de severidad Alta abiertos y todos los defectos registrados como issues.
- Análisis de desempeño documentado para los recorridos de HU01 a HU08, con resultados de análisis estático, comparación debug/release, métricas de arranque, memoria y fluidez, y evidencias identificadas por dispositivo y versión.

> **Nota** — El cumplimiento se verificará con los reportes de pruebas JVM y cobertura, los resultados instrumentados por dispositivo, las evidencias de las sesiones manuales y los issues de defectos.

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Diseño arquitectónico](Diseno-Arquitectonico-Sprint2) | [Sprint 2](Sprint-2) | [Artefactos de prueba](Sprint-2-Artefactos-de-prueba) |

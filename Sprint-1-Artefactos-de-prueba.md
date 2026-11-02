[Inicio](Home) › [Sprint 1](Sprint-1) › **Artefactos de prueba**

---

# Artefactos de prueba · Sprint 1

Inventario, scripts, resultados y defectos de la iteración 1 (HU01 y HU02), según la [Estrategia de pruebas](Estrategia-Pruebas-Sprint1). Ejecución del **1 de noviembre de 2026** sobre `develop` (commit `a562813`).

## 1. Inventario de pruebas automatizadas

**56 casos** (sin contar las pruebas de ejemplo de la plantilla). Cada caso en JVM se ejecuta con Robolectric en 5 niveles de API (23, 26, 34, 35 y 36), por eso una corrida completa suma 270 ejecuciones.

| Historia | Clase de prueba | Nivel | Casos |
|---|---|---|:-:|
| HU01 | [`AlbumListViewModelTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/ui/screens/albums/AlbumListViewModelTest.kt) | Unidad | 15 |
| HU01 | [`AlbumListScreenTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/ui/screens/albums/AlbumListScreenTest.kt) | UI en JVM (Compose UI Test + Robolectric) | 12 |
| HU02 | [`AlbumDetailViewModelTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/ui/screens/albumdetail/AlbumDetailViewModelTest.kt) | Unidad | 5 |
| HU02 | [`AlbumDetailScreenTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/ui/screens/albumdetail/AlbumDetailScreenTest.kt) | UI en JVM (Compose UI Test + Robolectric) | 12 |
| HU01 · HU02 | [`AlbumJsonParsingTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/data/network/AlbumJsonParsingTest.kt) | Integración (contrato JSON) | 1 |
| HU01 · HU02 | [`AlbumFlowIntegrationTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/flow/AlbumFlowIntegrationTest.kt) | Integración de flujo (Robolectric) | 4 |
| Navegación | [`VinilosNavHostTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/navigation/VinilosNavHostTest.kt) · [`VinilosBottomBarTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/test/java/com/example/misw4203_tsdc_vinilos/ui/components/VinilosBottomBarTest.kt) | UI en JVM (Compose UI Test + Robolectric) | 4 |
| HU01 · HU02 | [`AlbumFlowE2ETest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/androidTest/java/com/example/misw4203_tsdc_vinilos/AlbumFlowE2ETest.kt) | **E2E instrumentada** | 2 |
| HU01 | [`AlbumPaginatedE2ETest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/develop/app/src/androidTest/java/com/example/misw4203_tsdc_vinilos/AlbumPaginatedE2ETest.kt) | **E2E instrumentada** | 1 |
| | | **Total** | **56** |

### Escenarios E2E automatizados (Compose UI Test / Espresso)

| Prueba | Historia | Qué valida |
|---|---|---|
| `flujoCompleto_catalogoConFiltro_navegacionADetallePestanas_yRetornoAlCatalogo` | HU01 · HU02 | Catálogo, filtro y limpieza de la búsqueda, navegación al detalle, pestañas Canciones/Intérpretes/Comentarios y regreso |
| `flujoDetalle_albumSinPistas_muestraMensajeVacio` | HU02 | Mensaje de estado vacío en un álbum sin pistas |
| `catalogo_scrollYNavegacionPaginada_muestraCorrectamenteAlbumesDePagina2` | HU01 | Paginación en el cliente: 15 álbumes en 2 páginas, ida y vuelta |

## 2. Inventario de escenarios E2E manuales

Se ejecutan contra la API BackVynils real. La evidencia está en [Sesión E2E manual](Sprint-1-Sesion-E2E-manual).

| ID | Historia | Escenario | Tipo |
|---|---|---|---|
| M-HU01-01 | HU01 | El catálogo carga los 4 álbumes del backend con sus carátulas | Positivo |
| M-HU01-02 | HU01 | Búsqueda por artista («Queen») | Positivo |
| M-HU01-03 | HU01 | Búsqueda por género («Salsa») | Positivo |
| M-HU01-04 | HU01 | Búsqueda sin coincidencias y botón limpiar | Negativo |
| M-HU01-05 | HU01 | Backend no disponible: mensaje de error y botón Reintentar | Negativo |
| M-HU01-06 | HU01 | Reintentar con el backend disponible | Positivo |
| M-HU02-01 | HU02 | Detalle: nombre, artista, género, año, sello y descripción | Positivo |
| M-HU02-02 | HU02 | Descripción larga: Leer más / Leer menos | Positivo |
| M-HU02-03 | HU02 | Pestaña Canciones | Positivo |
| M-HU02-04 | HU02 | Pestaña Intérpretes (con fotografía) | Positivo |
| M-HU02-05 | HU02 | Pestaña Comentarios | Positivo |
| M-HU02-06 | HU02 | Volver al catálogo | Positivo |
| M-HU02-07 | HU02 | Álbum sin pistas ni comentarios: estados vacíos | Negativo |
| M-HU02-08 | HU02 | Álbum de una banda (Banda / Agrupación) | Positivo |

## 3. Resultados de ejecución

| Entorno | Suite | Ejecutadas | Exitosas | Fallidas | Resultado |
|---|---|:-:|:-:|:-:|:-:|
| JVM — Robolectric (API 23, 26, 34, 35, 36) | Unidad, integración y UI (`testDebugUnitTest`) | 270 | 270 | 0 | ✅ |
| Samsung Galaxy S24 FE · Android 16 | E2E automatizadas (`connectedDebugAndroidTest`) | 4 | 4 | 0 | ✅ |
| Emulador Nexus 6P · Android 6.0 (API 23) | E2E automatizadas (`am instrument`), 3 corridas | 12 | 12 | 0 | ✅ |
| Emulador Medium Phone · API 37 | E2E automatizadas (`am instrument`) | 4 | 4 | 0 | ✅ |
| Samsung Galaxy S24 FE · Android 16 | Sesión E2E manual | 14 | 14 | 0 | ✅ |
| Emulador Nexus 6P · Android 6.0 (API 23) | Sesión E2E manual | 8 | 6 | 2 | ⚠️ [D-01](#d-01--carátulas-y-fotografías-que-no-cargan-en-android-60) |

Las ejecuciones de E2E automatizadas incluyen la prueba de ejemplo de la plantilla (3 E2E + 1).

**Incidencias del entorno (no son defectos de la app):** en la primera corrida en el emulador Nexus 6P, la imagen del sistema de Android 6.0 falló durante la prueba de paginación (`system_server` se detuvo) y `connectedDebugAndroidTest` quedó bloqueada en el paso de UTP. Tras un arranque en frío y con `am instrument`, la suite pasó 3 de 3 veces. En el emulador API 37 ocurrió el mismo bloqueo de UTP.

## 4. Cobertura de código

Medida con el JaCoCo integrado en AGP sobre las pruebas en JVM. La configuración se integró en `develop` con el PR [#107](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/107).

| Métrica | Cubierto | Total | % |
|---|:-:|:-:|:-:|
| Líneas | 1.342 | 1.448 | **92,7 %** |
| Ramas | 255 | 339 | 75,2 % |
| Métodos | 208 | 250 | 83,2 % |

Supera la meta de OBJ-01 (≥ 60 %). Por paquete: `data/repository` 100 %, `ui/components` 96,7 %, `ui/theme` 95,2 %, `ui/screens/albumdetail` 93,7 %, `data/network` 92,5 %, `model` 90,5 %, `navigation` 89,8 %, `ui/screens/albums` 89,6 % y paquete raíz (`MainActivity`, `VinilosApplication`) 38,9 %.

```bash
./gradlew createDebugUnitTestCoverageReport
# reporte HTML: app/build/reports/coverage/test/debug/index.html
```

## 5. Reporte de defectos

### D-01 — Carátulas y fotografías que no cargan en Android 6.0

| Campo | Detalle |
|---|---|
| Severidad | **Media**: la información se muestra, pero faltan imágenes en la versión mínima soportada. La app no se cierra. |
| Historias | HU01 (carátulas del catálogo) y HU02 (carátula del detalle y fotografía de los intérpretes) |
| Entorno | Emulador Nexus 6P · Android 6.0 (API 23), API BackVynils real. **No ocurre** en el Samsung Galaxy S24 FE con Android 16. |
| Pasos | 1. Abrir la app en Android 6.0. 2. Ver el catálogo. 3. Abrir el detalle de *Buscando América* y la pestaña Intérpretes. |
| Esperado | Se ven las carátulas de los 4 álbumes y la fotografía de Rubén Blades. |
| Obtenido | Las carátulas de *Poeta del pueblo* (`cdn.shopify.com`) y *A Night at the Opera* (`upload.wikimedia.org`) y la foto de Rubén Blades (`upload.wikimedia.org`) aparecen como marcador gris o iniciales. |
| Causa | Esos servidores usan certificados de autoridades raíz recientes (Let's Encrypt ISRG Root X1/X2 y Google Trust Services) que Android 6.0 no incluye. Al abrir las mismas URLs en el navegador del emulador aparece una advertencia de certificado. Las imágenes de `i.pinimg.com` y `www.udiscovermusic.com` (DigiCert) sí cargan. |
| Corrección | Se agregaron al `OkHttpClient` de `VinilosApi` (que también usa Coil) las raíces ISRG Root X1, ISRG Root X2 y GTS Root R4 con `HandshakeCertificates` de OkHttp (`okhttp-tls`), además de las del sistema. En Android 6.0 no aplica `network_security_config`, que existe desde Android 7.0. |
| Evidencia | [Sesión E2E manual › D-01](Sprint-1-Sesion-E2E-manual#evidencia-del-defecto-d-01) |
| Issue | [#108](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/108) |
| Estado | **Corregido y cerrado.** La corrección se integró en `develop` con el PR [#109](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/109) y el issue #108 se cerró el 1 de noviembre de 2026. Verificado en Android 6.0: las imágenes cargan y las E2E pasan 4/4; sin regresión en el Samsung S24 FE. |

Las pruebas E2E automatizadas no detectaron D-01 porque usan datos falsos sin URLs de imágenes reales. La corrección agrega la prueba `TrustedRootCertificatesTest`, que verifica las huellas oficiales de las raíces y que el cliente HTTP conserve las autoridades del sistema.

### Observaciones de UX (severidad Baja, propuestas de mejora)

- Con una búsqueda sin resultados, el encabezado muestra «Explora 0 álbumes clásicos» junto al mensaje «No se encontraron álbumes». Se propone ocultar el contador en ese caso.
- La API no envía el autor de los comentarios en el detalle del álbum. La app muestra «Coleccionista» por defecto (comportamiento esperado, cubierto por `comentarioSinAutor_muestraNombrePredeterminado`), pero también la insignia «✓ Coleccionista Verificado». Se propone ocultarla cuando no hay autor.
- Las etiquetas «180g Audiophile Vinyl» y «33⅓ RPM» del detalle son decorativas y no provienen de la API. Se propone retirarlas o indicar que son ilustrativas.

## 6. Cómo reproducir

```bash
# Pruebas en JVM (unidad, integración y UI) y cobertura
./gradlew testDebugUnitTest
./gradlew createDebugUnitTestCoverageReport

# E2E en un dispositivo físico
./gradlew connectedDebugAndroidTest

# E2E en un emulador (evita el bloqueo de UTP); arrancar el emulador con -no-snapshot-load
./gradlew installDebug installDebugAndroidTest
adb shell am instrument -w -r com.example.misw4203_tsdc_vinilos.test/androidx.test.runner.AndroidJUnitRunner
```

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Estrategia de pruebas](Estrategia-Pruebas-Sprint1) | [Sprint 1](Sprint-1) | [Sesión E2E manual](Sprint-1-Sesion-E2E-manual) |

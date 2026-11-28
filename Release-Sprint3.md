[Inicio](Home) › [Sprint 3](Sprint-3) › **Release y APK**

---

# Release y APK · Sprint 3

| Dato | Valor |
|---|---|
| Release | [**Vinilos 3.0 · Sprint 3 (v2026.11.28)**](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/tag/v2026.11.28) |
| Tag | `v2026.11.28`, sobre la rama `main` (PR [#128](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/128) desde `release/2026.11.28`) |
| APK | [**`vinilos-sprint3.apk`**](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/download/v2026.11.28/vinilos-sprint3.apk) · también en [`apk/vinilos-sprint3.apk`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/main/apk/vinilos-sprint3.apk) |
| Versión | 3.0 · Android 6.0 (API 23) o superior |
| SHA-256 | `c55848d7d6128ca433fc3ef393e10212d26d1da3f3112a9d10ad7b23ecea7310` |
| Fecha | 28 de noviembre de 2026 |
| Instalación | [README › Instalación del APK](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/main/README.md#instalación-del-apk) |

> **Versión mínima SDK 23:** la app está construida con Jetpack Compose, cuyas librerías exigen Android 6.0 (API 23) o superior. Los tutores del curso confirmaron que en apps con Jetpack Compose se puede usar SDK 23 como versión mínima.

## Contenido

| Historia | Funcionalidad |
|---|---|
| HU01 | Consultar catálogo de álbumes |
| HU02 | Consultar la información detallada de un álbum |
| HU03 | Consultar el listado de artistas |
| HU04 | Consultar la información detallada de un artista |
| HU05 | Consultar listado de coleccionistas |
| HU06 | Consultar la información detallada de coleccionista |
| HU07 | Crear un álbum |
| HU08 | Asociar tracks con un álbum |

**Cambios del Sprint 3:**

| Cambio | Issue | PR |
|---|---|---|
| Ajustes de accesibilidad: contraste según WCAG 2.1 AA, descripciones únicas y filas leídas como un solo elemento por TalkBack | — | [#122](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/122) |
| D-04 · La pantalla Agregar canción muestra el título «Nueva Canción» | [#123](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/123) | [#125](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/125) |
| D-03 · En Android 6.0, el buscador de la pantalla destino ya no toma el foco ni abre el teclado | [#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124) | [#126](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/126) |
| Versión 3.0 y APK del Sprint 3 | — | [#127](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/127) |

## Verificación del APK

Probado con instalación limpia contra BackVynils en Docker:

| Entorno | Versión instalada | Arranque | Catálogo | Cierres |
|---|:-:|:-:|:-:|:-:|
| Samsung Galaxy S24 FE · Android 17 (USB + `adb reverse`) | 3.0 | ✅ | ✅ 4 álbumes | Ninguno |
| Emulador Nexus 6P · Android 6.0 (sin túnel, reintento con `10.0.2.2`) | 3.0 | ✅ | ✅ 4 álbumes | Ninguno |

Los resultados de las pruebas del sprint están en [Artefactos de prueba](Sprint-3-Artefactos-de-prueba).

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Análisis de desempeño](Sprint-3-Analisis-de-desempeno) | [Sprint 3](Sprint-3) | *Fin de la wiki* |

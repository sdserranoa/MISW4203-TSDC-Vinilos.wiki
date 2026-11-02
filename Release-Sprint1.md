[Inicio](Home) › [Sprint 1](Sprint-1) › **Release y APK**

---

# Release y APK · Sprint 1

| Dato | Valor |
|---|---|
| Release | [**Vinilos 1.0 · Sprint 1 (v2026.11.01)**](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/tag/v2026.11.01) |
| Tag | `v2026.11.01`, sobre la rama `main` |
| APK | [**`vinilos-sprint1.apk`**](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/download/v2026.11.01/vinilos-sprint1.apk) · también en [`apk/vinilos-sprint1.apk`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/main/apk/vinilos-sprint1.apk) |
| Versión | 1.0 · Android 6.0 (API 23) o superior |
| SHA-256 | `70f9f1f157cd14137f44601d63ad0c509eb756e263f2c62413595e93c53328bd` |
| Fecha | 1 de noviembre de 2026 |

> **Versión mínima SDK 23:** la app está construida con Jetpack Compose, cuyas librerías exigen Android 6.0 (API 23) o superior. Los tutores del curso confirmaron que en apps con Jetpack Compose se puede usar SDK 23 como versión mínima.

## Contenido

| Historia | Funcionalidad |
|---|---|
| [HU01](Inception-Backlog-de-producto#hu01) | Consultar catálogo de álbumes: búsqueda por nombre, género o artista y paginación |
| [HU02](Inception-Backlog-de-producto#hu02) | Consultar la información detallada de un álbum: canciones, intérpretes y comentarios |

Incluye la corrección del defecto [#108](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/108) (carátulas y fotografías en Android 6.0).

## Instalación

La app consume la API [BackVynils](https://github.com/TheSoftwareDesignLab/BackVynils), que se ejecuta con Docker en el computador donde se conecta el dispositivo o el emulador. Los pasos completos están en el [README › Instalación del APK](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/main/README.md#instalación-del-apk-sprint-1). En resumen:

1. **Backend:** clonar BackVynils, usar `image: postgres:16` en `docker-compose.yml`, ejecutar `docker compose up -d db` y luego `docker compose up -d --build web`. Comprobar <http://localhost:3000/albums>.
2. **Emulador:** `adb install -r vinilos-sprint1.apk`.
3. **Teléfono físico por USB:** `adb reverse tcp:3000 tcp:3000` y `adb install -r vinilos-sprint1.apk`.

El APK usa `http://127.0.0.1:3000/` y, si no responde, `http://10.0.2.2:3000/`, por lo que el mismo archivo funciona en el teléfono (con `adb reverse`) y en el emulador.

## Verificación del APK

Probado con instalación limpia contra un BackVynils levantado desde cero:

| Entorno | Catálogo | Detalle | Imágenes |
|---|:-:|:-:|:-:|
| Samsung Galaxy S24 FE · Android 16 (USB + `adb reverse`) | ✅ | ✅ | ✅ |
| Emulador Nexus 6P · Android 6.0 | ✅ | ✅ | ✅ |

Resultados completos de las pruebas en [Artefactos de prueba](Sprint-1-Artefactos-de-prueba).

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Planeación sprint 1](Sprint1-Planeacion) | [Sprint 1](Sprint-1) | [Sprint 2](Sprint-2) |

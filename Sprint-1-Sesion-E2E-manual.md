[Inicio](Home) › [Sprint 1](Sprint-1) › **Sesión E2E manual**

---

# Sesión E2E manual · Sprint 1

| Dato | Valor |
|---|---|
| Fecha | 1 de noviembre de 2026 |
| Historias | HU01 (catálogo de álbumes) y HU02 (detalle de álbum) |
| Versión de la app | `develop`, commit `a562813` (APK debug) |
| Backend | API BackVynils real en Docker, con 4 álbumes: *Buscando América*, *Poeta del pueblo*, *A Night at the Opera* y *A Day at the Races* |
| Entornos | Samsung Galaxy S24 FE (SM-S721B) · Android 16, con acceso al backend por `adb reverse tcp:3000 tcp:3000`<br>Emulador Nexus 6P · Android 6.0 (API 23), con acceso al backend por `10.0.2.2:3000` |
| Método | Escenarios guiados, ejecutados con toques y escritura vía `adb`, verificando en pantalla cada resultado esperado y capturando evidencia |
| Responsable | Oliver Farid Rodriguez Morales |

## Resultados

| ID | Escenario | Resultado esperado | Samsung · Android 16 | Nexus 6P · Android 6.0 |
|---|---|---|:-:|:-:|
| M-HU01-01 | Abrir la app | Catálogo con «Explora 4 álbumes clásicos» y las 4 carátulas | ✅ | ⚠️ D-01 |
| M-HU01-02 | Buscar «Queen» | Solo *A Night at the Opera* y *A Day at the Races* | ✅ | ✅ |
| M-HU01-03 | Buscar «Salsa» | Solo *Buscando América* y *Poeta del pueblo* | ✅ | — |
| M-HU01-04 | Buscar «zzzz» y limpiar | Mensaje «No se encontraron álbumes para "zzzz"»; al limpiar vuelven los 4 | ✅ | — |
| M-HU01-05 | Abrir la app sin backend | «Ocurrió un error al cargar los álbumes…» y botón Reintentar | ✅ | — |
| M-HU01-06 | Reintentar con backend | Vuelven a cargar los 4 álbumes | ✅ | — |
| M-HU02-01 | Abrir *Buscando América* | Nombre, artista, Salsa, 1984, Elektra y descripción | ✅ | ✅ |
| M-HU02-02 | Leer más / Leer menos | La descripción se expande y se contrae | ✅ | — |
| M-HU02-03 | Pestaña Canciones | Decisiones 5:05 y Desapariciones 6:29 | ✅ | ✅ |
| M-HU02-04 | Pestaña Intérpretes | Rubén Blades con su fotografía, «Músico / Solista» | ✅ | ⚠️ D-01 |
| M-HU02-05 | Pestaña Comentarios | Reseña «The most relevant album of Ruben Blades» y 5 estrellas | ✅ | ✅ |
| M-HU02-06 | Volver al catálogo | Regresa al catálogo con los 4 álbumes | ✅ | ✅ |
| M-HU02-07 | Abrir *Poeta del pueblo* | «Este álbum aún no tiene pistas…» y «Aún no hay comentarios…» | ✅ | ✅ |
| M-HU02-08 | Abrir *A Night at the Opera* › Intérpretes | Queen como «Banda / Agrupación» | ✅ | — |
| | | **Total** | **14 de 14** | **6 de 8** |

✅ aprobado · ⚠️ con defecto · — no ejecutado en ese entorno

No hubo cierres inesperados en ningún entorno. El defecto y las observaciones están documentados en [Artefactos de prueba › Reporte de defectos](Sprint-1-Artefactos-de-prueba#5-reporte-de-defectos).

## Evidencia · Samsung Galaxy S24 FE · Android 16

### HU01 — Catálogo de álbumes

| M-HU01-01 Catálogo | M-HU01-02 «Queen» | M-HU01-03 «Salsa» | M-HU01-04 Sin coincidencias |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-01-catalogo.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-02-busqueda-artista.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-03-busqueda-genero.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-04-sin-coincidencias.jpg" width="180"> |

| M-HU01-04 Búsqueda limpia | M-HU01-05 Sin backend | M-HU01-06 Reintento exitoso |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-04b-busqueda-limpia.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-05-error-conexion.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu01-06-reintento-exitoso.jpg" width="180"> |

### HU02 — Detalle de álbum

| M-HU02-01 Detalle | M-HU02-02 Leer más | M-HU02-03 Canciones | M-HU02-04 Intérpretes |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-01-detalle.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-02-leer-mas.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-03-canciones.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-04-interpretes.jpg" width="180"> |

| M-HU02-05 Comentarios | M-HU02-07 Sin pistas | M-HU02-07 Sin comentarios | M-HU02-08 Banda |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-05-comentarios.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-07-sin-pistas.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-07b-sin-comentarios.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_m-hu02-08-banda.jpg" width="180"> |

## Evidencia · Emulador Nexus 6P · Android 6.0 (API 23)

| M-HU01-01 Catálogo ⚠️ | M-HU01-02 «Queen» | M-HU02-01 Detalle | M-HU02-03 Canciones |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu01-01-catalogo.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu01-02-busqueda.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu02-01-detalle.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu02-02-canciones.jpg" width="180"> |

| M-HU02-04 Intérpretes ⚠️ | M-HU02-05 Comentarios | M-HU02-07 Sin pistas |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu02-03-interpretes.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu02-04-comentarios.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-hu02-06-sin-pistas.jpg" width="180"> |

## Evidencia del defecto D-01

En Android 6.0 no cargan las carátulas de *Poeta del pueblo* y *A Night at the Opera* ni la fotografía de Rubén Blades (aparece «RB»). Al abrir las mismas URLs en el navegador del emulador aparece una advertencia de certificado; la imagen de Pinterest (control) sí abre.

| `upload.wikimedia.org` | `cdn.shopify.com` | `i.pinimg.com` (control) |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-navegador-wikimedia.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-navegador-shopify.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-navegador-pinimg-control.jpg" width="180"> |

### Después de la corrección (PR [#109](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/109))

Con las raíces agregadas, en el mismo emulador con Android 6.0 cargan todas las carátulas y la fotografía de Rubén Blades.

| Catálogo | Catálogo (continuación) | Intérpretes |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-corregido-catalogo.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-corregido-catalogo-2.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-1/entregables/sesion-e2e-manual/2026-11-01_a6-d01-corregido-interpretes.jpg" width="180"> |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Artefactos de prueba](Sprint-1-Artefactos-de-prueba) | [Sprint 1](Sprint-1) | [Sprint 2](Sprint-2) |

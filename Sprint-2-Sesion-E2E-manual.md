[Inicio](Home) › [Sprint 2](Sprint-2) › **Sesión E2E manual**

---

# Sesión E2E manual · Sprint 2

| Dato | Valor |
|---|---|
| Fecha | 15 de noviembre de 2026 |
| Historias | HU03 a HU08 (artistas, coleccionistas, creación de álbum y asociación de canciones), más regresión de HU01 y HU02 |
| Versión de la app | `develop`, commit `47ba134` (APK debug, `vinilos.apiBaseUrl=http://10.0.2.2:3000/`) |
| Backend | API BackVynils real en Docker (`postgres:16`), con los datos semilla: 4 álbumes (*Buscando América*, *Poeta del pueblo*, *A Night at the Opera* y *A Day at the Races*), 2 artistas (Rubén Blades y Queen) y 2 coleccionistas (Manolo Bellon y Jaime Monsalve) |
| Entorno | Emulador Android Studio «Medium Phone» · Android 17 (API 37) · x86_64 · 1080 × 2400, con acceso al backend por `adb reverse tcp:3000 tcp:3000` |
| Método | Escenarios guiados, ejecutados con toques y escritura vía `adb` (`input tap` / `input text`, ubicando cada elemento con `uiautomator dump`), verificando en pantalla cada resultado esperado y, en los escenarios que escriben datos, consultando la API (`GET /albums`, `GET /albums/{id}/tracks`) |
| Responsable | _(completar)_ |

## Resultados

| ID | Escenario | Resultado esperado | Medium Phone · API 37 |
|---|---|---|:-:|
| R-HU01-01 | Abrir la app | Catálogo con «Explora 4 álbumes clásicos» y las 4 carátulas | ✅ |
| R-HU01-02 | Buscar «Queen» | Solo *A Night at the Opera* y *A Day at the Races* | ✅ |
| R-HU02-01 | Abrir *Buscando América* | Nombre, artista, Salsa, 1984, Elektra, descripción y pista Decisiones 5:05 | ✅ |
| R-HU02-02 | Pestaña Intérpretes | Rubén Blades con su fotografía, «Músico / Solista» | ✅ |
| R-HU02-03 | Pestaña Comentarios | Reseña «The most relevant album of Ruben Blades» y 5 estrellas | ✅ O-01 |
| M-HU03-01 | Abrir la pestaña Artistas | «Mostrando 2 artistas», Rubén Blades (Solista) y Queen (Banda) con su álbum destacado | ✅ O-02 |
| M-HU03-02 | Filtrar por «Bandas» | Solo Queen y «Mostrando 1 artista» | ✅ |
| M-HU03-03 | Filtrar por «Solistas» | Solo Rubén Blades y «Mostrando 1 artista» | ✅ |
| M-HU03-04 | Buscar «zzzz» y limpiar | «No se encontraron registros disponibles para "zzzz"»; al limpiar vuelven los 2 | ✅ |
| M-HU04-01 | Abrir el detalle de Rubén Blades | Fotografía, «Nacimiento: 1948-07-16 • Solista», 2 álbumes asociados y premio Grammy Award (1978) | ✅ O-03 |
| M-HU04-02 | Bajar hasta los seguidores | «Coleccionistas que lo siguen (1)» con Manolo Bellon | ✅ |
| M-HU04-03 | Tocar a Manolo Bellon y volver | Abre el detalle del coleccionista; «atrás» regresa al detalle del artista | ✅ |
| M-HU04-04 | Abrir el detalle de Queen | «Creación: 1970-01-01 • Banda», 2 álbumes asociados, Premios lo Nuestro (1980) y seguidor Jaime Monsalve | ✅ O-02 |
| M-HU05-01 | Abrir la pestaña Coleccionistas | «2 coleccionistas registrados», cada uno con correo y «1 álbum» | ✅ |
| M-HU05-02 | Buscar «Jaime» | Solo Jaime Monsalve y «1 coleccionista registrado» | ✅ |
| M-HU05-03 | Buscar «zzzz» y limpiar | «No se encontraron coleccionistas para "zzzz"»; al limpiar vuelven los 2 | ✅ |
| M-HU05-04 | Abrir Coleccionistas sin backend | «Ocurrió un error al cargar los coleccionistas…» y botón Reintentar | ✅ |
| M-HU05-05 | Reintentar con backend | Vuelven a cargar los 2 coleccionistas | ✅ |
| M-HU06-01 | Abrir el detalle de Manolo Bellon | Teléfono 3502457896, correo, contadores 1 · 1 · 1 y pestaña «Álbumes (1)» con *Buscando América* | ✅ |
| M-HU06-02 | Pestaña «Artistas (1)» | Rubén Blades, «Músico / Solista» | ✅ |
| M-HU06-03 | Pestaña «Comentarios (1)» | 5 estrellas y «The most relevant album of Ruben Blades» | ✅ |
| M-HU06-04 | Tocar el álbum *Buscando América* y volver | Abre el detalle del álbum; «atrás» regresa al coleccionista | ✅ |
| M-HU06-05 | Volver a coleccionistas | Regresa al listado con los 2 coleccionistas | ✅ |
| M-HU07-01 | Tocar «+» en el catálogo | Formulario «Nuevo Álbum» con los campos obligatorios marcados con * | ✅ |
| M-HU07-02 | Guardar con el formulario vacío | «Este campo es obligatorio.» en cada campo y «Revisa los campos obligatorios…»; no crea el álbum | ✅ |
| M-HU07-03 | Guardar con la URL «caratula-invalida» | «Ingresa una URL válida que comience con http:// o https://.» | ✅ |
| M-HU07-04 | Completar el formulario y probar la carátula | Vista previa activa con la carátula, nombre y año; fecha 01/11/2026, Rock, Sony Music y descripción | ✅ |
| M-HU07-05 | Guardar Álbum | «Álbum creado exitosamente», el catálogo pasa a 5 álbumes y `GET /albums` devuelve el nuevo álbum (id 1) | ✅ |
| M-HU07-06 | Buscar «SesionE2E» y abrir el álbum | Detalle con Rock, 2026, Sony Music, la descripción y «Este álbum aún no tiene pistas…» | ✅ |
| M-HU07-07 | Escribir un nombre y tocar Cancelar | Vuelve al catálogo con «Se canceló la creación del álbum.»; siguen 5 álbumes | ✅ |
| M-HU07-08 | Escribir un nombre y usar «atrás» del sistema | Vuelve al catálogo con «Se canceló la creación del álbum.»; siguen 5 álbumes | ✅ |
| M-HU08-01 | Tocar «+ Agregar canción» en el álbum nuevo | Formulario «Agregar Canción» con la carátula, nombre, año y género del álbum | ✅ O-04 · O-05 |
| M-HU08-02 | Formulario vacío | Botón «+ Asociar Canción» deshabilitado | ✅ |
| M-HU08-03 | Duración «07:75» | Botón «+ Asociar Canción» sigue deshabilitado | ✅ O-06 |
| M-HU08-04 | Nombre «Pista de prueba E2E» y duración «04:20» | Regresa al detalle con la pista 04:20 y «4:20 min»; `GET /albums/1/tracks` la devuelve | ✅ O-01 |
| M-HU08-05 | Escribir un nombre y tocar Cancelar | Regresa al detalle sin agregar pistas; la API sigue con 1 pista | ✅ |
| | | **Total** | **36 de 36** |

✅ aprobado · ⚠️ con defecto · O-xx con observación (ver abajo)

No hubo cierres inesperados ni defectos que impidan completar un escenario. Al final de la sesión el backend quedó con el álbum *SesionE2E Sprint 2* (id 1) y su pista *Pista de prueba E2E*; para repetir la sesión desde los datos semilla hay que recrear la base de datos de BackVynils.

## Observaciones

| ID | Observación | Historia | Severidad |
|---|---|---|:-:|
| O-01 | Plural fijo en los contadores: «1 reseñas» en Comentarios del álbum y «1 canciones • 4:20 min» en Canciones. Los otros listados sí usan singular («1 artista», «1 álbum», «1 coleccionista registrado»). | HU02 · HU08 | Baja |
| O-02 | La fotografía de Queen no carga en el listado ni en el detalle de artista y queda un círculo vacío, sin iniciales. La URL que entrega BackVynils (`pm1.narvii.com`) no responde ni desde el computador, así que es un dato del backend; la app no muestra un respaldo como las iniciales que usa en otras pantallas («MB», «JM»). | HU03 · HU04 | Baja |
| O-03 | Las fechas del detalle de artista se muestran en formato ISO («Nacimiento: 1948-07-16», «Creación: 1970-01-01»), mientras el formulario de álbum usa DD / MM / AAAA. | HU04 | Baja |
| O-04 | La pantalla de agregar canción tiene en la barra superior el título «Nuevo Álbum» (`add_track_screen_title`), aunque el contenido es «Agregar Canción» sobre un álbum existente. | HU08 | Baja |
| O-05 | Al abrir «+ Agregar canción» se ve «Cargando información del álbum…» durante varios segundos (más de 3 s en el emulador) antes de mostrar el formulario. | HU08 | Baja |
| O-06 | Con una duración inválida («07:75») el botón se deshabilita, pero no aparece ningún mensaje que explique el formato esperado; el formulario de álbum (HU07) sí muestra mensajes por campo. | HU08 | Baja |

### Observación del entorno

En este equipo, el emulador no alcanzó el backend por `10.0.2.2:3000` y la app mostró el error de carga del catálogo (captura *Arranque sin adb reverse*). Con `adb reverse tcp:3000 tcp:3000` y **Reintentar**, la app cambió sola a `127.0.0.1` y cargó los datos, como describe el README. No es un defecto de la app.

## Evidencia · Emulador Medium Phone · Android 17 (API 37)

### Regresión HU01 y HU02

| R-HU01-01 Catálogo | R-HU01-02 «Queen» | R-HU02-01 Detalle | R-HU02-02 Intérpretes |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_r-hu01-01-catalogo.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_r-hu01-02-busqueda-queen.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_r-hu02-01-detalle.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_r-hu02-02-interpretes.jpg" width="180"> |

| R-HU02-03 Comentarios |
|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_r-hu02-03-comentarios.jpg" width="180"> |

### HU03 — Listado de artistas

| M-HU03-01 Listado | M-HU03-02 Bandas | M-HU03-03 Solistas | M-HU03-04 Sin coincidencias |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu03-01-listado.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu03-02-filtro-bandas.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu03-03-filtro-solistas.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu03-04-sin-coincidencias.jpg" width="180"> |

### HU04 — Detalle de artista

| M-HU04-01 Solista | M-HU04-02 Seguidores | M-HU04-03 Ir al coleccionista |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu04-01-detalle-solista.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu04-02-seguidores.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu04-03-seguidor-a-coleccionista.jpg" width="180"> |

| M-HU04-04 Banda | M-HU04-04 Banda (continuación) |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu04-04-detalle-banda.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu04-04b-banda-secciones.jpg" width="180"> |

### HU05 — Listado de coleccionistas

| M-HU05-01 Listado | M-HU05-02 «Jaime» | M-HU05-03 Sin coincidencias |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu05-01-listado.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu05-02-busqueda.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu05-03-sin-coincidencias.jpg" width="180"> |

| M-HU05-04 Sin backend | M-HU05-05 Reintento exitoso |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu05-04-error-conexion.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu05-05-reintento-exitoso.jpg" width="180"> |

### HU06 — Detalle de coleccionista

| M-HU06-01 Álbumes | M-HU06-02 Artistas | M-HU06-03 Comentarios |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu06-01-detalle.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu06-02-artistas.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu06-03-comentarios.jpg" width="180"> |

| M-HU06-04 Ir al álbum | M-HU06-05 Volver al listado |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu06-04-navega-album.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu06-05-volver-listado.jpg" width="180"> |

### HU07 — Crear un álbum

| M-HU07-01 Formulario | M-HU07-02 Vacío | M-HU07-03 URL inválida | M-HU07-04 Completo |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-01-formulario.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-02-formulario-vacio.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-03-url-invalida.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-04-formulario-completo.jpg" width="180"> |

| M-HU07-04 Vista previa | M-HU07-05 Álbum creado | M-HU07-06 Búsqueda | M-HU07-06 Detalle |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-04b-formulario-vista-previa.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-05-creado.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-06-busqueda.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-06b-detalle-nuevo.jpg" width="180"> |

| M-HU07-07 Cancelar | M-HU07-08 Atrás del sistema |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-07-cancelar-boton.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu07-08-cancelar-atras.jpg" width="180"> |

### HU08 — Asociar tracks con un álbum

| M-HU08-01 Formulario | M-HU08-02 Vacío | M-HU08-03 Duración inválida | M-HU08-04 Válido |
|:-:|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-01-formulario.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-02-formulario-vacio.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-03-duracion-invalida.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-04-formulario-valido.jpg" width="180"> |

| M-HU08-04 Canción asociada | M-HU08-05 Cancelar |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-04b-cancion-asociada.jpg" width="180"> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_m-hu08-05-cancelar.jpg" width="180"> |

### Entorno

| Arranque sin `adb reverse` |
|:-:|
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-2/entregables/sesion-e2e-manual/2026-11-15_obs-01-arranque-sin-adb-reverse.jpg" width="180"> |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Artefactos de prueba](Sprint-2-Artefactos-de-prueba) | [Sprint 2](Sprint-2) | [Análisis de desempeño](Sprint-2-Analisis-de-desempeno) |

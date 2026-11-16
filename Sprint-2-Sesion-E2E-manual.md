[Inicio](Home) › [Sprint 2](Sprint-2) › **Pruebas E2E**

---

# Pruebas E2E · Sprint 2

| Dato | Valor |
|---|---|
| Fecha | 15 de noviembre de 2026 |
| Funcionalidades | Catálogo y detalle de álbumes, listado de artistas, listado y detalle de coleccionistas, creación de álbum y asociación de canción |
| Versión de la app | `develop`, commit `5316950` (APK debug) |
| Backend | Servicio simulado (`VinilosApi.customService`) con datos controlados por cada prueba; **no** se usó la API BackVynils real |
| Entorno | Emulador Android Studio «Medium Phone» · Android 17 (API 37) · arm64 |
| Método | Pruebas instrumentadas con Compose UI Test (`createAndroidComposeRule<MainActivity>`), ejecutadas 3 veces consecutivas con `adb shell am instrument -w -r com.example.misw4203_tsdc_vinilos.test/androidx.test.runner.AndroidJUnitRunner` |
| Responsable | _(completar)_ |

## Resultados

| ID | Suite · prueba | Resultado esperado | Ejec. 1 | Ejec. 2 | Ejec. 3 |
|---|---|---|:-:|:-:|:-:|
| E2E-ALB-01 | `AlbumFlowE2ETest` · flujoCompleto_catalogoConFiltro… | Filtra el catálogo, abre el detalle, recorre las pestañas y vuelve al catálogo | ✅ | ✅ | ✅ |
| E2E-ALB-02 | `AlbumFlowE2ETest` · flujoDetalle_albumSinPistas… | Álbum sin pistas muestra el mensaje vacío | ✅ | ✅ | ✅ |
| E2E-ALB-03 | `AlbumPaginatedE2ETest` · catalogo_scrollYNavegacionPaginada… | Muestra correctamente los álbumes de la página 2 | ✅ | ✅ | ✅ |
| E2E-ART-01 | `ArtistListFlowE2ETest` · flujoCompleto_listadoConFiltro… | Filtra artistas, abre el detalle y vuelve al listado | ✅ | ✅ | ✅ |
| E2E-ART-02 | `ArtistListFlowE2ETest` · listado_conError… | Mensaje de error y reintento exitoso | ✅ | ✅ | ✅ |
| E2E-ART-03 | `ArtistListFlowE2ETest` · listado_paginacionCliente… | Navega entre páginas del listado | ✅ | ✅ | ✅ |
| E2E-ART-04 | `ArtistListFlowE2ETest` · listado_sinRegistros… | Mensaje de listado vacío | ✅ | ✅ | ✅ |
| E2E-COL-01 | `CollectorFlowE2ETest` · flujoCompleto_listadoConFiltro… | Filtra coleccionistas, abre el detalle y vuelve al listado | ✅ | ✅ | ✅ |
| E2E-COL-02 | `CollectorFlowE2ETest` · listado_conErrorDelServicio… | Mensaje de error y reintento que recupera el listado | ✅ | ✅ | ✅ |
| E2E-COL-03 | `CollectorFlowE2ETest` · listado_conMasDeDiezColeccionistas… | Paginación en el cliente en ambas direcciones | ✅ | ✅ | ✅ |
| E2E-COL-04 | `CollectorFlowE2ETest` · listado_sinColeccionistasRegistrados… | Mensaje de listado vacío | ✅ | ✅ | ✅ |
| E2E-COL-05 | `CollectorDetailE2ETest` · flujoCompleto_detalleConAlbumes… | Detalle con álbumes, artistas y comentarios; navega al álbum y regresa | ✅ | ✅ | ✅ |
| E2E-COL-06 | `CollectorDetailE2ETest` · errorAlCargarElDetalle… | Mensaje de error y reintento que recupera el detalle | ✅ | ✅ | ✅ |
| E2E-COL-07 | `CollectorDetailE2ETest` · coleccionistaSinRegistros… | Mensaje «no hay registros» en cada listado | ✅ | ✅ | ✅ |
| E2E-CRE-01 | `AlbumCreateE2ETest` · crearAlbum_flujoCompleto… | Confirma la creación, el álbum aparece en el catálogo y abre su detalle | ✅ | ✅ | ✅ |
| E2E-CRE-02 | `AlbumCreateE2ETest` · crearAlbum_formularioIncompleto… | No crea y señala los campos faltantes | ✅ | ✅ | ✅ |
| E2E-CRE-03 | `AlbumCreateE2ETest` · crearAlbum_errorDelServidor… | No guarda, redirige al catálogo y notifica | ✅ | ✅ | ✅ |
| E2E-CRE-04 | `AlbumCreateE2ETest` · crearAlbum_cancelarConBoton… | No crea y notifica la cancelación | ✅ | ✅ | ✅ |
| E2E-CRE-05 | `AlbumCreateE2ETest` · crearAlbum_atrasDelSistema… | No crea y notifica la cancelación | ✅ | ✅ | ✅ |
| E2E-TRK-01 | `AddTrackFlowE2ETest` · flujoAsociarCancion_exito… | Agrega la canción y regresa al detalle del álbum | ✅ | ✅ | ✅ |
| E2E-TRK-02 | `AddTrackFlowE2ETest` · flujoAsociarCancion_cancelar… | Regresa al detalle sin modificar el álbum | ✅ | ✅ | ✅ |
| — | `ExampleInstrumentedTest` · useAppContext | Contexto de la app correcto (prueba de humo) | ✅ | ✅ | ✅ |
| | | **Total** | **22 de 22** | **22 de 22** | **22 de 22** |
| | | **Duración** | 41,5 s | 41,5 s | 42,2 s |

✅ aprobado · ❌ fallido

No hubo fallos intermitentes en las 3 ejecuciones (66 de 66).

### Observación del entorno

En una primera ejecución con la pantalla del emulador apagada, 21 pruebas fallaron con `No compose hierarchies found`. No es un defecto de la app: la actividad no se dibuja con la pantalla apagada. Antes de ejecutar la suite, conviene mantener el dispositivo encendido:

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Artefactos de prueba](Sprint-2-Artefactos-de-prueba) | [Sprint 2](Sprint-2) | _(completar)_ |
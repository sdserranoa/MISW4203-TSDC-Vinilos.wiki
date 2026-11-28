[Inicio](Home) › [Sprint 3](Sprint-3) › **Diseño arquitectónico**

---

# Diseño arquitectónico de la solución · Sprint 3

## Resumen

Aplicación Android nativa (Kotlin + Jetpack Compose) que consume la API REST del catálogo musical BackVynils. En esta tercera iteración la app consolida el MVP con las **8 historias de usuario (HU01 a HU08)**: consulta de álbumes, artistas y coleccionistas, navegación cruzada entre ellos, creación de álbumes y asociación de canciones.

1. **HU01 · Catálogo de álbumes.** Lista los álbumes de `GET /albums`. El backend no pagina, así que la paginación (`PAGE_SIZE = 10`) y la búsqueda por nombre, género o intérprete se hacen en el cliente.
2. **HU02 · Detalle de álbum.** Consulta `GET /albums/{id}` y muestra las canciones con su duración en `mm:ss`, los intérpretes (`PerformerListItem`) con navegación a su perfil y los comentarios de los coleccionistas con su calificación de 1 a 5 estrellas.
3. **HU03 · Listado de artistas.** Une músicos (`GET /musicians`) y bandas (`GET /bands`), que se consultan en paralelo. Tiene filtros Todos · Bandas · Solistas, búsqueda en tiempo real, paginación en el cliente y tarjetas con imagen y descripción resumida.
4. **HU04 · Detalle de artista.** Consulta el músico (`GET /musicians/{id}`) o la banda (`GET /bands/{id}`) y, en paralelo, las bandas, los premios (`GET /prizes`) y los coleccionistas (`GET /collectors`). Muestra la biografía, la fecha de nacimiento o de creación, los integrantes o las bandas del músico, los premios, los coleccionistas que lo siguen y un carrusel de álbumes con navegación al detalle. El favorito se alterna en memoria, sin consultar de nuevo la red.
5. **HU05 · Listado de coleccionistas.** Consulta `GET /collectors`, con filtro por nombre y paginación en el cliente. Cada tarjeta muestra las iniciales, el correo y el número de álbumes del coleccionista.
6. **HU06 · Detalle de coleccionista.** Consulta en paralelo `GET /collectors/{id}`, que trae los datos de contacto, los artistas favoritos y los comentarios, y `GET /collectors/{id}/albums`, con los álbumes de su colección. Los presenta en las pestañas Álbumes · Artistas · Comentarios, con navegación al detalle del álbum y del artista.
7. **HU07 · Crear álbum.** Formulario que registra el álbum con `POST /albums`: nombre (máximo 100 caracteres), URL de la carátula con vista previa, fecha de lanzamiento, descripción (máximo 500 caracteres), género (Classical, Salsa, Rock o Folk) y sello discográfico (Sony Music, EMI, Discos Fuentes, Elektra o Fania Records). Los campos obligatorios se validan en el cliente.
8. **HU08 · Asociar canción a un álbum.** Formulario que registra la canción con `POST /albums/{albumId}/tracks` y muestra el resumen del álbum. Pide el nombre (obligatorio, máximo 60 caracteres) y la duración en formato `MM:SS` (minutos ≥ 0 y segundos entre 00 y 59). El botón de enviar solo se habilita con el formulario válido. Al terminar, la app vuelve al detalle del álbum y lo recarga para mostrar la canción nueva.

## Patrones de diseño

| Patrón | Dónde se aplica |
|---|---|
| **MVVM** | Cada pantalla Compose observa un `StateFlow<UiState>` de su `ViewModel`. El estado se modela con interfaces selladas (`Loading`, `Error`, `Success` o `Form`) y la pantalla solo envía eventos al `ViewModel`. |
| **Repository** | `AlbumRepository`, `ArtistRepository` y `CollectorRepository` son el único punto de acceso a los datos de cada dominio. Combinan varias respuestas, las transforman en `Dispatchers.Default` y entregan modelos listos para la UI. |
| **Service Adapter** | Las interfaces `AlbumServiceAdapter`, `ArtistServiceAdapter` y `CollectorServiceAdapter` aíslan a los repositorios de Retrofit. Sus implementaciones (`Retrofit…ServiceAdapter`) hacen las llamadas HTTP en `Dispatchers.IO` sobre `VinilosApi`. En las pruebas, el servicio se reemplaza por uno falso. |

## Trazabilidad de las historias de usuario

| Historia | Pantalla | ViewModel | Repository | Service Adapter | Endpoints |
|---|---|---|---|---|---|
| HU01 | `AlbumListScreen` | `AlbumListViewModel` | `AlbumRepository` | `AlbumServiceAdapter` | `GET /albums` |
| HU02 | `AlbumDetailScreen` | `AlbumDetailViewModel` | `AlbumRepository` | `AlbumServiceAdapter` | `GET /albums/{id}` |
| HU03 | `ArtistListScreen` | `ArtistListViewModel` | `ArtistRepository` | `ArtistServiceAdapter` | `GET /musicians` · `GET /bands` |
| HU04 | `ArtistDetailScreen` | `ArtistDetailViewModel` | `ArtistRepository` | `ArtistServiceAdapter` | `GET /musicians/{id}` o `GET /bands/{id}` · `GET /bands` · `GET /prizes` · `GET /collectors` |
| HU05 | `CollectorListScreen` | `CollectorListViewModel` | `CollectorRepository` | `CollectorServiceAdapter` | `GET /collectors` |
| HU06 | `CollectorDetailScreen` | `CollectorDetailViewModel` | `CollectorRepository` | `CollectorServiceAdapter` | `GET /collectors/{id}` · `GET /collectors/{id}/albums` |
| HU07 | `AlbumCreateScreen` | `AlbumCreateViewModel` | `AlbumRepository` | `AlbumServiceAdapter` | `POST /albums` |
| HU08 | `AddTrackScreen` | `AddTrackViewModel` | `AlbumRepository` | `AlbumServiceAdapter` | `GET /albums/{id}` · `POST /albums/{id}/tracks` |

## Diagramas

Los diagramas se hicieron en draw.io. Fuente editable: [`2026-11-28_arquitectura-vinilos-sprint3.drawio`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-vinilos-sprint3.drawio), con una página por diagrama.

### Diagrama de contexto del sistema

<img width="1000" alt="Diagrama de contexto del sistema" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-01-contexto.png" />

### Diagrama de componentes

<img width="1000" alt="Diagrama de componentes" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-02-componentes.png" />

### Diagramas de clases

**1/3 · Capa de presentación (MVVM)**

<img width="1000" alt="Diagrama de clases de la capa de presentación" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-03-clases-presentacion.png" />

**2/3 · Capas Repository y Service Adapter**

<img width="1000" alt="Diagrama de clases de las capas Repository y Service Adapter" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-04-clases-datos.png" />

**3/3 · Modelo de dominio**

<img width="1000" alt="Diagrama de clases del modelo de dominio" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-05-clases-modelo.png" />

### Diagrama de paquetes

<img width="1000" alt="Diagrama de paquetes" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-06-paquetes.png" />

### Modelo entidad-relación

<img width="1000" alt="Modelo entidad-relación" src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/arquitectura/2026-11-28_arquitectura-07-entidad-relacion.png" />

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Acta semana 8](Sprint-3-Acta-semana-8) | [Sprint 3](Sprint-3) | [Estrategia de pruebas](Estrategia-Pruebas-Sprint3) |

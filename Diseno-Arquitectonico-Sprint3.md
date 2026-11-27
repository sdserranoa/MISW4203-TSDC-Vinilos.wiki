# Diseño arquitectónico de la solución - Sprint 3

## Resumen
Aplicación Android nativa (Kotlin + Jetpack Compose) que consume la API REST del
catálogo musical BackVynils. Para esta segunda iteración, la app culmina el alcance
funcional del producto cubriendo el ciclo completo de consulta, navegación cruzada,
creación y asociación de recursos musicales con las **8 Historias de Usuario (HU01 a HU08)**:

1. **HU01 – Catálogo de álbumes**: listar álbumes obtenidos de `GET /albums`
   (respuesta sin paginación en el backend; la paginación y filtrado se realizan
   en el cliente con `PAGE_SIZE = 10` y debounce en la barra de búsqueda).
2. **HU02 – Detalle de álbum**: consultar un álbum por `GET /albums/{id}` y
   presentar pistas musicales con formato de duración `mm:ss`, intérpretes asociados
   (`PerformerListItem`) con navegación directa a su perfil, y comentarios/reseñas
   de coleccionistas con calificación de 1 a 5 estrellas.
3. **HU03 – Catálogo de artistas / agrupaciones**: consultar y presentar el catálogo
   unificado de intérpretes mediante la agregación paralela de músicos (`GET /musicians`)
   y agrupaciones (`GET /bands`), con ordenamiento alfabético, filtro en tiempo real,
   paginación en cliente y tarjetas informativas con imagen y biografía resumida.
4. **HU04 – Detalle de artista / agrupación musical**: consultar el perfil completo de un
   intérprete (`GET /musicians/{id}`) o banda (`GET /bands/{id}`) integrando su biografía,
   fechas históricas localizadas, integrantes (o bandas del músico), premios asociados
   cruzados con `GET /prizes`, carrusel interactivo de álbumes (estilo vinilo 180g) con
   navegación bidireccional y alternador de favorito en memoria local sin re-consultas de red.
5. **HU05 – Listado de coleccionistas**: explorar la comunidad de coleccionistas mediante
   `GET /collectors`, con filtrado instantáneo por nombre, paginación en cliente y
   visualización de datos de contacto (teléfono y correo electrónico).
6. **HU06 – Detalle de coleccionista**: consultar el perfil integral de un coleccionista por
   `GET /collectors/{id}` unificado con sus álbumes en colección (`GET /collectors/{id}/albums`),
   artistas favoritos (`GET /collectors/{id}/performers` con enlace directo a su detalle) y
   comentarios emitidos (`GET /collectors/{id}/comments`).
7. **HU07 – Creación de nuevo álbum**: formulario interactivo para registrar un nuevo álbum
   mediante `POST /albums` (título, URL de carátula con previsualización reactiva, fecha de
   lanzamiento, selección de género musical [Classic, Salsa, Rock, Folk] y sello discográfico
   [Sony Music, EMI, Discos Fuentes, Elektra, Fania Records]), incluyendo validación
   estricta de campos obligatorios en el cliente.
8. **HU08 – Asociar canción a un álbum**: formulario para registrar una nueva pista en un álbum mediante POST /albums/{albumId}/tracks, mostrando el encabezado/resumen del álbum seleccionado. Permite ingresar el nombre de la canción (obligatorio, máximo 60 caracteres) y la duración en formato MM:SS (minutos ≥ 0, segundos entre 00 y 59), con validación en cliente y botón de envío habilitado solo cuando el formulario es válido. Tras una asociación exitosa, la app regresa al detalle del álbum y lo recarga para mostrar la pista recién agregada en la lista de canciones.

## Diagramas

### Diagrama de Contexto del Sistema
<img width="1266" height="651" alt="Sprint2Diagramas-1  Contexto del Sistema drawio" src="https://github.com/user-attachments/assets/457d61aa-fc6e-4856-9f0b-9348e58f5671" />

### Diagrama de Componentes
<img width="2460" height="892" alt="Sprint2Componentes drawio" src="https://github.com/user-attachments/assets/df76f982-0708-4452-89f2-3aad0a9f854f" />

### Diagrama Entidad Relacion
<img width="1062" height="610" alt="Sprint2Diagramas-4  Entidad-Relación drawio" src="https://github.com/user-attachments/assets/d7efaf00-fac8-4ba1-892b-fe12e76495e3" />

### Diagrama de Clases
<img width="1659" height="904" alt="Sprint2Diagramas-2  Diagrama de Clases drawio" src="https://github.com/user-attachments/assets/bf7c35c0-1bee-4b64-b5e2-7e5fd01da811" />

### Diagrama de Paquetes
<img width="1322" height="822" alt="Sprint2Diagramas-5  Paquetes del Proyecto drawio" src="https://github.com/user-attachments/assets/d347a7a7-1f64-4aa5-b419-1cbc8f03b734" />

---


[Inicio](Home) › [Inception](Inception) › Backlog / Planeación › **Backlog de producto**

---

Backlog de producto de Vinilos. El **MVP tiene 8 historias de usuario (HU01 – HU08)**, como lo piden las instrucciones del Inception, y debe estar listo al terminar el Sprint 3. Las historias HU09 a HU15 también están detalladas y quedan en el backlog, fuera del MVP.

Las tareas de cada historia están en el [Plan por sprint](Inception-Plan-por-sprint) y en el [tablero](Inception-Repositorio#tablero-del-proyecto).

## Resumen del backlog

Seleccione el identificador de una historia para ver su detalle.

### MVP (HU01 – HU08)

| Id | Nombre | Resumen | Puntos | Prioridad | Sprint |
|---|---|---|:-:|:-:|---|
| [HU01](#hu01) | Consultar catálogo de álbumes | Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan | 5 | 1 | Sprint 1 |
| [HU02](#hu02) | Consultar la información detallada de un álbum | Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él | 5 | 2 | Sprint 1 |
| [HU03](#hu03) | Consultar el listado de artistas | Como usuario visitante quiero ver el listado de artistas para escoger los que más me interesan | 5 | 3 | Sprint 2 |
| [HU04](#hu04) | Consultar la información detallada de un artista | Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él | 5 | 4 | Sprint 2 |
| [HU05](#hu05) | Consultar listado de coleccionistas | Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese | 3 | 6 | Sprint 3 |
| [HU06](#hu06) | Consultar la información detallada de coleccionista | Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales | 5 | 7 | Sprint 3 |
| [HU07](#hu07) | Crear un álbum | Como coleccionista quiero agregar un álbum al listado | 8 | 5 | Sprint 2 |
| [HU08](#hu08) | Asociar tracks con un álbum | Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo | 5 | 8 | Sprint 3 |
| | | **Total** | **41** | | |

> **Nota:** Los puntos, la prioridad y el sprint son una **propuesta inicial** para validar en el *planning poker* del equipo. La prioridad indica el orden de implementación (1 es la primera). Se cumple lo que exige el curso: 2 historias al terminar el Sprint 1, 5 al terminar el Sprint 2 y 8 al terminar el Sprint 3.

### Fuera del MVP (HU09 – HU15)

Estas historias se implementan solo si el equipo tiene capacidad después de completar el MVP.

| Id | Nombre | Resumen | Puntos sugeridos |
|---|---|---|:-:|
| [HU09](#hu09) | Comentar un álbum | Como coleccionista quiero comentar un álbum para dar a conocer mi opinión | 5 |
| [HU10](#hu10) | Agregar artistas favoritos | Como coleccionista quiero agregar mis artistas favoritos para que los demás usuarios conozcan mis gustos musicales | 3 |
| [HU11](#hu11) | Agregar álbum a coleccionista | Como coleccionista quiero agregar un álbum para poder venderlo o intercambiarlo | 5 |
| [HU12](#hu12) | Agregar músicos a una banda | Como coleccionista quiero agregar músicos a una banda para actualizar su información | 5 |
| [HU13](#hu13) | Crear premios | Como coleccionista quiero crear nuevos premios para poder asociarlos a los artistas | Por estimar |
| [HU14](#hu14) | Agregar un premio a un artista | Como coleccionista quiero agregar un premio a un artista para actualizar su información | Por estimar |
| [HU15](#hu15) | Agregar un álbum a un artista | Como coleccionista quiero agregar un álbum a un artista para actualizar su información | Por estimar |

## Prioridad y orden del MVP

| Sprint | Historias | Puntos | Por qué |
|---|---|:-:|---|
| Sprint 1 | [HU01](#hu01), [HU02](#hu02) | 10 | Primer sprint con Kotlin y MVVM: se construye la base de la app (arquitectura, conexión al API y navegación) con las dos historias de álbumes, que el resto de historias reutiliza. |
| Sprint 2 | [HU03](#hu03), [HU04](#hu04), [HU07](#hu07) | 18 | Los artistas siguen el mismo patrón de listado y detalle. HU07 es la historia más compleja y de mayor riesgo (formulario, validaciones y creación en el API), así que se adelanta para tener margen de corrección. |
| Sprint 3 | [HU05](#hu05), [HU06](#hu06), [HU08](#hu08) | 13 | Historias más sencillas que reutilizan lo construido. El sprint queda con menos puntos porque suma la revisión de accesibilidad, las pruebas de reconocimiento y exploración, y el examen final. |

Criterios usados:

1. **Dependencias:** cada listado va antes de su detalle (HU01 antes de HU02, HU03 antes de HU04, HU05 antes de HU06). HU07 agrega álbumes al catálogo de HU01 y HU08 agrega tracks al detalle de HU02.
2. **Riesgo primero:** la historia más compleja (HU07) se hace a mitad del proyecto, no al final.
3. **Temas del curso:** el Sprint 2 se enfoca en desempeño y el Sprint 3 en accesibilidad y consolidación, por eso el Sprint 3 lleva menos carga.
4. **Plan alternativo:** si la velocidad del Sprint 1 resulta menor a la esperada, intercambiar HU07 con HU05. Así, el Sprint 2 queda con HU03, HU04 y HU05 (13 puntos) y el Sprint 3 con HU06, HU07 y HU08 (18 puntos).

## Escala de estimación

> **Nota:** Propuesta para la sesión de *planning poker* del equipo.

- **Técnica:** *planning poker*. Cada integrante estima en secreto y se discuten las diferencias hasta llegar a un acuerdo.
- **Escala:** serie de Fibonacci: 1, 2, 3, 5, 8 y 13 puntos.
- **Historia de referencia:** [HU05](#hu05) vale **3 puntos**: un listado simple que consume un solo servicio del API.

| Puntos | Referencia |
|:-:|---|
| 3 | Listado simple con un solo servicio del API |
| 5 | Listado o detalle con varias secciones o varias fuentes de datos |
| 8 | Formulario con validaciones que crea información en el API |

## Detalle de las historias de usuario

Formato común para todas las historias. Los mockups se toman del [Prototipo UX/UI](Inception-Prototipo-UX-UI) y se guardan en `evidencias/inception/diseno/` (ver [Evidencias](Evidencias)).

### HU01

| Campo | Detalle |
|---|---|
| Identificador | HU01 |
| Nombre | Consultar catálogo de álbumes |
| Descripción | Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU02

| Campo | Detalle |
|---|---|
| Identificador | HU02 |
| Nombre | Consultar la información detallada de un álbum |
| Descripción | Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU03

| Campo | Detalle |
|---|---|
| Identificador | HU03 |
| Nombre | Consultar el listado de artistas |
| Descripción | Como usuario visitante quiero ver el listado de artistas para escoger los que más me interesan. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU04

| Campo | Detalle |
|---|---|
| Identificador | HU04 |
| Nombre | Consultar la información detallada de un artista |
| Descripción | Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU05

| Campo | Detalle |
|---|---|
| Identificador | HU05 |
| Nombre | Consultar listado de coleccionistas |
| Descripción | Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU06

| Campo | Detalle |
|---|---|
| Identificador | HU06 |
| Nombre | Consultar la información detallada de coleccionista |
| Descripción | Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU07

| Campo | Detalle |
|---|---|
| Identificador | HU07 |
| Nombre | Crear un álbum |
| Descripción | Como coleccionista quiero agregar un álbum al listado. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU08

| Campo | Detalle |
|---|---|
| Identificador | HU08 |
| Nombre | Asociar tracks con un álbum |
| Descripción | Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU09

| Campo | Detalle |
|---|---|
| Identificador | HU09 |
| Nombre | Comentar un álbum |
| Descripción | Como coleccionista quiero comentar un álbum para dar a conocer mi opinión. El comentario incluye un texto y una calificación de 1 a 5, queda asociado al coleccionista y todos los usuarios lo pueden ver en el detalle del álbum. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar comentario" en el detalle de un álbum solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar comentario", el sistema muestra un formulario con:<br>&nbsp;&nbsp;&nbsp;- **Comentario**: campo de texto obligatorio.<br>&nbsp;&nbsp;&nbsp;- **Calificación**: selección obligatoria de 1 a 5.<br>3. Si el comentario está vacío o solo tiene espacios, el sistema muestra junto al campo el mensaje: "Escribe un comentario."<br>4. Si no se selecciona una calificación, el sistema muestra el mensaje: "Selecciona una calificación de 1 a 5."<br>5. Al seleccionar "Publicar" con datos válidos, el sistema envía el comentario asociado al coleccionista con el que el usuario ingresó y deshabilita el botón mientras espera la respuesta, para evitar comentarios duplicados.<br>6. Si el comentario se publica correctamente, el sistema muestra el mensaje "Comentario publicado" y el comentario aparece en la sección de comentarios del álbum con su calificación.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible publicar el comentario. Revisa tu conexión e intenta de nuevo." y conserva lo escrito.<br>8. El sistema muestra un botón "Cancelar" que cierra el formulario y regresa al detalle del álbum sin publicar. |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

[Volver al resumen](#resumen-del-backlog)

### HU10

| Campo | Detalle |
|---|---|
| Identificador | HU10 |
| Nombre | Agregar artistas favoritos |
| Descripción | Como coleccionista quiero agregar mis artistas favoritos para que los demás usuarios conozcan mis gustos musicales. Los favoritos pueden ser músicos o bandas y se muestran en el detalle del coleccionista. |
| Criterios de aceptación | 1. El sistema muestra el botón "Agregar a favoritos" en el detalle de un artista (músico o banda) solo cuando el usuario ingresó como coleccionista.<br>2. Si el artista ya está en los favoritos del coleccionista, el sistema muestra en su lugar el texto "En tus favoritos" y no permite agregarlo de nuevo.<br>3. Al seleccionar "Agregar a favoritos", el sistema asocia el artista al coleccionista con el que el usuario ingresó, según el tipo de artista (músico o banda).<br>4. Mientras espera la respuesta, el sistema deshabilita el botón para evitar solicitudes duplicadas.<br>5. Si la operación es exitosa, el sistema muestra el mensaje "Agregado a tus favoritos" y el botón cambia a "En tus favoritos".<br>6. El artista agregado aparece en la sección "Artistas favoritos" del detalle del coleccionista.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el artista a tus favoritos. Intenta de nuevo." y el botón vuelve a su estado anterior. |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

[Volver al resumen](#resumen-del-backlog)

### HU11

| Campo | Detalle |
|---|---|
| Identificador | HU11 |
| Nombre | Agregar álbum a coleccionista |
| Descripción | Como coleccionista quiero agregar un álbum a mi colección para poder venderlo o intercambiarlo. Cada álbum de la colección tiene un precio y un estado que indica si está disponible para la venta o el intercambio. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar a mi colección" en el detalle de un álbum solo cuando el usuario ingresó como coleccionista.<br>2. Si el álbum ya está en la colección del coleccionista, el sistema muestra el texto "En tu colección" en lugar de la opción.<br>3. Al seleccionar "Agregar a mi colección", el sistema muestra un formulario con:<br>&nbsp;&nbsp;&nbsp;- **Precio**: campo numérico obligatorio.<br>&nbsp;&nbsp;&nbsp;- **Estado**: "Disponible" o "No disponible", con "Disponible" seleccionado por defecto.<br>4. Si el precio está vacío o no es mayor que 0, el sistema muestra junto al campo el mensaje: "Ingresa un precio mayor que 0."<br>5. Al seleccionar "Guardar" con datos válidos, el sistema agrega el álbum a la colección del coleccionista con el que el usuario ingresó y deshabilita el botón mientras espera la respuesta.<br>6. Si la operación es exitosa, el sistema muestra el mensaje "Álbum agregado a tu colección" y regresa al detalle del álbum.<br>7. El álbum agregado aparece en el detalle del coleccionista con su precio y su estado.<br>8. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el álbum a tu colección. Intenta de nuevo." y conserva los datos ingresados.<br>9. El sistema muestra un botón "Cancelar" que cierra el formulario sin guardar. |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

[Volver al resumen](#resumen-del-backlog)

### HU12

| Campo | Detalle |
|---|---|
| Identificador | HU12 |
| Nombre | Agregar músicos a una banda |
| Descripción | Como coleccionista quiero agregar músicos a una banda para actualizar su información. Un músico solo puede pertenecer a una banda a la vez, por lo que agregarlo a una banda lo retira de la anterior. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar músico" en el detalle de una banda solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar músico", el sistema muestra el listado de músicos que no son integrantes de esa banda. Para cada músico muestra:<br>&nbsp;&nbsp;&nbsp;- Nombre del músico.<br>&nbsp;&nbsp;&nbsp;- Banda a la que pertenece actualmente, si tiene.<br>3. Si no hay músicos disponibles, el sistema muestra el mensaje informativo: "No hay músicos disponibles para agregar a esta banda."<br>4. Al seleccionar un músico que no pertenece a ninguna banda, el sistema pide confirmación: "¿Agregar a [músico] a [banda]?"<br>5. Al seleccionar un músico que pertenece a otra banda, el sistema advierte: "[Músico] pertenece a [banda actual]. Si continúas, dejará esa banda y se unirá a [banda]." y solo lo agrega si el usuario confirma.<br>6. Si la operación es exitosa, el sistema muestra el mensaje "Músico agregado a la banda", regresa al detalle de la banda y el músico aparece en la sección de integrantes.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el músico. Intenta de nuevo."<br>8. El sistema muestra un botón "Volver" que regresa al detalle de la banda sin hacer cambios. |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

[Volver al resumen](#resumen-del-backlog)

### HU13

| Campo | Detalle |
|---|---|
| Identificador | HU13 |
| Nombre | Crear premios |
| Descripción | Como coleccionista quiero crear nuevos premios para poder asociarlos a los artistas. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU14

| Campo | Detalle |
|---|---|
| Identificador | HU14 |
| Nombre | Agregar un premio a un artista |
| Descripción | Como coleccionista quiero agregar un premio a un artista para actualizar su información. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

### HU15

| Campo | Detalle |
|---|---|
| Identificador | HU15 |
| Nombre | Agregar un álbum a un artista |
| Descripción | Como coleccionista quiero agregar un álbum a un artista para actualizar su información. |
| Criterios de aceptación | **[Por completar]** |
| Mockups | **[Por completar]** Imagen de la pantalla del prototipo (ver [Prototipo UX/UI](Inception-Prototipo-UX-UI)) |
| Autor | **[Por completar]** |

[Volver al resumen](#resumen-del-backlog)

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Repositorio](Inception-Repositorio) | [Inception](Inception) | [Plan por sprint](Inception-Plan-por-sprint) |

[Inicio](Home) › [Inception](Inception) › Backlog / Planeación › **Backlog de producto**

---

Backlog de producto de Vinilos. El **MVP tiene 8 historias de usuario (HU01 – HU08)**, como lo piden las instrucciones del Inception, y debe estar listo al terminar el Sprint 3. Las historias HU09 a HU15 también están detalladas y quedan en el backlog, fuera del MVP.

Las tareas de cada historia están en el [Plan por sprint](Inception-Plan-por-sprint) y en el [tablero](Inception-Repositorio#tablero-del-proyecto).

## Resumen del backlog

Seleccione el identificador de una historia para ver su detalle.

### MVP (HU01 – HU08)

| Id | Nombre | Resumen | Puntos | Sprint |
|---|---|---|:-:|---|
| [HU01](#hu01) | Consultar catálogo de álbumes | Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan | 5 | 1 |
| [HU02](#hu02) | Consultar la información detallada de un álbum | Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él | 8 | 1 |
| [HU03](#hu03) | Consultar el listado de artistas | Como usuario visitante quiero ver el listado de artistas para escoger los que más me interesan | 5 | 2 |
| [HU04](#hu04) | Consultar la información detallada de un artista | Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él | 8 | 2 |
| [HU05](#hu05) | Consultar listado de coleccionistas | Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese | 5 | 3 |
| [HU06](#hu06) | Consultar la información detallada de coleccionista | Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales | 5 | 3 |
| [HU07](#hu07) | Crear un álbum | Como coleccionista quiero agregar un álbum al listado | 8 | 3 |
| [HU08](#hu08) | Asociar tracks con un álbum | Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo | 3 | 2 |
| | | **Total** | 47 |  |

### Fuera del MVP (HU09 – HU15)

Estas historias se implementan solo si el equipo tiene capacidad después de completar el MVP.

| Id | Nombre | Resumen |
|---|---|---|
| [HU09](#hu09) | Comentar un álbum | Como coleccionista quiero comentar un álbum para dar a conocer mi opinión |
| [HU10](#hu10) | Agregar artistas favoritos | Como coleccionista quiero agregar mis artistas favoritos para que los demás usuarios conozcan mis gustos musicales |
| [HU11](#hu11) | Agregar álbum a coleccionista | Como coleccionista quiero agregar un álbum para poder venderlo o intercambiarlo |
| [HU12](#hu12) | Agregar músicos a una banda | Como coleccionista quiero agregar músicos a una banda para actualizar su información |
| [HU13](#hu13) | Crear premios | Como coleccionista quiero crear nuevos premios para poder asociarlos a los artistas |
| [HU14](#hu14) | Agregar un premio a un artista | Como coleccionista quiero agregar un premio a un artista para actualizar su información |
| [HU15](#hu15) | Agregar un álbum a un artista | Como coleccionista quiero agregar un álbum a un artista para actualizar su información |


## Escala de estimación

Historia base: HU02. Debido a que requiere el cargue de múltiples listados, comentarios, y sus respectivas navegaciones, se asignaron 8 PHU.
Se realizó Planning Poker para estimar las 8 historias del MVP.

## Detalle de las historias de usuario

Formato común para todas las historias. Los mockups se toman del [Prototipo UX/UI](Inception-Prototipo-UX-UI) y se guardan en `evidencias/inception/diseno/` (ver [Evidencias](Evidencias)).

### HU01

| Campo | Detalle |
|---|---|
| Identificador | HU01 |
| Nombre | Consultar catálogo de álbumes |
| Descripción | Como usuario visitante quiero navegar el catálogo de los álbumes para escoger los que más me interesan. |
| Criterios de aceptación | 1. Se deben visualizar todos los álbumes en una lista de manera paginada. <br> 2. Se deben ver el nombre, la caratula, genero y fecha de lanzamiento de cada álbum.<br> 3. Cada álbum en la lista debe tener un botón que permita navegar a la información detalla del álbum.<br> 4. Se debe contar con un filtro para hallar álbumes por nombre o genero. <br> 5. En caso de no contar con registros para mostrar se debe mostrar un mensaje notificando que no hay registros disponibles.<br> 6. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador.|
| Mockups | [Detalle](UIHU01) |
| Autor | Andres Romero |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la lista total y paginación en front end mostrando cada album | codificación | 2.5 | David Silva y Oliver Rodriguez | 1 | [#10](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/10) |
| 2 | Implantación de filtros en lista para nombre y genero de albumes | codificación | 1 | David Silva y Oliver Rodriguez | 1 | [#11](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/11) |
| 3 | Redirección a detalle del álbum desde cada uno de los álbumes del listado | codificación | 0.5 | David Silva y Oliver Rodriguez | 1 | [#12](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/12) |
| 4 | Implementación pruebas unitarias | Pruebas | 1 | David Silva y Oliver Rodriguez | 1 | [#62](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/62) |

[Volver al resumen](#resumen-del-backlog)

### HU02

| Campo | Detalle |
|---|---|
| Identificador | HU02 |
| Nombre | Consultar la información detallada de un álbum |
| Descripción | Como usuario visitante quiero ver el detalle de un álbum para ampliar la información sobre él. |
| Criterios de aceptación | 1. Se deben ver el nombre, la caratula, genero, descripción, disquera y fecha de lanzamiento de cada álbum.<br>2. Se debe ver la lista de canciones del álbum (se debe mostrar nombre, la caratula, genero y fecha de lanzamiento), de interpretes (bandas o músicos)(se debe mostrar nombre y la imagen), coleccionistas(se debe mostrar nombre y email) y comentarios (se debe mostrar rating, descripción y nombre del coleccionista) del álbum.<br>3. se debe poder navegar a los detalles de los interpretes o de las canciones del álbum. <br> 4. En caso de no contar con registros para mostrar en alguno de los listados de interpretes o de canciones del álbum se debe mostrar un mensaje notificando que no hay registros disponibles <br> 5. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador.|
| Mockups | [Detalle](UIHU02) |
| Autor | Andres Romero |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la información particular del álbum | codificación | 0.5 | Andrés Romero y Santiago Serrano | 1 | [#22](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/22) |
| 2 | Cargue de lista de canciones del álbum | codificación | 1 | Andrés Romero y Santiago Serrano | 1 | [#23](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/23) |
| 3 | Cargue de lista de interpretes del álbum | codificación | 1 | Andrés Romero y Santiago Serrano | 1 | [#24](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/24) |
| 4 | Cargue de lista de comentarios del álbum | codificación | 1 | Andrés Romero y Santiago Serrano | 1 | [#25](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/25) |
| 5 | Cargue de lista de coleccionistas del álbum | codificación | 1 | Andrés Romero y Santiago Serrano | 1 | [#26](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/26) |
| 6 | Redirección a detalle del álbum desde cada uno de los álbumes del listado | codificación | 0.5 | Andrés Romero y Santiago Serrano | 1 | [#27](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/27) |
| 7 | Implementación pruebas unitarias | Pruebas | 1 | Andrés Romero y Santiago Serrano | 1 | [#63](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/63) |

[Volver al resumen](#resumen-del-backlog)

### HU03

| Campo | Detalle |
|---|---|
| Identificador | HU03 |
| Nombre | Consultar el listado de artistas |
| Descripción | Como usuario visitante quiero ver el listado de artistas para escoger los que más me interesan. |
| Criterios de aceptación | 1. Se deben visualizar todos los artistas (músicos y bandas) en una lista de manera paginada. <br> 2. Se deben ver el nombre y la imagen de cada artista.<br> 3. Cada artista en la lista debe tener un botón que permita navegar a su información detalla.<br> 4. Se debe contar con un filtro para hallar artistas por nombre. <br> 5. En caso de no contar con registros para mostrar se debe mostrar un mensaje notificando que no hay registros disponibles.<br> 6. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador.|
| Mockups |[Detalle](UIHU03) |
| Autor | Andres Romero |

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la lista total y paginación en front end mostrando cada artista | codificación | 2.5 | David Silva y Santiago Serrano | 2 | [#28](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/28) |
| 2 | Implantación de filtros en lista para nombre de artistas | codificación | 1 | David Silva y Santiago Serrano | 2 | [#29](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/29) |
| 3 | Implantación de filtros en lista para tipo de artista (banda o musico) | codificación | 1 | David Silva y Santiago Serrano | 2 | [#30](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/30) |
| 4 | Redirección a detalle del artista desde cada uno de los artistas del listado | codificación | 0.5 | David Silva y Santiago Serrano | 2 | [#31](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/31) |
| 5 | Implementación pruebas unitarias | Pruebas | 1 | David Silva y Santiago Serrano | 2 | [#65](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/65) |

[Volver al resumen](#resumen-del-backlog)

### HU04

| Campo | Detalle |
|---|---|
| Identificador | HU04 |
| Nombre | Consultar la información detallada de un artista |
| Descripción | Como usuario visitante quiero ver el detalle de un artista para ampliar la información sobre él. |
| Criterios de aceptación |  1. Se deben ver el nombre, la imagen y fecha de fundación (banda) o de nacimiento (musico) de cada artista.<br>2. Se debe ver la lista de álbumes del artista (Se deben ver el nombre, la caratula, genero y fecha de lanzamiento) y de premios (Se deben ver el nombre y la organización) coleccionistas que siguen al artista (Se deben ver el nombre y correo), en caso de ser un musico se debe cargar si hace parte de una banda (se debe cargar la imagen y el nombre).<br>3. se debe poder navegar a los detalles de los álbumes, premios o las bandas en el caso de los musicos. <br> 4. En caso de no contar con registros para mostrar en alguno de los listados de álbumes, premios o las bandas se debe mostrar un mensaje notificando que no hay registros disponibles <br> 5. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador. |
| Mockups | [Detalle](UIHU04) |
| Autor | Andres Romero |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la información particular del artista | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#32](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/32) |
| 2 | Cargue de lista de álbumes del artista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#33](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/33) |
| 3 | Cargue de lista de premios del artista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#34](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/34) |
| 4 | Cargue de lista de bandas del artista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#35](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/35) |
| 5 | Cargue de lista de seguidores del artista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#36](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/36) |
| 6 | Redirección a detalle de álbumes | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#37](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/37) |
| 7 | Redirección a detalle de premios | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#38](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/38) |
| 8 | Redirección a detalle de bandas | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#39](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/39) |
| 9 | Redirección a detalle del coleccionista | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#40](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/40) |
| 10 | Implementación pruebas unitarias | Pruebas | 1.5 | Andrés Romero y Oliver Rodriguez | 2 | [#66](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/66) |

[Volver al resumen](#resumen-del-backlog)

### HU05

| Campo | Detalle |
|---|---|
| Identificador | HU05 |
| Nombre | Consultar listado de coleccionistas |
| Descripción | Como usuario visitante quiero consultar el listado de coleccionistas para seleccionar el que más me interese. |
| Criterios de aceptación | 1. Se deben visualizar todos los coleccionistas registrados en una lista de manera paginada. <br> 2. Se debe ver el nombre y email de cada coleccionista, así como la cantidad de albumes que tiene.<br> 3. Cada coleccionista en la lista debe tener un botón que permita navegar a su información detalla.<br> 4. Se debe contar con un filtro para hallar coleccionistas por nombre. <br> 5. En caso de no contar con registros para mostrar se debe mostrar un mensaje notificando que no hay coleccionistas registrados.<br> 6. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador. |
| Mockups | [Detalle](UIHU05) |
| Autor | David Silva |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la lista total y paginación para mostrar los coleccionistas | codificación | 2.5 | David Silva y Santiago Serrano | 3 | [#41](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/41) |
| 2 | Implantación de filtros en lista para nombre de coleccionista | codificación | 1 | David Silva y Santiago Serrano | 3 | [#42](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/42) |
| 3 | Redirección a detalle del coleccionista desde cada uno de los coleccionistas del listado | codificación | 0.5 | David Silva y Santiago Serrano | 3 | [#43](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/43) |
| 4 | Implementación de pruebas unitarias | Pruebas | 1 | David Silva y Santiago Serrano | 3 | [#67](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/67) |

[Volver al resumen](#resumen-del-backlog)

### HU06

| Campo | Detalle |
|---|---|
| Identificador | HU06 |
| Nombre | Consultar la información detallada de coleccionista |
| Descripción | Como usuario visitante quiero ver el detalle de un coleccionista para conocer sus gustos musicales. |
| Criterios de aceptación | 1. Se debe ver el nombre, teléfono y correo de cada coleccionista, junto con sus respectivos comentarios.<br>2. Se deben ver las listas de los albumes que posee (con su nombre, carátula, género y año), así como de sus artistas favoritos (con su nombre e imagen).<br>3. se debe poder navegar a los detalles de los álbumes y artistas listados. <br> 4. En caso de no contar con registros para mostrar en alguno de los listados álbumes o artistas se debe mostrar un mensaje notificando que no hay registros disponibles <br> 5. En caso de presentarse un error se debe mostrar un mensaje notificando e indicando que se comuniquen con el administrador. |
| Mockups | [Detalle](UIHU06) |
| Autor | David Silva |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue de la información particular del coleccionista | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 3 | [#45](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/45) |
| 2 | Cargue de lista de álbumes del coleccionista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 3 | [#46](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/46) |
| 3 | Cargue de lista de artistas favoritos del coleccionista | codificación | 1 | Andrés Romero y Oliver Rodriguez | 3 | [#47](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/47) |
| 4 | Redirección a detalle de álbumes | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 3 | [#48](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/48) |
| 5 | Redirección a detalle de artistas | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 3 | [#49](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/49) |
| 6 | Implementación de pruebas unitarias | Pruebas | 1 | Andrés Romero y Oliver Rodriguez | 3 | [#68](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/68) |

[Volver al resumen](#resumen-del-backlog)

### HU07

| Campo | Detalle |
|---|---|
| Identificador | HU07 |
| Nombre | Crear un álbum |
| Descripción | Como coleccionista quiero agregar un álbum al listado. |
| Criterios de aceptación | 1. Se debe solicitar introducir un  nombre, alfanumérico, no vacío, con máximo 100 caracteres. <br> 2. Se debe solicitar una imagen para la caratula del album. <br> 3. Se debe poder seleccionar la fecha de lanzamiento de un selector tipo calendario. <br> 4. Se debe poder ingresar descripción como valor alfanumérico, y género y sello discográfico de un selector. <br> 5. No se debe permitir la creación si falta ingresar algún campo. <br> 6. Al crear mediante el botón de Crear o Guardar, se debe confirmar la creación exitosa al usuario <br> 7. Se debe poder cancelar la creación, en cuyo caso no se crea el álbum y se notifica la cancelación al usuario. <br> 8. En caso de error al crear el album, este no e debe guardar. Se debe redirigir al listado de álbumes, y notificar al usuario del error.  |
| Mockups | [Detalle](UIHU07) |
| Autor | David Silva |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Creación de campos para nombre y descripción con validaciones | codificación | 1.5 | David Silva y Santiago Serrano | 3 | [#51](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/51) |
| 2 | Selectores de género y sello discográfico con validaciones | codificación | 1 | David Silva y Santiago Serrano | 3 | [#52](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/52) |
| 3 | Campo para cargue de la imagen de carátula del álbum | codificación | 1 | David Silva y Santiago Serrano | 3 | [#53](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/53) |
| 4 | Selector de fecha de lanzamiento del álbum | codificación | 1 | David Silva y Santiago Serrano | 3 | [#54](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/54) |
| 5 | Manejo de botones y redirecciones | codificación | 1 | David Silva y Santiago Serrano | 3 | [#55](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/55) |
| 6 | Manejo de error | codificación | 0.5 | David Silva y Santiago Serrano | 3 | [#56](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/56) |
| 7 | Implementación de pruebas unitarias | Pruebas | 2 | David Silva y Santiago Serrano | 3 | [#69](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/69) |

[Volver al resumen](#resumen-del-backlog)

### HU08

| Campo | Detalle |
|---|---|
| Identificador | HU08 |
| Nombre | Asociar tracks con un álbum |
| Descripción | Como coleccionista quiero agregar tracks a un álbum para actualizar el catálogo. |
| Criterios de aceptación | 1. Se debe poder ver el álbum al que se asocia la canción. <br> 2. Se debe poder ingresar el nombre y la duración de la canción en un formulario. <br> 2. Si alguno de los campos no se ingresa, no se debe permitir la asociación de la canción. <br> 3. Al confirmar, se debe realizar la asociación de la canción, y esta debe quedar asociada al album, y se debe redirigir al detalle del álbum. <br> 4. Se debe poder cancelar la asociación, en cuyo caso no se modifica la información y se retorna al detalle del album. <br> 5. En caso de error, no se debe modificar la información, y se debe regresar al detalle del álbum.  |
| Mockups | [Detalle](UIHU08) |
| Autor | David Silva |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Creación de campos para nombre y duración con validaciones | codificación | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#58](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/58) |
| 2 | Cargue de información del álbum | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#59](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/59) |
| 3 | Manejo de errores y botones | codificación | 0.5 | Andrés Romero y Oliver Rodriguez | 2 | [#60](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/60) |
| 4 | Implementación de pruebas unitarias | Pruebas | 1 | Andrés Romero y Oliver Rodriguez | 2 | [#70](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/70) |

[Volver al resumen](#resumen-del-backlog)

### HU09

| Campo | Detalle |
|---|---|
| Identificador | HU09 |
| Nombre | Comentar un álbum |
| Descripción | Como coleccionista quiero comentar un álbum para dar a conocer mi opinión. El comentario incluye un texto y una calificación de 1 a 5, queda asociado al coleccionista y todos los usuarios lo pueden ver en el detalle del álbum. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar comentario" en el detalle de un álbum solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar comentario", el sistema muestra un formulario con:<br>&nbsp;&nbsp;&nbsp;- **Comentario**: campo de texto obligatorio.<br>&nbsp;&nbsp;&nbsp;- **Calificación**: selección obligatoria de 1 a 5.<br>3. Si el comentario está vacío o solo tiene espacios, el sistema muestra junto al campo el mensaje: "Escribe un comentario."<br>4. Si no se selecciona una calificación, el sistema muestra el mensaje: "Selecciona una calificación de 1 a 5."<br>5. Al seleccionar "Publicar" con datos válidos, el sistema envía el comentario asociado al coleccionista con el que el usuario ingresó y deshabilita el botón mientras espera la respuesta, para evitar comentarios duplicados.<br>6. Si el comentario se publica correctamente, el sistema muestra el mensaje "Comentario publicado" y el comentario aparece en la sección de comentarios del álbum con su calificación.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible publicar el comentario. Revisa tu conexión e intenta de nuevo." y conserva lo escrito.<br>8. El sistema muestra un botón "Cancelar" que cierra el formulario y regresa al detalle del álbum sin publicar. |
| Mockups | [Detalle](UIHU09) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Mostrar la opción "Agregar comentario" en el detalle del álbum solo para coleccionista | codificación | 0.5 | | | [#74](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/74) |
| 2 | Formulario de comentario con selector de calificación de 1 a 5 | codificación | 1 | | | [#75](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/75) |
| 3 | Validaciones del comentario y de la calificación con sus mensajes | codificación | 0.5 | | | [#76](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/76) |
| 4 | Integración con `POST /albums/{albumId}/comments` con el coleccionista de la sesión | codificación | 1 | | | [#77](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/77) |
| 5 | Manejo de éxito, error y cancelación | codificación | 1 | | | [#78](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/78) |
| 6 | Implementación de pruebas unitarias | Pruebas | 1 | | | [#79](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/79) |

[Volver al resumen](#resumen-del-backlog)

### HU10

| Campo | Detalle |
|---|---|
| Identificador | HU10 |
| Nombre | Agregar artistas favoritos |
| Descripción | Como coleccionista quiero agregar mis artistas favoritos para que los demás usuarios conozcan mis gustos musicales. Los favoritos pueden ser músicos o bandas y se muestran en el detalle del coleccionista. |
| Criterios de aceptación | 1. El sistema muestra el botón "Agregar a favoritos" en el detalle de un artista (músico o banda) solo cuando el usuario ingresó como coleccionista.<br>2. Si el artista ya está en los favoritos del coleccionista, el sistema muestra en su lugar el texto "En tus favoritos" y no permite agregarlo de nuevo.<br>3. Al seleccionar "Agregar a favoritos", el sistema asocia el artista al coleccionista con el que el usuario ingresó, según el tipo de artista (músico o banda).<br>4. Mientras espera la respuesta, el sistema deshabilita el botón para evitar solicitudes duplicadas.<br>5. Si la operación es exitosa, el sistema muestra el mensaje "Agregado a tus favoritos" y el botón cambia a "En tus favoritos".<br>6. El artista agregado aparece en la sección "Artistas favoritos" del detalle del coleccionista.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el artista a tus favoritos. Intenta de nuevo." y el botón vuelve a su estado anterior. |
| Mockups | [Detalle](UIHU10) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Mostrar el botón "Agregar a favoritos" en el detalle del artista solo para coleccionista | codificación | 0.5 | | | [#80](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/80) |
| 2 | Consulta de favoritos con `GET /collectors/{collectorId}/performers` para mostrar "En tus favoritos" | codificación | 1 | | | [#81](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/81) |
| 3 | Integración con `POST /collectors/{collectorId}/musicians/{musicianId}` o `/bands/{bandId}` según el tipo de artista | codificación | 1 | | | [#82](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/82) |
| 4 | Manejo de éxito y error con el estado del botón | codificación | 0.5 | | | [#83](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/83) |
| 5 | Actualización de la sección "Artistas favoritos" en el detalle del coleccionista | codificación | 0.5 | | | [#84](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/84) |
| 6 | Implementación de pruebas unitarias | Pruebas | 1 | | | [#85](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/85) |

[Volver al resumen](#resumen-del-backlog)

### HU11

| Campo | Detalle |
|---|---|
| Identificador | HU11 |
| Nombre | Agregar álbum a coleccionista |
| Descripción | Como coleccionista quiero agregar un álbum a mi colección para poder venderlo o intercambiarlo. Cada álbum de la colección tiene un precio y un estado que indica si está disponible para la venta o el intercambio. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar a mi colección" en el detalle de un álbum solo cuando el usuario ingresó como coleccionista.<br>2. Si el álbum ya está en la colección del coleccionista, el sistema muestra el texto "En tu colección" en lugar de la opción.<br>3. Al seleccionar "Agregar a mi colección", el sistema muestra un formulario con:<br>&nbsp;&nbsp;&nbsp;- **Precio**: campo numérico obligatorio.<br>&nbsp;&nbsp;&nbsp;- **Estado**: "Disponible" o "No disponible", con "Disponible" seleccionado por defecto.<br>4. Si el precio está vacío o no es mayor que 0, el sistema muestra junto al campo el mensaje: "Ingresa un precio mayor que 0."<br>5. Al seleccionar "Guardar" con datos válidos, el sistema agrega el álbum a la colección del coleccionista con el que el usuario ingresó y deshabilita el botón mientras espera la respuesta.<br>6. Si la operación es exitosa, el sistema muestra el mensaje "Álbum agregado a tu colección" y regresa al detalle del álbum.<br>7. El álbum agregado aparece en el detalle del coleccionista con su precio y su estado.<br>8. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el álbum a tu colección. Intenta de nuevo." y conserva los datos ingresados.<br>9. El sistema muestra un botón "Cancelar" que cierra el formulario sin guardar. |
| Mockups | [Detalle](UIHU11) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Mostrar la opción "Agregar a mi colección" solo para coleccionista y verificar con `GET /collectors/{collectorId}/albums/{albumId}` si ya está en la colección | codificación | 1 | | | [#86](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/86) |
| 2 | Formulario de precio y estado (Disponible = `Active`, No disponible = `Inactive`) | codificación | 1 | | | [#87](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/87) |
| 3 | Validación del precio mayor que 0 (la API no la hace) | codificación | 0.5 | | | [#88](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/88) |
| 4 | Integración con `POST /collectors/{collectorId}/albums/{albumId}` | codificación | 1 | | | [#89](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/89) |
| 5 | Manejo de éxito, error y cancelación | codificación | 0.5 | | | [#90](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/90) |
| 6 | Mostrar precio y estado de los álbumes en el detalle del coleccionista | codificación | 0.5 | | | [#91](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/91) |
| 7 | Implementación de pruebas unitarias | Pruebas | 1 | | | [#92](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/92) |

[Volver al resumen](#resumen-del-backlog)

### HU12

| Campo | Detalle |
|---|---|
| Identificador | HU12 |
| Nombre | Agregar músicos a una banda |
| Descripción | Como coleccionista quiero agregar músicos a una banda para actualizar su información. Un músico solo puede pertenecer a una banda a la vez, por lo que agregarlo a una banda lo retira de la anterior. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar músico" en el detalle de una banda solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar músico", el sistema muestra el listado de músicos que no son integrantes de esa banda. Para cada músico muestra:<br>&nbsp;&nbsp;&nbsp;- Nombre del músico.<br>&nbsp;&nbsp;&nbsp;- Banda a la que pertenece actualmente, si tiene.<br>3. Si no hay músicos disponibles, el sistema muestra el mensaje informativo: "No hay músicos disponibles para agregar a esta banda."<br>4. Al seleccionar un músico que no pertenece a ninguna banda, el sistema pide confirmación: "¿Agregar a [músico] a [banda]?"<br>5. Al seleccionar un músico que pertenece a otra banda, el sistema advierte: "[Músico] pertenece a [banda actual]. Si continúas, dejará esa banda y se unirá a [banda]." y solo lo agrega si el usuario confirma.<br>6. Si la operación es exitosa, el sistema muestra el mensaje "Músico agregado a la banda", regresa al detalle de la banda y el músico aparece en la sección de integrantes.<br>7. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje: "No fue posible agregar el músico. Intenta de nuevo."<br>8. El sistema muestra un botón "Volver" que regresa al detalle de la banda sin hacer cambios. |
| Mockups | [Detalle](UIHU12) |
| Autor | [@Farid13-dev](https://github.com/Farid13-dev) |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Mostrar la opción "Agregar músico" en el detalle de la banda solo para coleccionista | codificación | 0.5 | | | [#93](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/93) |
| 2 | Cargue de músicos disponibles y su banda actual (cruce de `GET /musicians` con `GET /bands`) | codificación | 1.5 | | | [#94](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/94) |
| 3 | Diálogos de confirmación y advertencia de cambio de banda | codificación | 1 | | | [#95](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/95) |
| 4 | Integración con `POST /bands/{bandId}/musicians/{musicianId}` | codificación | 1 | | | [#96](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/96) |
| 5 | Manejo de éxito, error y botón Volver | codificación | 0.5 | | | [#97](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/97) |
| 6 | Implementación de pruebas unitarias | Pruebas | 1 | | | [#98](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/98) |

[Volver al resumen](#resumen-del-backlog)

### HU13

| Campo | Detalle |
|---|---|
| Identificador | HU13 |
| Nombre | Crear premios |
| Descripción | Como coleccionista quiero crear nuevos premios para poder asociarlos a los artistas. |
| Criterios de aceptación | 1. El sistema muestra la opción "Crear premio" solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Crear premio", el sistema muestra un formulario con los campos nombre y organización del premio.<br>3. El nombre y la organización son obligatorios; si alguno está vacío o contiene solo espacios, el sistema muestra un mensaje junto al campo correspondiente y no envía la solicitud.<br>4. Al seleccionar "Guardar" con datos válidos, el sistema crea el premio y deshabilita el botón mientras espera la respuesta para evitar solicitudes duplicadas.<br>5. Si la operación es exitosa, el sistema muestra el mensaje "Premio creado" y el premio queda disponible para asociarlo a un artista (HU14).<br>6. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje "No fue posible crear el premio. Intenta de nuevo." y conserva los datos ingresados.<br>7. El sistema muestra un botón "Cancelar" que cierra el formulario sin guardar. |
| Mockups | [Detalle](UIHU13) |
| Autor | @sdserranoa |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Construcción del formulario de creación de premios con campos de nombre y organización | codificación | 1 | | | |
| 2 | Validación de campos obligatorios y mensajes asociados | codificación | 0.5 | | | |
| 3 | Integración de la creación del premio con manejo de estados de éxito y error | codificación | 1 | | | |

[Volver al resumen](#resumen-del-backlog)

### HU14

| Campo | Detalle |
|---|---|
| Identificador | HU14 |
| Nombre | Agregar un premio a un artista |
| Descripción | Como coleccionista quiero agregar un premio a un artista para actualizar su información. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar un premio" en el detalle de un artista solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar un premio", el sistema muestra los premios que todavía no están asociados al artista; para cada premio muestra el nombre y la organización.<br>3. Si no hay premios disponibles para asociar, el sistema muestra el mensaje "No hay premios disponibles para agregar a este artista."<br>4. Al seleccionar un premio, el sistema lo asocia al artista y deshabilita la acción mientras espera la respuesta para evitar solicitudes duplicadas.<br>5. Si la operación es exitosa, el sistema muestra el mensaje "Premio agregado al artista", regresa al detalle del artista y el premio aparece en su lista de premios.<br>6. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje "No fue posible agregar el premio al artista. Intenta de nuevo."<br>7. El sistema muestra un botón "Volver" que regresa al detalle del artista sin hacer cambios. |
| Mockups | [Detalle](UIHU14) |
| Autor | @sdserranoa |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue y visualización de los premios disponibles para asociar al artista | codificación | 1 | | | |
| 2 | Asociación del premio seleccionado con el artista y actualización del detalle | codificación | 1 | | | |
| 3 | Manejo de estados sin premios disponibles, error y regreso sin cambios | codificación | 0.5 | | | |

[Volver al resumen](#resumen-del-backlog)

### HU15

| Campo | Detalle |
|---|---|
| Identificador | HU15 |
| Nombre | Agregar un álbum a un artista |
| Descripción | Como coleccionista quiero agregar un álbum a un artista para actualizar su información. |
| Criterios de aceptación | 1. El sistema muestra la opción "Agregar un álbum" en el detalle de un artista solo cuando el usuario ingresó como coleccionista.<br>2. Al seleccionar "Agregar un álbum", el sistema muestra los álbumes que todavía no están asociados al artista; para cada álbum muestra el nombre, la carátula, el género y la fecha de lanzamiento.<br>3. Si no hay álbumes disponibles para asociar, el sistema muestra el mensaje "No hay álbumes disponibles para agregar a este artista."<br>4. Al seleccionar un álbum, el sistema lo asocia al artista y deshabilita la acción mientras espera la respuesta para evitar solicitudes duplicadas.<br>5. Si la operación es exitosa, el sistema muestra el mensaje "Álbum agregado al artista", regresa al detalle del artista y el álbum aparece en su lista de álbumes.<br>6. Si no hay conexión o el servidor responde con error, el sistema muestra el mensaje "No fue posible agregar el álbum al artista. Intenta de nuevo."<br>7. El sistema muestra un botón "Volver" que regresa al detalle del artista sin hacer cambios. |
| Mockups | [Detalle](UIHU15) |
| Autor | @sdserranoa |

**Tareas**

| # | Tarea | Tipo | Estimación (h) | Responsable | Sprint | Issue |
|---|---|---|---|---|---|---|
| 1 | Cargue y visualización de los álbumes disponibles para asociar al artista | codificación | 1.5 | | | |
| 2 | Asociación del álbum seleccionado con el artista y actualización del detalle | codificación | 1 | | | |
| 3 | Manejo de estados sin álbumes disponibles, error y regreso sin cambios | codificación | 0.5 | | | |

[Volver al resumen](#resumen-del-backlog)

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Repositorio](Inception-Repositorio) | [Inception](Inception) | [Plan por sprint](Inception-Plan-por-sprint) |

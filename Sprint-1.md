[Inicio](Home) › **Sprint 1**

---

**Semanas:** 3 y 4 · **Fechas:** 19 de octubre al 1 de noviembre de 2026 · **Peso en la nota del curso:** 10 %

> **Tema del curso en este sprint:** **Diseño y arquitectura.** Patrones Model-View-ViewModel (MVVM, con Room), Repository y Service Adapter usando los componentes de Android Jetpack; pruebas de extremo a extremo (E2E) para aplicaciones nativas Android.

## Objetivo del sprint

> Al terminar el sprint, un usuario visitante puede consultar el catálogo de álbumes (HU01) y ver el detalle de cada álbum (HU02). La app consume BackVynils con la arquitectura MVVM, Repository y Service Adapter, y tiene pruebas E2E de las dos historias.

**Meta de historias de usuario:** 2 historias, HU01 y HU02 (13 puntos), según el [Plan por sprint](Inception-Plan-por-sprint).

## Entregables

| Entregable | Dónde está | Estado |
|---|---|:-:|
| APK listo para instalar | Release `sprint-1` en [Releases](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases) | Pendiente |
| Código de la app con las historias del sprint | Rama `main` del [repositorio](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos) | En progreso |
| README con instrucciones para resolver dependencias y hacer el *setup* | [README](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos#readme) | Pendiente |
| Repositorio: README, tablero, labels y milestones, issues, wiki y GitFlow | [Repositorio](Inception-Repositorio) | Pendiente |
| Diseño arquitectónico | Página `Sprint-1-Arquitectura` · *por crear* | Pendiente |
| Estrategia de pruebas | Página `Sprint-1-Estrategia-de-pruebas` · *por crear* | Pendiente |
| Artefactos de prueba (detalle abajo) | Página `Sprint-1-Artefactos-de-prueba` · *por crear* | Pendiente |
| Retrospectiva | Página `Sprint-1-Retrospectiva` · *por crear* | Pendiente |

### Artefactos de prueba de este sprint

| Artefacto | Contenido |
|---|---|
| Inventario de pruebas | Tabla con los casos de prueba de cada historia de usuario |
| Scripts / casos de prueba en Espresso | Código en el repositorio (`app/src/androidTest`), enlazado desde la página de artefactos |
| Reportes de defectos | Issues de los defectos encontrados, enlazadas desde la página de artefactos |

## Historias de usuario del sprint

Según el [Plan por sprint](Inception-Plan-por-sprint).

| Historia | Puntos | Responsables | Estado |
|---|:-:|---|:-:|
| [HU01](Inception-Backlog-de-producto#hu01): Consultar catálogo de álbumes ([#1](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/1)) | 5 | David Silva y Oliver Rodriguez | En progreso |
| [HU02](Inception-Backlog-de-producto#hu02): Consultar la información detallada de un álbum ([#13](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/13)) | 8 | Andrés Romero y Santiago Serrano | En progreso |

### Avance de la semana 3

Corte del domingo 25 de octubre de 2026.

| Historia | Tarea | Issue | Estado |
|---|---|:-:|:-:|
| HU01 | Cargue de la lista total y paginación en la app. Integrada en `develop` con el [PR #102](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/102), que incluye pruebas del ViewModel, de la pantalla en Compose y del contrato JSON | [#10](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/10) | Terminada |
| HU01 | Filtros por nombre y género | [#11](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/11) | Pendiente |
| HU01 | Navegación al detalle del álbum | [#12](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/12) | Pendiente |
| HU01 | Pruebas unitarias | [#62](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/62) | En progreso |
| HU02 | Cargue de la información del álbum. Vista básica del detalle en la rama `feature/HU02-detalle-album` | [#22](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/22) | En progreso |
| HU02 | Listas de canciones, intérpretes, comentarios y coleccionistas | [#23](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/23) – [#26](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/26) | Pendiente |
| HU02 | Navegación desde el listado y pruebas unitarias | [#27](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/27), [#63](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/63) | Pendiente |
| HU01 y HU02 | Pruebas E2E de la iteración | [#64](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/64) | Pendiente |

## Seguimiento semanal

| Semana | Fecha | Qué pasa | Captura del tablero |
|:-:|---|---|---|
| 3 | Dom. 25 oct., 11:59 p. m. | Envío del avance de la iteración | https://github.com/users/sdserranoa/projects/3/views/1?filterQuery=iteration%3A%22Iteration+1%22|
| 4 | Dom. 1 nov., 11:59 p. m. | Entrega de la iteración terminada | **[Por completar]** |
| — | Mié. 4 nov., 11:59 p. m. | Plazo para recibir la retroalimentación de la entrega | — |

## Reuniones

| Semana | Acta | Evidencia |
|:-:|---|:-:|
| 3 | [Acta semana 3](Sprint-1-Acta-semana-3) · lunes 19 de octubre | Sí |
| 4 | `Sprint-1-Acta-semana-4` · *por crear* | Pendiente |

## Comentarios Uniandes

Comentarios recibidos sobre este sprint y cómo se incorporaron en la siguiente entrega. Página `Sprint-1-Comentarios-Uniandes` · *por crear* (misma estructura que [Comentarios Uniandes](Inception-Comentarios-Uniandes) del Inception).

---

> **Cómo crear las páginas *por crear*:** al empezar el sprint, usen el botón **New page** de la wiki con el nombre exacto que aparece aquí (por ejemplo `Sprint-1-Arquitectura`). Luego cambien el nombre en esta página por un enlace, por ejemplo `[Diseño arquitectónico](Sprint-1-Arquitectura)`, y agréguenlo a la barra lateral (`_Sidebar`). Las capturas y los reportes van en `evidencias/sprint-1/` (ver [Evidencias](Evidencias)).

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Comentarios Uniandes](Inception-Comentarios-Uniandes) | [Inicio](Home) | [Sprint 2](Sprint-2) |

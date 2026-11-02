[Inicio](Home) › **Sprint 1**

---

**Semanas:** 3 y 4 · **Fechas:** 19 de octubre al 1 de noviembre de 2026 · **Peso en la nota del curso:** 10 %

> **Tema del curso en este sprint:** **Diseño y arquitectura.** Patrones Model-View-ViewModel (MVVM, con Room), Repository y Service Adapter usando los componentes de Android Jetpack; pruebas de extremo a extremo (E2E) para aplicaciones nativas Android.

## Objetivo del sprint

> Al terminar el sprint, un usuario visitante puede consultar el catálogo de álbumes (HU01) y ver el detalle de cada álbum (HU02). La app consume BackVynils con la arquitectura MVVM, Repository y Service Adapter, y tiene pruebas E2E de las dos historias.

**Meta de historias de usuario:** 2 historias, HU01 y HU02 (13 puntos), según el [Plan por sprint](Inception-Plan-por-sprint).

## Entregables

| Entregable | Dónde está |
|---|---|
| APK listo para instalar | [Release v2026.11.01](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/tag/v2026.11.01) · [`vinilos-sprint1.apk`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/download/v2026.11.01/vinilos-sprint1.apk) · [Release y APK](Release-Sprint1) |
| Código de la app con las historias del sprint | Rama `main` del [repositorio](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos) |
| README con instrucciones para resolver dependencias y hacer el *setup* | [README](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos#readme) |
| Repositorio: README, tablero, labels y milestones, issues, wiki y GitFlow | [Repositorio](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki) |
| Planeación Sprint | [Planeación](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Sprint1-Planeacion) |
| Diseño arquitectónico | [Diseño arquitectónico](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Diseno-Arquitectonico-Sprint1) |
| Estrategia de pruebas | [Estrategia de Pruebas](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Estrategia-Pruebas-Sprint1) |
| Artefactos de prueba (detalle abajo) | [Artefactos de prueba](Sprint-1-Artefactos-de-prueba) · [Sesión E2E manual](Sprint-1-Sesion-E2E-manual) |
| Retrospectiva | Página `Sprint-1-Retrospectiva` · *por crear* |

### Artefactos de prueba de este sprint

| Artefacto | Contenido |
|---|---|
| Inventario de pruebas | [Inventario](Sprint-1-Artefactos-de-prueba#1-inventario-de-pruebas-automatizadas): 56 casos automatizados y 14 escenarios E2E manuales |
| Scripts / casos de prueba en Espresso | [`app/src/androidTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/tree/develop/app/src/androidTest/java/com/example/misw4203_tsdc_vinilos): E2E con Jetpack Compose UI Test sobre Espresso |
| Reportes de defectos | [Reporte de defectos](Sprint-1-Artefactos-de-prueba#5-reporte-de-defectos): D-01 y observaciones de UX |

## Historias de usuario del sprint

Según el [Plan por sprint](Inception-Plan-por-sprint).

| Historia | Puntos | Responsables | Estado |
|---|:-:|---|:-:|
| [HU01](Inception-Backlog-de-producto#hu01): Consultar catálogo de álbumes ([#1](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/1)) | 5 | David Silva y Oliver Rodriguez | Done |
| [HU02](Inception-Backlog-de-producto#hu02): Consultar la información detallada de un álbum ([#13](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/13)) | 8 | Andrés Romero y Santiago Serrano | Done |

## Reuniones

| Semana | Acta | Evidencia |
|:-:|---|:-:|
| 3 | [Acta semana 3](Sprint-1-Acta-semana-3) · lunes 19 de octubre | Sí |
| 4 | [Acta semana 4](Sprint-1-Acta-semana-4) · lunes 26 de octubre | Sí |

## Comentarios Uniandes

Comentarios recibidos sobre este sprint y cómo se incorporaron en la siguiente entrega. Página `Sprint-1-Comentarios-Uniandes` · *por crear* (misma estructura que [Comentarios Uniandes](Inception-Comentarios-Uniandes) del Inception).

---

> **Cómo crear las páginas *por crear*:** al empezar el sprint, usen el botón **New page** de la wiki con el nombre exacto que aparece aquí (por ejemplo `Sprint-1-Arquitectura`). Luego cambien el nombre en esta página por un enlace, por ejemplo `[Diseño arquitectónico](Sprint-1-Arquitectura)`, y agréguenlo a la barra lateral (`_Sidebar`). Las capturas y los reportes van en `evidencias/sprint-1/` (ver [Evidencias](Evidencias)).

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Comentarios Uniandes](Inception-Comentarios-Uniandes) | [Inicio](Home) | [Sprint 2](Sprint-2) |

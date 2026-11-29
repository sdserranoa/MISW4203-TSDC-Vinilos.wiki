[Inicio](Home) › **Sprint 3**

---

**Semanas:** 7 y 8 · **Fechas:** 16 al 29 de noviembre de 2026 · **Peso en la nota del curso:** 25 %

> **Tema del curso en este sprint:** **Accesibilidad, usabilidad y consolidación del producto.** Estrategia de accesibilidad y usabilidad, y evaluación de la calidad con una estrategia de pruebas que cubre aspectos funcionales y atributos de calidad.

## Objetivo del sprint

Consolidar el MVP con las 8 historias de usuario, aplicar buenas prácticas de accesibilidad y evaluar la calidad de la app con pruebas de regresión, de reconocimiento, revisión de accesibilidad y perfilamiento del desempeño, para publicar la versión 3.0 ([Planeación sprint 3](Sprint3-Planeacion)).

**Meta de historias de usuario:** **las 8 historias de usuario** del MVP implementadas.

## Entregables

| Entregable | Dónde está | Estado |
|---|---|:-:|
| APK listo para instalar | Release [Vinilos 3.0 · Sprint 3 (v2026.11.28)](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases/tag/v2026.11.28) · [Release y APK](Release-Sprint3) | Listo |
| Código de la app con las 8 historias | Rama `main` del [repositorio](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos), tag `v2026.11.28` | Listo |
| README con instrucciones para resolver dependencias y hacer el *setup* | [README](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/blob/main/README.md) | Listo |
| Retrospectiva del Sprint 2, con gráfica de velocidad y reflexión | [Retrospectiva Sprint 2](Sprint2-Retrospectiva) | Listo |
| Planeación del sprint | [Planeación sprint 3](Sprint3-Planeacion) | Listo |
| Diseño arquitectónico | [Diseño arquitectónico](Diseno-Arquitectonico-Sprint3) | Listo |
| Estrategia de pruebas | [Estrategia de pruebas](Estrategia-Pruebas-Sprint3) | Listo |
| Artefactos de prueba (detalle abajo) | [Artefactos de prueba](Sprint-3-Artefactos-de-prueba) | Listo |
| Retrospectiva del Sprint 3 | [Retrospectiva](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Sprint3-Retrospectiva) | Listo |

### Artefactos de prueba de este sprint

| Artefacto | Dónde está | Estado |
|---|---|:-:|
| Inventario de pruebas | [Artefactos de prueba › Inventario](Sprint-3-Artefactos-de-prueba#1-inventario-de-pruebas-automatizadas) | Listo |
| Scripts / casos de prueba en Espresso | [`app/src/androidTest`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/tree/main/app/src/androidTest/java/com/example/misw4203_tsdc_vinilos) · 22 de 22 en 3 dispositivos | Listo |
| Pruebas de reconocimiento aleatorias y de exploración sistemática | [Pruebas de reconocimiento](Sprint-3-Pruebas-de-reconocimiento) | Listo |
| Revisión de accesibilidad | [Revisión de accesibilidad](Sprint-3-Revision-de-accesibilidad) · Accessibility Scanner en las 8 historias | Listo |
| Reportes de defectos | Issues [#123](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/123) y [#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124) · [Artefactos de prueba › Defectos](Sprint-3-Artefactos-de-prueba#4-reporte-de-defectos-del-sprint) | Listo |
| Análisis de desempeño | [Análisis de desempeño](Sprint-3-Analisis-de-desempeno) · 8 historias en 3 dispositivos | Listo |

## Historias de usuario del sprint

Las 8 historias del MVP se implementaron en los sprints 1 y 2. En este sprint se consolidan: ajustes de accesibilidad, corrección de defectos y pruebas de regresión ([Planeación sprint 3](Sprint3-Planeacion)).

| Historia | PHU | Responsable | Issue | Estado |
|---|:-:|---|---|:-:|
| HU01 | 5 | David Silva y Oliver Rodriguez | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/1) | Completado |
| HU02 | 8 | Andrés Romero y Santiago Serrano | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/13) | Completado |
| HU03 | 5 | David Silva | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/14) | Completado |
| HU04 | 8 | Andrés Romero | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/15) | Completado |
| HU05 | 5 | Oliver Rodriguez | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/20) | Completado |
| HU06 | 5 | Oliver Rodriguez | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/21) | Completado |
| HU07 | 8 | Santiago Serrano | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/16) | Completado |
| HU08 | 3 | David Silva | [Issue](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/17) | Completado |

## Defectos del sprint

| ID | Defecto | Issue | Corrección | Estado |
|---|---|---|---|:-:|
| D-03 | En Android 6.0 el buscador de la pantalla destino tomaba el foco y abría el teclado | [#124](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/124) | PR [#126](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/126) | Cerrado |
| D-04 | La pantalla Agregar canción mostraba el título «Nuevo Álbum» | [#123](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues/123) | PR [#125](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/pull/125) | Cerrado |

## Reuniones

| Semana | Acta | Evidencia |
|:-:|---|:-:|
| 7 | [Acta semana 7](Sprint-3-Acta-semana-7) | Listo |
| 8 | [Acta semana 8](Sprint-3-Acta-semana-8) | Listo |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Sprint 2](Sprint-2) | [Inicio](Home) | *Fin de la wiki* |

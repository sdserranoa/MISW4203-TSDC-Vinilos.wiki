[Inicio](Home) › [Inception](Inception) › **Repositorio**

---

Configuración del repositorio y de las herramientas de seguimiento del proyecto en GitHub.

## Enlaces

| Recurso | Enlace |
|---|---|
| Repositorio público | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos |
| Wiki | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki |
| Issues | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues |
| Tablero | https://github.com/users/sdserranoa/projects/3/views/3 |
| README (instalación y *setup*) | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos#readme |
| Releases (APK de cada sprint) | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/releases |

## Tablero del proyecto

El tablero tiene como mínimo estas columnas, en este orden. Cada tarea del [backlog](Inception-Backlog-de-producto) es una issue del tablero, con responsable, milestone y etiquetas.

```mermaid
flowchart LR
    A["TO-DO"] --> B["Diseño"] --> C["Implementación"] --> D["Integración"] --> E["Pruebas"] --> F["Done"]
```

| Columna | Qué significa |
|---|---|
| **TO-DO** | La tarea está planeada y nadie la ha empezado |
| **Diseño** | Se está diseñando la solución o la pantalla |
| **Implementación** | Se está escribiendo el código |
| **Integración** | El código está en un pull request o se está integrando con el resto de la app |
| **Pruebas** | Se están escribiendo o ejecutando las pruebas |
| **Done** | Cumple la definición de terminado de [Equipo y contrato](Equipo-y-contrato) |

## Milestones

Un milestone por cada sprint de desarrollo. Cada tarea está asignada al milestone del sprint en que se implementará.

| Sprint | Fechas | Milestone | Historias de usuario | Puntos |
|---|---|---|---|---|
| Sprint 1 | 19 oct. – 1 nov. 2026 | [Milestone 1](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/milestone/1) | HU01 y HU02 | 13 |
| Sprint 2 | 2 – 15 nov. 2026 | [Milestone 2](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/milestone/2) | HU03, HU04 y HU08 | 16 |
| Sprint 3 | 16 – 29 nov. 2026 | [Milestone 3](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/milestone/3) | HU05, HU06 y HU07 | 18 |

## Etiquetas

Cada issue lleva la etiqueta de su historia de usuario y, si es una tarea, la de su tipo. Sirven para filtrar el tablero y la lista de issues; por ejemplo, `label:HU04` o `label:pruebas`. Lista completa: [etiquetas del repositorio](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/labels).

| Etiqueta | Uso |
|---|---|
| `HU01` … `HU12` | Historia de usuario a la que pertenece la issue |
| `codificación` | Tarea de desarrollo del código de la app |
| `pruebas` | Tarea de pruebas, unitarias o E2E |
| [`fuera-mvp`](https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues?q=is%3Aissue+label%3Afuera-mvp) | Historias HU09 a HU15 y sus tareas. No tienen milestone porque el MVP es HU01 a HU08 |
| `bug` | Defecto encontrado en las pruebas (desde el Sprint 1) |

## GitFlow

El repositorio se organiza con **GitFlow**, como lo exige el proyecto: una rama para *releases*, una rama de desarrollo e integración y una rama por cada funcionalidad.

```mermaid
gitGraph
    commit id: "Versión inicial"
    branch develop
    checkout develop
    commit id: "Estructura del proyecto"
    branch feature/HU01
    checkout feature/HU01
    commit id: "Catálogo de álbumes"
    checkout develop
    merge feature/HU01 id: "PR squash HU01"
    branch release/1.0.0
    checkout release/1.0.0
    commit id: "Preparación de la versión"
    checkout main
    merge release/1.0.0 tag: "v1.0.0"
    checkout develop
    merge release/1.0.0 id: "Integrar release"
```

| Rama | Para qué | Regla |
|---|---|---|
| `main` | Rama principal que contiene las versiones estables publicadas. | Solo recibe merges desde Release, luego de haber revisado el PR y aprobado la ejecución de todas las pruebas manuales y automatizadas. |
| `release` | Prepara la versión, permite realizar ajustes finales | Se crea a partir de Develop con commits que contengan "#RELEASE". |
| `develop` | Desarrollo e integración | Recibe las funcionalidades por pull requests desde ramas feature/ mediante commits que contengan "#DONE" |
| `feature/…` | Una rama por funcionalidad o tarea, creada desde `develop` | El pull request lo aprueba manualmente otro integrante después de revisar el código y ejecutar las pruebas correspondientes |

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Inception](Inception) | [Inception](Inception) | [Backlog de producto](Inception-Backlog-de-producto) |

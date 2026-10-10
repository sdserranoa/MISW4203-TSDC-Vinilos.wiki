[Inicio](Home) › [Inception](Inception) › **Repositorio**

---

Configuración del repositorio y de las herramientas de seguimiento del proyecto en GitHub.

## Enlaces

| Recurso | Enlace |
|---|---|
| Repositorio público | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos |
| Wiki | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki |
| Issues | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues |
| Tablero | **[Por completar]** |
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

**Evidencia: captura del tablero**

> **[Por completar]** Insertar la captura guardada en `evidencias/inception/tablero/` (ver [Evidencias](Evidencias)).

## Milestones

Un milestone por cada sprint de desarrollo. Cada tarea está asignada al milestone del sprint en que se implementará.

| Milestone | Inicio | Vence | Enlace |
|---|---|---|---|
| Sprint 1 | 19 oct. 2026 | 1 nov. 2026 | **[Por completar]** |
| Sprint 2 | 2 nov. 2026 | 15 nov. 2026 | **[Por completar]** |
| Sprint 3 | 16 nov. 2026 | 29 nov. 2026 | **[Por completar]** |

**Evidencia: captura de los milestones con sus fechas**

> **[Por completar]** Insertar la captura guardada en `evidencias/inception/tablero/`.

## Etiquetas

Etiquetas que definió el equipo para clasificar las issues.

| Etiqueta | Uso |
|---|---|
| **[Por completar]** | |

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
    branch feature/HU02
    checkout feature/HU02
    commit id: "Detalle de álbum"
    checkout develop
    merge feature/HU02 id: "PR squash HU02"
    checkout main
    merge develop tag: "sprint-1"
```

| Rama | Para qué | Regla |
|---|---|---|
| `main` | *Releases*: la versión que se entrega al final de cada sprint | Solo recibe código de `develop` después de ejecutar **todas las pruebas en diferentes dispositivos y versiones de la API de Android** |
| `develop` | Desarrollo e integración | Recibe las funcionalidades por pull request, con **squash and merge** |
| `feature/…` | Una rama por funcionalidad o tarea, creada desde `develop` | El pull request lo aprueba otro integrante **después de revisar el código y ejecutar las pruebas locales** |

### Flujo de un pull request

1. Crear la rama `feature/…` desde `develop` y enlazarla a su issue.
2. Abrir el pull request hacia `develop`, mencionando la issue (por ejemplo `Closes #12`).
3. Otro integrante revisa el código, ejecuta las pruebas en local y aprueba.
4. Integrar con **Squash and merge** y borrar la rama.
5. Al cerrar el sprint: pasar `develop` a `main` tras las pruebas completas y publicar un *release* con el APK.

> **[Por completar]** Convención de nombres de ramas y de mensajes de commit que acuerde el equipo (por ejemplo `feature/HU01-catalogo-albumes`).

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Inception](Inception) | [Inception](Inception) | [Backlog de producto](Inception-Backlog-de-producto) |

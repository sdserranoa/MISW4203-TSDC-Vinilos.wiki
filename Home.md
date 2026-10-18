<h1 align="center">Vinilos</h1>

<p align="center">
  <b>App móvil para coleccionistas de vinilos</b><br>
  MISW4203 · Ingeniería de software para aplicaciones móviles · Universidad de los Andes
</p>


---

**Vinilos** es una aplicación **Android nativa en Kotlin**, construida con el patrón **MVVM**, que consume la API REST [BackVynils](https://github.com/TheSoftwareDesignLab/BackVynils). Permite consultar el catálogo de álbumes, artistas y coleccionistas, y a los coleccionistas, crear álbumes y agregarles canciones. El MVP incluye las historias de usuario **HU01 a HU08**.

## Sobre el proyecto

The Software Design Company (TSDC) nos contrató para crear la versión móvil de Vinilos. El reto es replicar la funcionalidad de la versión web teniendo en cuenta las restricciones de los dispositivos móviles: hardware, políticas del sistema operativo Android y su modelo de programación.

| Producto | Proceso |
|---|---|
| App para dispositivos **Android**, desarrollada en **Kotlin** | Repositorio en **GitHub** organizado con **GitFlow** |
| Consume una **API REST** similar a la de la versión web | Equipos de **4 personas** |
| | **8 semanas**, proceso iterativo e incremental: 2 de *inception* y 3 iteraciones de 2 semanas |

## Equipo

| Integrante | Rol | GitHub |
|---|---|---|
| David Felipe Silva Chacón | Scrum Master y desarrollador | [@David-Silva-Chacon](https://github.com/David-Silva-Chacon) |
| Andrés Esteban Romero Romero | Desarrollador | [@ae-romeror](https://github.com/ae-romeror) |
| Oliver Farid Rodriguez Morales | Desarrollador, responsable de la wiki | [@Farid13-dev](https://github.com/Farid13-dev) |
| Santiago De Jesus Serrano Ayarza | Desarrollador | [@sdserranoa](https://github.com/sdserranoa) |

Trabajamos con Scrum y nos reunimos los **lunes a las 8:00 p. m.** Compromisos, roles y reuniones: [Equipo y contrato](Equipo-y-contrato).

## Secciones de la wiki

| Sección | Qué encuentra | Semanas |
|---|---|:-:|
| [Equipo y contrato](Equipo-y-contrato) | Integrantes, roles, franja de los lunes y reglas de trabajo | Todo el curso |
| [Evidencias](Evidencias) | Dónde y cómo subir actas, capturas y videos | Todo el curso |
| [Inception](Inception) | Repositorio, backlog y planeación, diseño UX/UI, reuniones y retrospectiva | 1 – 2 |
| [Sprint 1](Sprint-1) | Arquitectura MVVM, Repository y Service Adapter; pruebas E2E | 3 – 4 |
| [Sprint 2](Sprint-2) | Desempeño: buen manejo de memoria y CPU | 5 – 6 |
| [Sprint 3](Sprint-3) | Accesibilidad, usabilidad y consolidación del producto | 7 – 8 |

## Entregables por iteración

Cada sprint de desarrollo entrega el APK, el código y la documentación. Todos los documentos se organizan por sprint en esta wiki.

| Entregable | Inception | Sprint 1 | Sprint 2 | Sprint 3 |
|---|:-:|:-:|:-:|:-:|
| Repositorio, tablero, labels, milestones e issues | Sí | Sí | Sí | Sí |
| Backlog y planeación (producto y por iteración) | Sí | | | |
| Diseño UX/UI | Sí | | | |
| README con instrucciones de instalación y *setup* | | Sí | Sí | Sí |
| Ramas según GitFlow | | Sí | Sí | Sí |
| APK listo para instalar | | Sí | Sí | Sí |
| Historias de usuario implementadas | | 2 (recomendado) | **5** | **8** |
| Diseño arquitectónico | | Sí | Sí | Sí |
| Estrategia de pruebas | | Sí | Sí | Sí |
| Inventario de pruebas, scripts en Espresso y reportes de defectos | | Sí | Sí | Sí |
| Análisis de desempeño | | | Sí | Sí |
| Pruebas de reconocimiento aleatorias y de exploración sistemática | | | | Sí |
| Revisión de accesibilidad | | | | Sí |
| Retrospectiva | Sí | Sí | Sí | Sí |


## Calendario

Las iteraciones terminan los domingos y las entregas vencen a las **11:59 p. m., hora Colombia (GMT-5)**. Solo cuentan las versiones de la wiki guardadas antes de esa hora. La primera semana de cada iteración se envía un avance, y la retroalimentación de cada entrega llega a más tardar el **miércoles siguiente**.

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Inception
    Semanas 1 y 2           :active, inc, 2026-10-05, 14d
    Entrega Inception       :milestone, m0, 2026-10-18, 0d
    section Sprint 1
    Semanas 3 y 4           :s1, 2026-10-19, 14d
    Entrega Sprint 1        :milestone, m1, 2026-11-01, 0d
    section Sprint 2
    Semanas 5 y 6           :s2, 2026-11-02, 14d
    Entrega Sprint 2        :milestone, m2, 2026-11-15, 0d
    section Sprint 3
    Semanas 7 y 8           :s3, 2026-11-16, 14d
    Entrega Sprint 3        :milestone, m3, 2026-11-29, 0d
```

| Iteración | Fechas | Revisión de avance | Entrega |
|---|---|:-:|:-:|
| Inception | 5 – 18 oct. | Dom. 11 oct. | Dom. 18 oct. |
| Sprint 1 | 19 oct. – 1 nov. | Dom. 25 oct. | Dom. 1 nov. |
| Sprint 2 | 2 – 15 nov. | Dom. 8 nov. | Dom. 15 nov. |
| Sprint 3 | 16 – 29 nov. | Dom. 22 nov. | Dom. 29 nov. |

## Enlaces del proyecto

| Recurso | Enlace |
|---|---|
| Repositorio de código | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos |
| Tablero del proyecto | https://github.com/users/sdserranoa/projects/3/views/1 |
| Milestones | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/milestones |
| Issues | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/issues |
| Prototipo UX/UI | https://github.com/sdserranoa/MISW4203-TSDC-Vinilos/wiki/Inception-Prototipo-UX-UI |
| API (backend) | https://github.com/TheSoftwareDesignLab/BackVynils |

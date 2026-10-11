[Inicio](Home) › **Evidencias**

---

Guía para que todo el equipo suba las evidencias de la misma forma y el equipo Uniandes las encuentre rápido.

##Listado Evidencias reuniones semanales

[Evidencia reunión semana 1](Evidencia1)

## ⏰ La regla de la hora

> **El equipo Uniandes solo revisa las versiones de las páginas guardadas antes de las 11:59 p. m., hora Colombia (GMT-5), del día de entrega.**

Cada página de la wiki guarda un historial con el autor y la hora exacta de cada cambio (enlace **History** de la página, o pasando el puntero sobre la fecha de la última edición).

- Suban las evidencias a medida que ocurren, no el domingo en la noche.
- Un cambio guardado después de la hora límite no cuenta para esa entrega.
- Antes de la hora límite, abran la wiki en una ventana de incógnito y verifiquen que las imágenes y los enlaces cargan.

## Flujo de una evidencia

```mermaid
flowchart LR
    A["Ocurre la actividad<br/>(reunión, tablero, diseño)"] --> B["Tomar captura o<br/>exportar archivo"]
    B --> C["Guardar en<br/>evidencias/iteración/carpeta"]
    C --> D["Enlazar en la página<br/>de la wiki"]
    D --> E["Commit y push<br/>antes de las 11:59 p. m."]
    E --> F["Verificar en incógnito<br/>y en History"]
```

## Qué evidencia va en cada caso

| Qué se evidencia | Evidencia mínima | Página | Carpeta |
|---|---|---|---|
| Reunión semanal | Acta en la wiki **y** captura de la reunión donde se vean los asistentes. Opcional: enlace a la grabación | Acta de la semana | `semana-N` |
| Tablero | Captura del tablero con las columnas y las issues asignadas | [Repositorio](Inception-Repositorio) | `tablero` |
| Milestones y etiquetas | Captura de la lista de milestones con sus fechas | [Repositorio](Inception-Repositorio) | `tablero` |
| Diseño UX/UI | Enlace público al prototipo navegable y capturas de las pantallas | [Prototipo UX/UI](Inception-Prototipo-UX-UI) | `diseno` |
| Retrospectiva | Resultado de la dinámica y captura del tablero de la retro, si usaron uno | [Retrospectiva](Inception-Retrospectiva) | `retrospectiva` |
| Comentarios Uniandes | Cada comentario recibido, la acción tomada y el enlace al cambio | [Comentarios Uniandes](Inception-Comentarios-Uniandes) | — |

**En cada sprint de desarrollo** se suman estos entregables:

| Entregable | Dónde va | Evidencia en la wiki |
|---|---|---|
| APK listo para instalar | *Release* del repositorio (`sprint-N`) con el APK adjunto. **No se sube a la wiki** | Enlace al release en la página del sprint |
| Código y README | Rama `main` del repositorio | Enlace en la página del sprint |
| Diseño arquitectónico | Página `Sprint-N-Arquitectura` | Diagramas en `entregables` |
| Estrategia de pruebas | Página `Sprint-N-Estrategia-de-pruebas` | — |
| Artefactos de prueba | Página `Sprint-N-Artefactos-de-prueba`: inventario, enlaces a los scripts de Espresso y a las issues de defectos, análisis de desempeño y revisión de accesibilidad según el sprint | Reportes y capturas en `entregables` |

## Estructura de carpetas

Las imágenes y los PDF se guardan en el repositorio de la wiki, dentro de `evidencias`, separados por iteración. Las páginas de la wiki (archivos `.md`) quedan en la raíz.

```
evidencias/
├── inception/
│   ├── semana-1/        reunión de la semana 1
│   ├── semana-2/        reunión de la semana 2
│   ├── tablero/         tablero, milestones y etiquetas
│   ├── diseno/          capturas del prototipo y mapa de navegación
│   └── retrospectiva/
├── sprint-1/
│   ├── semana-3/
│   ├── semana-4/
│   ├── tablero/
│   ├── entregables/     diagramas de arquitectura, reportes de pruebas, capturas de la app
│   └── retrospectiva/
├── sprint-2/            semana-5, semana-6, tablero, entregables, retrospectiva
└── sprint-3/            semana-7, semana-8, tablero, entregables, retrospectiva
```

## Cómo nombrar archivos y páginas

**Archivos de evidencia:** `AAAA-MM-DD_tipo_descripcion.extension`

- Todo en minúsculas, sin espacios, sin tildes ni ñ. Las palabras se separan con guiones.
- Tipos: `reunion`, `acta`, `tablero`, `milestones`, `diseno`, `retro`, `pruebas`, `app`.
- Ejemplos:
  - `evidencias/inception/semana-1/2026-10-12_reunion_asistentes.png`
  - `evidencias/inception/tablero/2026-10-14_tablero_columnas.png`
  - `evidencias/inception/diseno/2026-10-15_diseno_hu01-catalogo.png`
- Recorten las capturas a lo importante y mantengan cada imagen por debajo de 2 MB.

**Páginas nuevas de la wiki:** `Iteración-Tema`, sin tildes en el nombre del archivo (el texto de la página sí lleva tildes).

| Página | Nombre |
|---|---|
| Diseño arquitectónico del Sprint 1 | `Sprint-1-Arquitectura` |
| Estrategia de pruebas del Sprint 1 | `Sprint-1-Estrategia-de-pruebas` |
| Artefactos de prueba del Sprint 1 | `Sprint-1-Artefactos-de-prueba` |
| Acta de la semana 3 | `Sprint-1-Acta-semana-3` |
| Retrospectiva del Sprint 2 | `Sprint-2-Retrospectiva` |
| Comentarios del Sprint 3 | `Sprint-3-Comentarios-Uniandes` |

Cada página nueva se enlaza desde la página de su iteración y desde la barra lateral (`_Sidebar`).

## Cómo subir las evidencias

La wiki es un repositorio git aparte del código (`https://github.com/sdserranoa/MISW4203-TSDC-Vinilos.wiki.git`). Cada página es un archivo Markdown y cada cambio es un commit con su autor y su hora.

### Opción 1 (recomendada): con git

La primera vez, clone la wiki y configure su identidad. El correo debe ser uno de los de su cuenta de GitHub; también sirve el correo privado que GitHub muestra en *Settings > Emails* (`ID+usuario@users.noreply.github.com`). Así el cambio queda con su perfil.

```bash
git clone https://github.com/sdserranoa/MISW4203-TSDC-Vinilos.wiki.git
cd MISW4203-TSDC-Vinilos.wiki
git config user.name "Su nombre"
git config user.email "su-correo-de-github"
```

Cada vez que suba evidencias:

```bash
git pull                                   # traer los cambios de los demás
# 1. copiar la imagen en su carpeta, por ejemplo evidencias/inception/semana-1/
# 2. editar la página (por ejemplo Inception-Acta-semana-1.md) para enlazarla
git add .
git commit -m "Inception: acta y evidencias de la reunión de la semana 1"
git push
```

### Opción 2: desde el navegador

1. Abra la página en la wiki y pulse **Edit**. La edición queda a nombre de su cuenta.
2. Para una imagen: abra cualquier issue del repositorio, arrastre la imagen al cuadro de comentario **sin publicarlo** y copie el texto `![...](https://github.com/user-attachments/...)` que GitHub genera.
3. Pegue ese texto en la página, escriba en **Edit message** qué cambió y guarde.

Esta opción es rápida, pero la imagen no queda en la carpeta `evidencias`. Úsela solo cuando no pueda usar git.

## Cómo insertar la evidencia en una página

**Imagen** guardada en `evidencias`:

```markdown
![Asistentes a la reunión del 12 de octubre](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/inception/semana-1/2026-10-12_reunion_asistentes.png)
```

**PDF** (por ejemplo, un acta firmada):

```markdown
[Acta firmada (PDF)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/inception/semana-1/2026-10-12_acta_firmada.pdf)
```

**Video o grabación:** no suban videos a la wiki. Súbanlos a YouTube (como *no listado*) o a Google Drive / OneDrive con permiso *cualquier persona con el enlace puede ver*, y prueben el enlace en una ventana de incógnito.

```markdown
[Grabación de la reunión](https://...)
```

## Plantilla de acta

<details>
<summary><b>Ver plantilla para copiar</b></summary>

```markdown
[Inicio](Home) › [Inception](Inception) › [Reuniones](Inception-Reuniones) › **Acta semana N**

---

## Datos de la reunión

| Dato | Valor |
|---|---|
| Fecha | AAAA-MM-DD |
| Hora | 8:00 p. m. – 00:00 (GMT-5) |
| Medio | Google Meet / Microsoft Teams |
| Redacta | Nombre |

## Asistencia

| Integrante | Asistió |
|---|:-:|
| David Felipe Silva Chacón | Sí / No |
| Andrés Esteban Romero Romero | Sí / No |
| Oliver Farid Rodriguez Morales | Sí / No |
| Santiago De Jesus Serrano Ayarza | Sí / No |

## Agenda

1. ...

## Desarrollo y decisiones

- ...

## Compromisos

| Compromiso | Responsable | Fecha límite | Issue |
|---|---|---|---|
| ... | ... | AAAA-MM-DD | #00 |

## Seguimiento de la semana

| Reunión | Fecha | Notas |
|---|---|---|
| *Daily* del jueves, 8:00 p. m. | | |
| Validación de entregables del sábado, 8:00 p. m. | | |

## Evidencias

![Asistentes a la reunión](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/...)
```

</details>

## Antes de cada entrega

- [ ] Las actas de las dos semanas de la iteración están completas y tienen captura de asistentes.
- [ ] La página de la iteración enlaza todas sus subpáginas.
- [ ] El tablero y los milestones reflejan el estado real y hay una captura actualizada.
- [ ] Los enlaces externos (prototipo, grabaciones) abren en una ventana de incógnito.
- [ ] Las imágenes cargan en la wiki publicada.
- [ ] Todo está guardado antes de las 11:59 p. m. (GMT-5); revisen la hora en **History**.

> **Privacidad:** La wiki es pública. No incluyan en las capturas teléfonos, direcciones ni otros datos privados.

---

| Anterior | Volver a | Siguiente |
|:---|:---:|---:|
| [Equipo y contrato](Equipo-y-contrato) | [Inicio](Home) | [Inception](Inception) |

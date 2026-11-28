[Inicio](Home) › [Sprint 3](Sprint-3) › **Revisión de accesibilidad**

---

# Revisión y Corrección de Accesibilidad · Sprint 3

**Iteración:** Sprint 3 (Semanas 7 y 8) · **Estándar Evaluado:** WCAG 2.1 (Nivel AA)  
**Herramientas de Auditoría:** Google Accessibility Scanner (Prueba de Accesibilidad v14.x) · Android Studio Lint (Android SDK) · Robolectric & Compose Test Rule Suite  
**Dispositivos de Evaluación Física:** Xiaomi POCO X6 Pro (Android 16 / HyperOS 2.0, resolución 1220×2712, 440 dpi) para HU02, HU04, HU06 y HU07 · Samsung Galaxy S24 FE (Android 17, 1080×2340) con Accessibility Scanner 2.5.1 para HU01, HU03, HU05 y HU08  
**Fecha de Ejecución:** Noviembre de 2026 sobre la rama `develop` / `feature/accesibilidad`

---

## 1. Resumen Ejecutivo

En el marco del Sprint 3, cuyo foco es la **accesibilidad, usabilidad y consolidación del producto**, se llevó a cabo una auditoría integral tanto **estática** (reglas de Android Lint) como **dinámica** (escaneo visual y semántico en pantalla con la herramienta oficial de Google) sobre los flujos de *Vinilos*.

### Métricas Globales de la Auditoría
- **Pantallas auditadas:** 8, una por historia de usuario: Detalle de Artista, Detalle de Álbum, Detalle de Coleccionista y Creación de Álbum (sección 3.1 a 3.4), y Catálogo de álbumes, Listado de artistas, Listado de coleccionistas y Agregar canción (sección 3.5).
- **Incidencias de código reportadas:** 7 defectos reales (contrastes bajo norma, duplicidad de etiquetas y controles sin descripción).
- **Tasa de resolución:** **100% de los defectos corregidos** en Jetpack Compose.
- **Falsos positivos justificados:** 8 advertencias: 6 del motor de OCR del escáner sobre carátulas de vinilo comerciales, 1 de contraste en un elemento decorativo y 1 de contraste en un botón deshabilitado (justificados bajo WCAG 2.1).
- **Pruebas de no regresión:** **982 pruebas unitarias y de interfaz** ejecutadas exitosamente (`BUILD SUCCESSFUL`).
- **Análisis estático final:** **0 errores de accesibilidad** en `lintDebug`.

---

## 2. Método de Evaluación y Protocolo de Prueba

La evaluación se estructuró en tres niveles complementarios:

1. **Auditoría Dinámica con Google Accessibility Scanner:**
   - La aplicación fue desplegada en el dispositivo físico mediante `adb install -r app-debug.apk` con túnel `adb reverse tcp:3000 tcp:3000` apuntando a la base de datos PostgreSQL real (`BackVynils` en Docker).
   - Se activó el servicio de accesibilidad del auditor para inspeccionar en caliente:
     - Relaciones de contraste de color de texto contra su fondo (umbral mínimo: $\ge 4.5:1$ para texto regular, $\ge 3.0:1$ para texto grande).
     - Tamaño de áreas táctiles interactivas (mínimo $48\times 48\text{ dp}$).
     - Etiquetas descriptivas únicas (`contentDescription`) y anuncios comprensibles en TalkBack.
2. **Auditoría Estática con Android Lint:**
   - Inspección automatizada mediante `./gradlew :app:lintDebug`, filtrando las categorías `Accessibility`, `Correctness` e `Internationalization`.
3. **Verificación de No Regresión:**
   - Ejecución de la suite completa de pruebas en JVM con Robolectric (`./gradlew testDebugUnitTest`) para asegurar que la reestructuración de nodos semánticos no afectara la interacción funcional de la UI.

---

## 3. Detalle de Hallazgos y Correcciones por Pantalla

### 3.1. HU04 · Detalle de Artista (`ArtistDetailScreen`)

| Captura 18:36:18 · Duplicidad Botón Favoritos | Captura 18:36:38 · Contraste Género Musical |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_36_18.png" width="220" alt="Detalle Artista Favoritos"><br><sub>[📄 Reporte 18:36:18 (.txt)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_36_18.txt)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_36_38.png" width="220" alt="Detalle Artista Género"><br><sub>[📄 Reporte 18:36:38 (.txt)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_36_38.txt)</sub> |

#### Hallazgos:
1. **Contraste insuficiente en texto de género:** El escáner detectó un contraste de **2.68:1** entre el color `#8A5A00` (`AmberLight`) y el fondo oscuro `#121212` / `#222222`, incumpliendo el mínimo de 4.5:1 exigido por WCAG AA.
2. **Duplicidad en botón de acción:** El botón interactivo de favoritos en la `TopAppBar` y el botón principal del encabezado compartían la misma etiqueta hablada: *"Agregar a favoritos"*.

#### Solución Aplicada:
- Se actualizó el color del texto del género al token accesible `Amber` (`#F5A524`), elevando la relación de contraste a **8.39:1**.
- Se diferenciaron los recursos semánticos en `strings.xml`: la barra superior ahora usa `artist_save_favorite` (*"Guardar en favoritos"*) y `artist_remove_favorite` (*"Quitar de favoritos"*), distinguiéndola de la acción principal del perfil.

```kotlin
// Archivo: ArtistDetailScreen.kt
// Corrección de contraste en tarjetas de álbumes asociados:
Text(
    text = album.genre,
    style = MaterialTheme.typography.labelSmall,
    color = Amber, // Ratio 8.39:1 (Supera el mínimo requerido de 4.5:1 WCAG AA)
    maxLines = 1
)
```

---

### 3.2. HU02 · Detalle de Álbum (`AlbumDetailScreen`)

| Captura 18:34:15 · Lista de Canciones |
| :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_34_15.png" width="240" alt="Detalle Álbum Pistas"><br><sub>[📄 Reporte 18:34:15 (.txt)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_34_15.txt)</sub> |

#### Hallazgo:
- **Nodos desconectados y repetitivos en la lista de pistas:** Cada fila renderizaba el número de pista (ej. `"1"`), el título y el intérprete (ej. `"Rubén Blades..."`) como nodos de texto independientes. TalkBack anunciaba números sueltos y repetía el nombre del artista en múltiples focos sin contexto.

#### Solución Aplicada:
- Se implementó `.semantics(mergeDescendants = true) {}` en el contenedor `Row` de `TrackListItem`.
- **Efecto:** Compose unifica todos los hijos en una sola locución estructurada (*"1, Plástico, Rubén Blades Bellido de Luna, 5:30"*), eliminando las advertencias de duplicidad.

```kotlin
// Archivo: AlbumDetailScreen.kt
@Composable
fun TrackListItem(trackNumber: Int, track: Track, performerName: String, modifier: Modifier = Modifier) {
    Row(
        modifier = modifier
            .fillMaxWidth()
            .semantics(mergeDescendants = true) {} // Fusión accesible de la pista completa
            .padding(vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) { ... }
}
```

---

### 3.3. HU06 · Detalle de Coleccionista (`CollectorDetailScreen`)

| Captura 18:37:50 · Métricas del Coleccionista | Captura 18:38:14 · Contenido de Pestañas |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_37_50.png" width="220" alt="Coleccionista Métricas"><br><sub>[📄 Reporte 18:37:50 (.txt)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_37_50.txt)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_38_14.png" width="220" alt="Coleccionista Pestañas"><br><sub>[📄 Reporte 18:38:14 (.txt)](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_38_14.txt)</sub> |

#### Hallazgos:
1. **Colisión semántica con la barra inferior:** La etiqueta suelta *"Álbumes"* en las métricas colisionaba con el botón navegable *"Álbumes"* de la barra de navegación inferior.
2. **Valores numéricos no descriptivos:** El número `"1"` se anunciaba como un elemento huérfano idéntico en múltiples contadores.

#### Solución Aplicada:
- Se aplicó `.semantics(mergeDescendants = true) {}` sobre el composable `CollectorStat`.
- **Efecto:** La métrica se lee en un solo bloque cohesivo (*"1 Álbumes"*), evitando colisiones léxicas con la barra de navegación.

```kotlin
// Archivo: CollectorDetailScreen.kt
@Composable
private fun CollectorStat(value: Int, label: String, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.semantics(mergeDescendants = true) {}, // Unificación de métrica
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(text = value.toString(), ...)
        Text(text = label, ...)
    }
}
```

---

### 3.4. HU07 · Creación de Álbum (`AlbumCreateScreen`)

| Captura 18:56:38 · Superior | Captura 18:57:05 · Media | Captura 18:57:23 · Inferior |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_56_38.png" width="200" alt="Formulario 1"><br><sub>[📄 Reporte 18:56:38](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_56_38.txt)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_57_05.png" width="200" alt="Formulario 2"><br><sub>[📄 Reporte 18:57:05](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_57_05.txt)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_2026-11-19-18_57_23.png" width="200" alt="Formulario 3"><br><sub>[📄 Reporte 18:57:23](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_2026-11-19-18_57_23.txt)</sub> |

#### Hallazgos:
1. **Contraste insuficiente en textos secundarios (1.63:1 a 1.72:1):** Los placeholders (`"Ej: A Night at the Opera"`, `"https://.."`), contadores de caracteres (`"0/50"`), notas de formato de fecha y subtítulos utilizaban `MaterialTheme.colorScheme.outline` (`#3D3D3D`) sobre fondos oscuros (`#181818` / `#121212`).
2. **Ruido auditivo por asteriscos obligatorios:** El texto `" *"` de campo obligatorio generaba lecturas redundantes en lectores de pantalla.
3. **Control no etiquetado:** El botón de cerrar (`ic_close`) del banner de éxito carecía de `contentDescription`.

#### Solución Aplicada:
- Se sustituyó `outline` por `onSurfaceVariant`, logrando un contraste superior a **6.7:1** (cumpliendo holgadamente el criterio de 4.5:1).
- Se aplicó `Modifier.clearAndSetSemantics {}` exclusivamente al nodo del asterisco `" *"`, manteniendo el texto del campo navegable y accesible.
- Se agregó `contentDescription = stringResource(R.string.album_create_cancel_button)` y color accesible `onSurfaceVariant` al botón de cerrar.

```kotlin
// Archivo: AlbumCreateScreen.kt
// 1. Contraste de texto en placeholders y notas:
Text(
    text = stringResource(R.string.album_create_name_placeholder),
    style = MaterialTheme.typography.bodyLarge,
    color = MaterialTheme.colorScheme.onSurfaceVariant, // Contraste > 6.7:1
)

// 2. Limpieza de asterisco obligatorio:
Text(
    text = " *",
    style = MaterialTheme.typography.labelMedium,
    color = MaterialTheme.colorScheme.primary,
    modifier = Modifier.clearAndSetSemantics {}, // Evita lectura innecesaria en TalkBack
)
```

---

### 3.5. HU01, HU03, HU05 y HU08 · Catálogo, listados y Agregar canción

Escaneo con Accessibility Scanner 2.5.1 (opción *Snapshot*) en el **Samsung Galaxy S24 FE (Android 17)**, el 28 de noviembre de 2026, sobre `develop` con las correcciones del sprint y la API BackVynils real.

| Historia · Pantalla | Resultado del Scanner | Interpretación |
| :--- | :---: | :--- |
| **HU01** · Catálogo de álbumes (`AlbumListScreen`) | 4 sugerencias | Todas son «Unexposed Text» del OCR sobre las carátulas de *Buscando América* y *Poeta del pueblo*: el mismo falso positivo de la sección 4 |
| **HU03** · Listado de artistas (`ArtistListScreen`) | **Sin sugerencias** | — |
| **HU05** · Listado de coleccionistas (`CollectorListScreen`) | **Sin sugerencias** | — |
| **HU08** · Agregar canción (`AddTrackScreen`), formulario vacío | 1 sugerencia | «Text contrast» en «+ Asociar Canción», que está deshabilitado hasta completar el formulario (sección 4) |
| **HU08** · Agregar canción, formulario completo | **Sin sugerencias** | Con el botón habilitado no hay hallazgos de contraste |

| HU01 · Resultado | HU03 · Pantalla escaneada | HU05 · Pantalla escaneada | HU08 · Formulario vacío | HU08 · Formulario completo |
| :---: | :---: | :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu01-resultado.png" width="160" alt="Resultado del Scanner en el catálogo"><br><sub>[📄 Reporte](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu01-reporte.txt) · [Lista](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu01-lista.png)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu03-pantalla.png" width="160" alt="Listado de artistas escaneado"><br><sub>[📄 Reporte](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu03-reporte.txt) · [Resultado](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu03-resultado.png)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu05-pantalla.png" width="160" alt="Listado de coleccionistas escaneado"><br><sub>[📄 Reporte](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu05-reporte.txt) · [Resultado](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu05-resultado.png)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08-resultado.png" width="160" alt="Resultado del Scanner en Agregar canción"><br><sub>[📄 Reporte](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08-reporte.txt) · [Lista](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08-lista.png)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08b-pantalla.png" width="160" alt="Agregar canción con el formulario completo"><br><sub>[📄 Reporte](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08b-reporte.txt) · [Resultado](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/2026-11-28_scanner-hu08b-resultado.png)</sub> |

---

## 4. Análisis y Justificación de Falsos Positivos

El escáner de accesibilidad de Google incorpora un motor de OCR automático que generó advertencias no aplicables al código:

| Captura OCR · Rubén Blades | Captura OCR · Fania All Stars |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_%5B123%2C440%5D%5B838%2C1155%5D_12884901902_2026-11-19-18_33_38.png" width="220" alt="OCR Blades"><br><sub>[📄 Reporte OCR Blades](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_%5B123%2C440%5D%5B838%2C1155%5D_12884901902_2026-11-19-18_33_38.txt)</sub> | <img src="https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/screenshot_MISW4203-TSDC-Vinilos_%5B636%2C858%5D%5B1168%2C1741%5D_12884901910_2026-11-19-18_32_51.png" width="220" alt="OCR Fania"><br><sub>[📄 Reporte OCR Fania](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/report_MISW4203-TSDC-Vinilos_%5B636%2C858%5D%5B1168%2C1741%5D_12884901910_2026-11-19-18_32_51.txt)</sub> |

1. **"Texto no expuesto" sobre carátulas de vinilos (`"D utén Blaes..."`, `"ANIA"`, `"FINIA"`, `"AMERICA"`; en el catálogo de HU01, `"AMERICA"` y `"FANIA"`):**
   - *Explicación Técnica:* El OCR intentó transcribir letras serigrafiadas en el diseño artístico de carátulas fotográficas reales.
   - *Justificación WCAG 2.1 (Criterio 1.1.1):* Todas las carátulas cuentan con su atributo `contentDescription` descriptivo (*"Carátula del álbum..."*). La norma exime expresamente de transcribir tipografías impresas que forman parte de una obra artística o comercial.
2. **"Contraste de imagen (1.24:1)" sobre mockup de vinilo:**
   - *Justificación WCAG 2.1 (Criterio 1.4.11):* El disco que asoma tras la carátula es un elemento puramente estético/decorativo, exento de requisitos de contraste.
3. **"Contraste de texto" en el botón «+ Asociar Canción» (HU08):**
   - *Explicación Técnica:* El botón se muestra atenuado mientras el nombre y la duración de la canción no son válidos, para indicar que todavía no se puede enviar.
   - *Justificación WCAG 2.1 (Criterio 1.4.3):* El texto de un componente de interfaz inactivo no tiene requisito de contraste. Con el formulario completo y el botón habilitado, el Scanner no reporta sugerencias (sección 3.5).

---

## 5. Matriz de Cumplimiento Normativo WCAG 2.1 (Nivel AA)

| Criterio WCAG | Descripción | Estado Inicial | Estado Posterior al Ajuste |
| :--- | :--- | :---: | :---: |
| **1.1.1 Contenido no textual** | Todos los controles gráficos cuentan con texto alternativo. | Incompleto (Botón cerrar sin etiqueta) | **CUMPLE (100%)** |
| **1.3.1 Información y relaciones** | La jerarquía visual se refleja en la estructura semántica. | Deficiente (Listas y contadores fragmentados) | **CUMPLE (100%)** |
| **1.4.3 Contraste mínimo** | Texto regular con relación $\ge 4.5:1$ contra su fondo. | No cumplía (Ratios 1.63:1 y 2.68:1) | **CUMPLE (100%)** |
| **2.4.6 Encabezados y etiquetas** | Etiquetas y encabezados claros y no redundantes. | Confuso (Colisiones en botones y pestañas) | **CUMPLE (100%)** |
| **4.1.2 Nombre, función, valor** | Controles interactivos con nombres accesibles únicos. | Confuso (Botón superior duplicado) | **CUMPLE (100%)** |

---

## 6. Evidencias de Verificación Automatizada

- **Pruebas Unitarias y de UI (Robolectric):**  
  `./gradlew testDebugUnitTest` $\rightarrow$ **982 tests exitosos** (0 fallas, 0 regresiones).
- **Linter de Android:**  
  `./gradlew :app:lintDebug` $\rightarrow$ **0 errores de accesibilidad**.
- **Reportes descargables y capturas:**  
  Ubicados en la carpeta de evidencias de la wiki: [`evidencias/sprint-3/entregables/accesibilidad/`](https://raw.githubusercontent.com/wiki/sdserranoa/MISW4203-TSDC-Vinilos/evidencias/sprint-3/entregables/accesibilidad/).

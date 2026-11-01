# Diseño arquitectónico de la solución - Sprint 1

## Resumen
Aplicación Android nativa (Kotlin + Jetpack Compose) que consume la API REST del
catálogo musical BackVynils. La app permite:

1. **HU01 – Catálogo de álbumes**: listar álbumes obtenidos de `GET /albums`
   (respuesta sin paginación en el backend; la paginación se hace en el cliente con
   `PAGE_SIZE = 10`).
2. **HU02 – Detalle de álbum**: consultar un álbum por `GET /albums/{id}` y
   presentar pistas, intérpretes y comentarios/reseñas con sus pestañas.

La arquitectura sigue el patrón **MVVM** (Model-View-ViewModel) con capa
**Repository** y **Service Adapter** (Retrofit + OkHttp) sobre el modelo de red.

## Diagramas

### Diagrama de Componentes
<img width="2070" height="632" alt="Sprint1Componentes" src="https://github.com/user-attachments/assets/d2264640-4298-44c9-be2c-6158890fc0b4" />

### Diagrama Entidad Relacion
<img width="712" height="356" alt="Sprint1EntidadRelacion" src="https://github.com/user-attachments/assets/c8e44234-42f7-4f9e-8384-c3e2d069cd76" />

### Diagrama de Clases
<img width="1092" height="766" alt="Sprint1Clases" src="https://github.com/user-attachments/assets/ffb4752c-dbf0-469f-849e-4017ef8829c1" />

### Diagrama de Paquetes
<img width="982" height="612" alt="Sprint1Paquetes" src="https://github.com/user-attachments/assets/dc577035-0379-48c0-bf35-34b7ba89a027" />

### Diagrama de Secuencia HU01
<img width="1256" height="527" alt="Sprint1SecuenciaHU1" src="https://github.com/user-attachments/assets/724d9579-e1ed-488c-bb6d-aad55eac9970" />

### Diagrama de Secuencia HU02
<img width="1133" height="485" alt="Sprint1SecuenciaHU2" src="https://github.com/user-attachments/assets/437f07a0-4e94-4a4c-a0b7-e324c876b4d5" />

## Patrones de diseño implementados

- **MVVM**: `UI ← StateFlow ← ViewModel ← Repository ← Service Adapter`.
- **Repository**: única fuente de datos para la capa de presentación
  (`AlbumRepository`).
- **Service Adapter**: abstracción de red (`VinilosApiService` sobre Retrofit/OkHttp).
- **Factory**: `AlbumListViewModel.Factory` / `AlbumDetailViewModel.Factory`.

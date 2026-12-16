# B106.1 Rebuild Pre-Beta — Registro de cambios

## Recuperación de biblioteca
- Sustituida la lectura masiva de `songs.getAll()` dentro de `loadStoredSongs()` por un cursor de IndexedDB.
- Capturados errores síncronos del cursor y rechazos asíncronos del procesamiento posterior a la lectura.
- Añadido límite visual de espera de 45 segundos y lecturas seguras de preferencias locales.
- Migración de perfiles con cursor + `Map`; escrituras de mantenimiento por lotes de 120.
- No se borra, vacía, recrea ni cambia de versión la base de datos.

## Protección de playlists
- Las snapshots nuevas guardan campos de identidad estable y archivo original.
- Las coincidencias se validan contra huella, identidad, archivo y fuente antes de aceptar el ID.
- Las playlists conservan entradas aunque se retire el audio; el estado queda como no disponible.
- Las coincidencias antiguas solo usan título + artista cuando son únicas.

## Reproductor móvil y capas
- Recuperada la jerarquía visual de la referencia móvil aprobada.
- Carátula cuadrada, visualizador separado, progreso, controles grandes, volumen, letras compactas y fila inferior de herramientas.
- Paneles móviles normalizados como hojas inferiores con cierre y scroll propio.
- Administrador central de paneles móviles para evitar solapamientos.
- Barra compacta móvil preservada sobre Inicio/Buscar/Ajustes; no se toca el Mini Reproductor flotante de PC.

## Vista completa PC
- Mantiene el diseño 50/50 de reproductor + biblioteca.
- En vista completa se dejan los accesos de vista completa y pantalla completa.
- Las reglas nuevas del reproductor móvil se limitan al contexto móvil; el reproductor normal de PC no recibe el rework visual.

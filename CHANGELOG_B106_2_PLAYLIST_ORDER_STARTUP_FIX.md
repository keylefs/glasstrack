# B106.2 — Playlist Order + Startup Performance Fix

Base: Glasstrack Pro B106.1 Pre-Beta.

## Correcciones

- Las playlists conservan cada referencia y su posición aunque se elimine el audio correspondiente de la biblioteca.
- Las filas sin audio aparecen como **No disponible** con su título, artista y carátula guardados en la referencia.
- Una fila no disponible no se puede reproducir accidentalmente; la X de esa fila permite retirarla explícitamente de la playlist.
- Vaciar los audios de un perfil ya no vacía sus playlists.
- Se eliminó la acción global que ofrecía retirar automáticamente las referencias no resueltas.
- La resolución de referencias utiliza índices Map reutilizados por operación, respetando la prioridad huella > archivo > identidad > título/artista y rechazando ambigüedades o IDs reutilizados.
- El orden reproducible sigue la playlist original, saltando temporalmente las entradas sin audio sin reordenar ni eliminar referencias.
- El render de biblioteca reemplaza búsquedas repetidas `songList.indexOf()` por un mapa de índices.
- La cola de reproducción valida pertenencia con Set y la migración deduplica mutaciones con Set, evitando búsquedas lineales repetidas.
- La biblioteca normal se representa por lotes de 120 filas, cediendo el hilo principal entre lotes para evitar tareas largas en bibliotecas grandes.
- Se actualizó «Información del reproductor» para mostrar B106.2 como versión actual y B106.1 como anterior.

## Compatibilidad y protección

- No se cambia la versión de IndexedDB ni se elimina ningún almacén.
- No se modifican canciones, perfiles, letras, traducciones, fondos ni archivos Bridge.
- El mini reproductor de PC y el diseño móvil de B106.1 permanecen intactos.
- Las referencias que ya fueron eliminadas permanentemente por una versión anterior no se pueden reconstruir automáticamente. Podrían recuperarse desde una copia de `playlistsDB` o un respaldo anterior.

## Validación

- `node --check script.js`: correcto.
- HTML: 1.325 IDs, sin duplicados.
- CSS: parseo sin errores.
- Pruebas de regresión de playlist: orden 1-2-3 conservado al borrar la pista 2 y al borrar todas las pistas; ID reutilizado y coincidencia ambigua rechazados.
- Invariantes estáticas: no queda el filtrado de referencias ni la limpieza automática de entradas no disponibles.
- Prueba real en Chrome del usuario: pendiente; los datos reales de IndexedDB del usuario no están disponibles en este entorno.

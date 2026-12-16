# B106.2 — Informe de validación

## Comprobaciones estáticas

| Prueba | Resultado |
|---|---|
| Sintaxis JavaScript (`node --check`) | Correcta |
| HTML: IDs | 1.325, sin duplicados |
| CSS (`tinycss2`) | Sin errores de parseo |
| `mutations.includes(song)` en migración | Eliminado |
| `songList.indexOf(song)` por fila en `renderPlaylist()` | Eliminado |
| Borrado de audio que filtra playlists | Eliminado |
| Vaciado de biblioteca que filtra playlists | Eliminado |
| Acción de limpieza masiva de referencias no disponibles | Eliminada |
| Render por lotes | Activo, 120 filas por frame |

## Pruebas de regresión ejecutadas

1. Playlist [1, 2, 3] con los tres audios: se resuelven las tres filas en orden.
2. Se simula eliminar el audio 2: las filas siguen siendo [1, 2, 3] y la segunda queda marcada no disponible.
3. Se simula eliminar los tres audios: permanecen tres filas no disponibles en el orden original.
4. Se reutiliza el ID 1 para una canción diferente: la referencia antigua no resuelve a la nueva canción.
5. Se crean dos canciones con el mismo título y artista sin identidad más fuerte: la referencia queda sin resolver por ambigüedad.

## Límites

No se certificó una sesión completa de Chrome con la biblioteca real del usuario. Las pruebas del navegador integrado de este entorno fueron bloqueadas por la política del entorno, por lo que el resultado de carga y rendimiento debe confirmarse en el Chrome del usuario.

Si una versión anterior ya eliminó una entrada de playlist y no hay respaldo, la referencia ya no existe para poder recuperarla. B106.2 protege las referencias que siguen guardadas y evita que futuras eliminaciones de audio las borren.

# B106.1 Rebuild — Informe de validación

Fecha: 11-12-2026  
Base: B106 Pre-Beta Smart Creator + Karaoke Debug Fix  
Estado: Pre-Beta

## Pruebas estáticas superadas

| Prueba | Resultado |
|---|---|
| JavaScript `node --check script.js` | Correcto |
| HTML IDs | 1.325 IDs, sin duplicados |
| CSS parseo recursivo con tinycss2 | Sin errores |
| IndexedDB | Sigue usando MusicPlayerDB versión 8 |
| Carga de canciones | `openCursor()` en `loadStoredSongs()` |
| Captura de errores asíncronos | El IIFE de lectura termina en `.catch(showReadError)` |
| Preservación de playlist al retirar audio | No elimina la snapshot de playlist |
| Barra compacta móvil | IDs de controles y barra existentes conservados |
| Vista PC | `btn-player-theater` y `btn-fullscreen` presentes |
| Bridge | No se modificó durante la reconstrucción |

## Pruebas aisladas de identidad de playlist

| Escenario | Resultado |
|---|---|
| ID reutilizado con identidad/huella distinta | Rechazado |
| Identidad coincidente con huella discordante | Rechazado |
| Identidad exacta con ID diferente | Aceptado |
| Playlist antigua con coincidencia única de título/artista | Aceptada |
| Coincidencia ambigua de título/artista | No disponible |

## Verificaciones de distribución

Se inspeccionó el HTML real de B106 y se limitaron las reglas nuevas de reproductor/paneles al contexto móvil. La vista completa de PC conserva su contenedor 50/50 y sus dos accesos de control. Los paneles reales identificados son `eq-panel`, `vm-panel`, `lyrics-panel` y `playback-queue-panel`.

## Prueba no completada

Se intentó abrir la aplicación real en Chromium headless desde el archivo local. El entorno devolvió `ERR_BLOCKED_BY_ADMINISTRATOR` al navegar al `file://` del proyecto. Por lo tanto, no se certificó la interacción integral, la reproducción de audio, ni la persistencia sobre la biblioteca personal del usuario. No se presenta la previsualización o el parseo estático como prueba real del Chrome del usuario.

## Protección de datos

- No se ejecuta `indexedDB.deleteDatabase()`.
- No se usa `clear()` sobre `songs`, `settings`, `streamMedia`, `charts`, `songProfiles`, `creatorProfiles` ni `creatorImages`.
- No se borra LocalStorage.
- La versión de IndexedDB se mantiene en 8.
- Si la lectura se atasca, se muestra un error recuperable; no se interpreta una lectura fallida como permiso para vaciar.

## Aceptación pendiente en el equipo del usuario

1. Abrir desde la misma ubicación/origen de B106 y comprobar que aparecen las canciones.
2. Cerrar y volver a abrir para confirmar que la biblioteca persiste.
3. Probar una canción local, controles, volumen y letras.
4. Abrir/cerrar EQ, Voz/Música, Letras y Cola de manera sucesiva.
5. Abrir la vista completa PC y salir; comprobar pantalla completa.
6. Comprobar que una entrada de playlist no se cambia por otra canción tras retirar/importar audios.

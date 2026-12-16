# Glasstrack Pro B102 — Estabilidad del desplazamiento de Modo Cine

## Cambios

- El auto-scroll ya no usa `Element.scrollIntoView()` para centrar las líneas de letras.
- El nuevo cálculo centra la línea activa modificando exclusivamente `scrollTop` del contenedor de letras más cercano (`#cinema-lyrics-body` o `.lyrics-body`).
- El contenedor raíz de Modo Cine queda limitado al viewport y no acepta desplazamiento por desbordamiento.
- El panel de letras recibe `min-height: 0`, `overflow-y: auto`, `overflow-x: hidden`, `overscroll-behavior: contain` y `overflow-anchor: none`.
- Se refuerzan los límites de PC y móvil para mantener fijos carátula, encabezado, controles y botón de cierre.
- Se actualiza Información del reproductor a B102 y se conserva B101.1 y B100 en el historial.

## Protección

No se modifican los tiempos LRC/Karaoke, las traducciones, la biblioteca, el audio, el volumen ni otros perfiles.

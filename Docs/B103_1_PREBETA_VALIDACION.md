# B103.1 — Informe de validación Pre-Beta

## Comprobaciones estáticas
- `node --check script.js`: superado.
- HTML parseado con BeautifulSoup: 1.265 IDs; sin duplicados.
- CSS parseado con tinycss2: sin errores de parseo.
- `#btn-playlists-open` está en `.library-nav` y tiene un ancla para restaurar posición de escritorio.
- Botón Enfoque no está en la fila de acciones móviles y sus reglas de presentación quedan ocultas en móvil.
- No existe `#mobile-player-collapse-handle` en el HTML.
- Cache-busting actualizado a `b1031-player-ui-debug-fix-20261206-v3`.

## Matriz de diseño (Chromium, HTML/CSS real + datos de demostración)

| Vista | Tamaño | Resultado |
|---|---:|---|
| Biblioteca móvil | 320×640 | Sin desbordamiento horizontal |
| Reproductor completo | 320×640 | X, controles, letras y herramientas dentro de pantalla |
| Biblioteca móvil | 360×740 | Sin desbordamiento horizontal |
| Reproductor completo | 360×740 | Distribución dentro de pantalla |
| Biblioteca móvil | 390×844 | Sin desbordamiento horizontal |
| Reproductor completo | 390×844 | Letras debajo del volumen; herramientas al fondo |
| Biblioteca móvil | 600×900 | Sin desbordamiento horizontal |
| Reproductor completo | 600×900 | Distribución dentro de pantalla |
| Biblioteca móvil | 900×900 táctil | Sin desbordamiento horizontal |
| Reproductor completo | 900×900 táctil | Distribución dentro de pantalla |
| Vista dividida PC | 1365×900 | Dos columnas de 657 px |
| Vista dividida PC | 1920×1080 | Dos columnas de 933 px |

## Capturas incluidas
- `Docs/Previews/B103_1_MOBILE_BIBLIOTECA.png`
- `Docs/Previews/B103_1_MOBILE_REPRODUCTOR_COMPLETO.png`
- `Docs/Previews/B103_1_PC_VISTA_DIVIDIDA.png`

Estas son capturas de previsualización visual renderizadas en Chromium con el HTML/CSS del proyecto y contenido de demostración. No incluyen una sesión real de audio ni la biblioteca personal.

## No certificado en esta sesión
No se ha certificado reproducción con la biblioteca personal, acceso real a IndexedDB/LocalStorage ni todas las interacciones del reproductor en el Chrome/Edge del usuario. Se recomienda instalación en una copia y prueba de regresión con una canción real antes de sustituir la carpeta activa.

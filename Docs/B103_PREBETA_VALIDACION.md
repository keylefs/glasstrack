# B103 Pre-Beta — Informe de validación

## Alcance
Se verificó la presentación de la biblioteca móvil, la barra compacta, el reproductor móvil expandido y la vista dividida PC. Las capturas incluidas usan contenido de demostración y no modifican la biblioteca del usuario.

## Matriz de tamaños

| Viewport | Detección | Desbordamiento horizontal | Reproductor completo |
|---|---|---|---|
| 320 × 640 | Móvil | No | Orden de capas correcto |
| 360 × 740 | Móvil | No | Orden de capas correcto |
| 390 × 844 | Móvil | No | Orden de capas correcto |
| 600 × 900 | Móvil | No | Orden de capas correcto |
| 900 × 900 (puntero táctil) | Móvil/tablet | No | Orden de capas correcto |
| 1365 × 900 | PC | No | Vista 50/50 correcta |

## Comprobaciones de móvil

- La barra compacta está encima de la barra inferior de navegación.
- La acción de pulsar la barra añade las clases de reproductor expandido al mismo `#player-card`.
- La X y el asa inferior quitan las clases de expansión; la barra compacta vuelve a estar visible.
- La carátula no se solapa con la X en 320, 360 y 390 px.
- El volumen termina antes del panel de letras.
- El panel de letras termina antes de la fila de herramientas.
- La fila de herramientas termina antes del área del asa inferior.
- El reproductor expandido tiene fondo opaco `rgb(11, 13, 20)`; no deja ver la biblioteca por debajo.

## Comprobaciones de PC

- Al cargar con 1365 px, la distribución móvil está desactivada y la vista panorámica está cerrada.
- Al pulsar el botón de vista completa, `#app-layout` divide el espacio en dos paneles de 656,5 px cada uno (diferencia de ancho: 0 px en viewport 1365 px, con márgenes y separación incluidos).
- Ocultos, Ordenar, el menú de herramientas y Nueva playlist están ocultos en esta presentación; Playlists permanece visible.
- El cierre de teatro se gestiona con el botón de cierre/Escape.

## Verificación de código y paquete

- `node --check script.js`: superado.
- HTML: no hay IDs duplicados.
- CSS: análisis sintáctico sin errores.
- Bootstrap responsive: probado independientemente; 390 px activa móvil y 1365 px vuelve a PC.
- Bloque real Mobile UI V3: expansión y plegado superados.
- Manejador real PC Theater: vista dividida activada y dimensiones verificadas.
- CRC del ZIP y manifiesto SHA-256: incluidos/verificados en la entrega final.

## Limitaciones

El entorno de construcción bloqueó la navegación de Chromium a `http://127.0.0.1` con `ERR_BLOCKED_BY_ADMINISTRATOR`. Por ese motivo se hizo la prueba visual con HTML/CSS real y bloques de interacción reales aislados, no con el ciclo completo de reproducción, importación de archivos e IndexedDB. Las pruebas con audio y biblioteca personal deben completarse en Chrome/Edge del usuario.

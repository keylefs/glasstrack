# B102.2 — Informe técnico de reparación de Minimal Focus y Cover Ambient

## Causa

Las reglas visuales originales de los dos temas colocaban `.cinema-controls` mediante `position:absolute` dentro de `.cinema-cover-col`:

- Minimal Focus: `left:50%`, `bottom:...`, `transform:translateX(-50%)`.
- Cover Ambient: `top:12px`, `left:50%`, `transform:translateX(-50%)`.

Al compartir la misma columna de la portada, la barra de reproducción se dibujaba encima de la carátula y podía tapar metadatos.

## Solución

### Escritorio

Ambos temas utilizan una columna de portada con flujo `flex` vertical. Todos los hijos visuales principales quedan en flujo relativo y sin `inset`/`transform` absolutos. La carátula, los metadatos, controles y volumen reciben órdenes independientes.

- Minimal Focus: portada → metadatos → barra de progreso/visualizador → controles → volumen (o controles arriba según preferencia).
- Cover Ambient: metadatos → controles → volumen → portada (posición superior), o portada → metadatos → progreso → controles → volumen (posición inferior).

### Móvil

La columna de portada pasa a ser una cabecera compacta, con miniatura y metadatos. Controles y volumen se sitúan como elementos fijos del dock inferior. El panel de letras ocupa la zona central y conserva el scroll interno.

### Caché

`index.html` utiliza el nuevo identificador `b1022-cinema-controls-flow-20261206` para ambos recursos. Hay que reemplazar `index.html`, `styles.css` y `script.js` como conjunto para activar el nuevo CSS.

## No modificado

- IDs y manejadores de los botones de transporte.
- Audio, volumen, tiempos LRC/Karaoke, traducciones y datos de canciones.
- Temas distintos de Minimal Focus y Cover Ambient.
- Modo Cine original y sus ajustes.

## Pruebas automatizadas

Se usó Chromium con el `#cinema-mode` extraído del HTML real y `styles.css` completo. Se comprobaron las cajas de `.cinema-cover-art`, `.cinema-track-info`, `.cinema-controls`, `.cinema-volume-row`, `.cinema-lyrics-col` y `#btn-close-cinema`.

Los diez escenarios fueron:

1. Minimal Focus en PC con controles abajo.
2. Minimal Focus en PC con controles arriba.
3. Cover Ambient en PC con controles arriba.
4. Cover Ambient en PC con controles abajo.
5. Minimal Focus en móvil de 390 px.
6. Cover Ambient en móvil de 390 px.
7. Minimal Focus en móvil estrecho de 320 px.
8. Cover Ambient en móvil estrecho de 320 px.
9. Minimal Focus con `body.mobile-layout` en ventana amplia.
10. Cover Ambient con `body.mobile-layout` en ventana amplia.

En los diez escenarios no hubo intersección de controles con la portada ni con los metadatos. Se verificó que el panel de letras puede desplazarse al final sin mover la portada, la ventana ni el botón de cierre.

# B102 — Corrección del desplazamiento de Modo Cine

## Síntoma corregido

Al avanzar entre párrafos, especialmente al llegar al último, la página podía desplazar también la carátula, los controles y el botón de cierre. En algunos temas esa composición parecía comprimirse o quedar parcialmente fuera de pantalla.

## Causa

El seguimiento automático de líneas usaba `Element.scrollIntoView({ block: 'center' })`. Esa API puede desplazar ancestros de la línea, no solamente el panel de letras.

## Solución aplicada

- El auto-scroll localiza `#cinema-lyrics-body` (o el `.lyrics-body` más cercano para otros paneles).
- Calcula la diferencia entre el centro de la línea activa y el centro visible del panel.
- Aplica el desplazamiento con `container.scrollTo()` y limita el destino entre cero y el máximo `scrollHeight - clientHeight`.
- Si el usuario está desplazando manualmente, el auto-scroll respeta la pausa de cuatro segundos existente.
- El CSS mantiene fija la escena de Modo Cine y convierte el panel de letras en el único contenedor vertical desplazable.
- En pantallas móviles se mantienen separados el encabezado/carátula, los controles y el botón de cierre.

## Cobertura

La corrección afecta el seguimiento de líneas de Modo Cine en el Modo Cine original y los ocho temas, incluido Minimal Focus y Cover Ambient. No cambia las marcas LRC/Karaoke, traducciones, audio, biblioteca ni otros perfiles.

## Pruebas automatizadas

- Cálculo de centrado de una línea dentro del panel.
- Límite del desplazamiento al llegar al final del contenido.
- Respeto del desplazamiento manual reciente.
- Sintaxis JavaScript, análisis CSS, parseo HTML e IDs únicos.

La prueba integral en el Chrome del usuario sigue siendo necesaria para confirmar el comportamiento con sus canciones y dimensiones de pantalla reales.

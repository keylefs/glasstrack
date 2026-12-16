# B102.2 — Pruebas y limitaciones

## Resultado automatizado

- 10/10 escenarios Chromium superados.
- Ninguna intersección entre `.cinema-controls` y `#cinema-cover`.
- Ninguna intersección entre `.cinema-controls` y `.cinema-track-info`.
- Controles visibles y dentro del viewport.
- Carátula dentro del viewport.
- Scroll de letras aislado: no desplaza la ventana, la carátula ni el botón X.
- JS principal validado con `node --check`.
- Servidor del puente validado con `python -m py_compile`.
- HTML sin IDs duplicados.
- CSS analizado con parser.
- ZIP probado con `unzip -t`.

## Escenarios

| Escenario | Resultado |
|---|---|
| Minimal Focus PC, controles abajo | Correcto |
| Minimal Focus PC, controles arriba | Correcto |
| Cover Ambient PC, controles arriba | Correcto |
| Cover Ambient PC, controles abajo | Correcto |
| Minimal Focus móvil 390 px | Correcto |
| Cover Ambient móvil 390 px | Correcto |
| Minimal Focus móvil 320 px | Correcto |
| Cover Ambient móvil 320 px | Correcto |
| Minimal Focus Modo Interfaz Celular | Correcto |
| Cover Ambient Modo Interfaz Celular | Correcto |

## Límite

La prueba Chromium utiliza el HTML real de Modo Cine y CSS completo, pero una pista/carátula de prueba. No constituye una prueba integral de audio real ni sustituye la verificación en el Chrome del usuario con sus canciones y preferencias locales.

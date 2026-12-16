# B102.3 — Informe de pruebas de composición

## Resultado

**10 de 10 escenarios automatizados superados.** Las pruebas utilizan el HTML real de `#cinema-mode` de la versión Complete Update 1.1.2, la hoja de estilos completa y Chromium. La carátula y las letras son elementos de prueba; no se conecta una canción ni la biblioteca personal.

## Matriz de escenarios

| Tema | Entorno | Preferencia | Resultado |
|---|---|---|---|
| Minimal Focus | PC 1365×900 | Controles abajo | Correcto |
| Minimal Focus | PC 1365×900 | Controles arriba | Correcto |
| Cover Ambient | PC 1792×856 | Controles arriba | Correcto |
| Cover Ambient | PC 1792×856 | Controles abajo | Correcto |
| Minimal Focus | Móvil 390×844 | Dock inferior | Correcto |
| Cover Ambient | Móvil 390×844 | Dock inferior | Correcto |
| Minimal Focus | Móvil 320×640 | Dock inferior | Correcto |
| Cover Ambient | Móvil 320×640 | Dock inferior | Correcto |
| Minimal Focus | Modo Interfaz Celular, ventana 1365×900 | Dock inferior | Correcto |
| Cover Ambient | Modo Interfaz Celular, ventana 1365×900 | Dock inferior | Correcto |

## Condiciones comprobadas

- No se superponen los controles con la carátula.
- No se superponen los controles con el título/artista.
- Controles y carátula permanecen dentro del viewport.
- Los controles son visibles y sus botones conservan el layout.
- Desplazar las letras hasta el final no desplaza la ventana, la carátula ni el botón de cierre.
- La preferencia de controles arriba/abajo cambia el orden en la tarjeta sin volver a posicionar controles encima del arte.

## Validaciones estáticas

- `node --check script.js`: correcto.
- `python -m py_compile Bridge/glasstrack_connect.py`: correcto.
- HTML sin IDs duplicados.
- CSS analizado sin errores de parseo.
- ZIP probado con `unzip -t`.
- Manifiesto SHA-256 regenerado y verificado.

## Limitación

El entorno no permite abrir la aplicación local desde Chrome del usuario ni usar sus archivos reales de audio, fondos y preferencias. La prueba automatizada valida la geometría real del DOM y CSS de Modo Cine, pero la prueba final de audio/reproducción debe realizarse en la instalación local. No se afirma que se haya probado la biblioteca personal.

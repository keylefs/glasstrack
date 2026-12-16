# Glasstrack Pro B102.2 — Corrección visual de Modo Cine

## Errores corregidos

- Se elimina el posicionamiento absoluto heredado de `.cinema-controls` en Minimal Focus y Cover Ambient.
- Se coloca la barra de controles en el flujo de la columna de portada, en una fila separada de la carátula y los metadatos.
- Cover Ambient respeta las opciones de controles Arriba/Abajo sin cubrir el arte.
- Minimal Focus conserva su barra inferior predeterminada y permite situarla arriba sin superposición.
- En móvil y Modo Interfaz Celular, la miniatura y la información musical quedan en una cabecera; controles y volumen permanecen en el dock inferior.
- Se corrige el orden de metadatos de Cover Ambient en móvil para que la miniatura aparezca primero y el título/artista después.
- Se renueva el identificador de caché de CSS/JS para impedir la reutilización de reglas antiguas.

## Conservación

- Se mantiene el aislamiento de desplazamiento de B102.
- No se modifica el motor de audio, sincronización LRC/Karaoke, traducciones, cola, biblioteca, IndexedDB ni Glasstrack Connect.
- No se alteran Cinematic Classic, Neon Glow, Aurora, Karaoke Stage, Glass Wave, Monochrome ni el Modo Cine original.

## Verificación

- HTML de Modo Cine real + hoja CSS completa probados en Chromium.
- Diez escenarios: Minimal Focus arriba/abajo; Cover Ambient arriba/abajo; móviles 320/390 px; PC 1365/1792 px; Modo Interfaz Celular en ventana amplia.
- Resultado: sin superposición geométrica entre controles y carátula, ni entre controles y metadatos; portada, X y scroll permanecen estables.
- Sintaxis JS/Python, estructura HTML, parseo CSS y contenido del ZIP verificados.
- Pendiente: prueba final con audio, carátulas y biblioteca reales en Chrome del usuario.

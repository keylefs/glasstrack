# Pruebas y limitaciones — Complete Update

## Comprobaciones automatizadas realizadas en el entorno de construcción

- Compilación de `script.js` con Node.js (parseo de sintaxis).
- Compilación de `Bridge/glasstrack_connect.py` con Python (parseo de sintaxis).
- Comprobación de referencias HTML nuevas y ausencia de IDs duplicados.
- Verificación de estructura de ZIP y presencia de los 3 archivos principales y Bridge/Docs.
- Prueba de protocolo real con cliente WebSocket: handshake autenticado para los roles `player` y `client`, snapshot inicial, publicación de pista/letras, broadcast al widget, confirmación `state_ack`, comando `setVolume` cliente→reproductor y respuesta `command_ack`.
- Prueba HTTP de `/api/health` y `/widget.html` (HTTP 200), `POST /api/command` (HTTP 202 con reproductor conectado) y rechazo de `/api/state` sin token (HTTP 401).
- Prueba de que el servidor liga únicamente `127.0.0.1`.
- `node --check` para el JavaScript de Glasstrack y del widget; `python -m py_compile` para el puente.
- Verificación de integridad SHA-256 y estructura del ZIP después de cada cambio.

## Pruebas manuales pendientes en tu Windows

- Abrir Glasstrack con tu biblioteca real y comprobar que el panel Connect cambia a conectado.
- Comprobar una canción con LRC, otra con TXT y otra con palabras Karaoke.
- Cambiar el volumen desde el widget y confirmar que solo cambia Glasstrack.
- Probar play/pause, anterior, siguiente y seek desde un widget externo.
- Comprobar si la versión concreta de Chrome/Windows muestra Glasstrack en el panel multimedia.
- Comprobar Nusa por separado: si detecta la sesión, muestra metadatos y puede controlar transporte.

## Limitaciones conocidas

- No se puede forzar a Nusa a utilizar las letras locales de Glasstrack ni reasignar el deslizador de volumen interno de Nusa sin una API de extensión que su documentación pública no expone.
- La carátula se omite del snapshot si su URL supera el límite de tamaño para evitar bloquear el puente.
- El puente usa un token compartido local y WebSocket sin TLS, restringido a loopback. No está diseñado para conexión LAN o internet.
- Media Session es una API de navegador. Su presencia no garantiza que cada versión de Windows/navegador publique todos los controles en el sistema.
- El navegador Chromium del entorno de construcción bloqueó la navegación a archivos locales y a `127.0.0.1` con `ERR_BLOCKED_BY_ADMINISTRATOR`; por tanto, no se pudo certificar aquí el arranque visual integral de la app ni el widget. Las pruebas HTTP/WebSocket del servicio sí pasaron. Falta la prueba de aceptación en el Chrome/Windows real del usuario.


## Verificaciones adicionales — Modo Cine 1.1.2
- Prueba aislada del renderer con canvas simulado: `circle` automático dibuja arco circular; `square` automático dibuja marco rectangular; las formas circular/cuadrada forzadas también dibujan el contorno esperado.
- Comprobada por código la normalización de forma de carátula (`circle`/`circular`/`square`) y el trazado del contorno con separación exterior.
- Comprobado que el acceso rápido del visualizador está sin marcar en HTML y que Aurora define `ringVisualizer: false` por defecto.
- Comprobada la navegación del botón de ajustes avanzados: abre `sub-cinema-settings` desde `sub-theme` antes de enfocar la tarjeta Aurora.
- Comprobado que los ocho temas tienen 15 controles comunes y al menos 5 opciones específicas (20 cada uno); Aurora tiene 27 opciones. Los 62 campos están referenciados por la lógica/estilos.
- Comprobado que los ajustes avanzados siguen almacenados por tema y que la ruta del visualizador utiliza el analizador de audio existente, sin entrada de micrófono.
- Verificado que el acceso rápido inicia apagado y que el botón de ajustes avanzados apunta al subpanel de Modo Cine y Letras.
- Estas comprobaciones son estáticas y de lógica del código. La verificación final con audio real, carátulas propias y la interfaz de Chrome/Windows sigue pendiente en el equipo del usuario.


## B102 — pruebas específicas de Modo Cine

- Auto-scroll revisado para que solo modifique el `scrollTop` del panel de letras.
- Verificación automatizada del cálculo del centro de la línea y del límite de scroll al comienzo/final del contenido.
- Revisión de selectores finales para escritorio, Modo Interfaz Celular y móvil.
- No se afirma una prueba en la biblioteca musical real del usuario: se recomienda confirmar en Chrome el avance de primera a última línea con una canción real.


## B102.2 — Reparación de Minimal Focus y Cover Ambient

Se probaron diez escenarios Chromium usando el HTML real de `#cinema-mode` y la hoja CSS completa: Minimal Focus con controles Arriba/Abajo en PC; Cover Ambient con controles Arriba/Abajo en PC; ambos temas en 390 px y 320 px; ambos temas con Modo Interfaz Celular en ventana amplia. En todos los escenarios los controles y el volumen se mantuvieron separados de la carátula y metadatos. Se verificó además que el scroll de letras no mueve la portada ni el botón X. La prueba integral con audio y biblioteca reales queda pendiente en el Chrome del usuario.

# Glasstrack Pro — COMPLETE UPDATE (base 1.0.0 · Modo Cine 1.1.2)

## Contenido

- `index.html`, `styles.css`, `script.js`: aplicación Glasstrack basada en B101.1 BOOT FIX.
- `Bridge/glasstrack_connect.py`: puente local de Windows, sin paquetes externos.
- `Bridge/START_Glasstrack_Connect.bat`: inicia el puente.
- `Bridge/widget.html`: widget local de letras y controles, compatible con navegador y OBS Browser Source.
- `Bridge/examples/client-demo.html`: ejemplo de un cliente externo.
- `Bridge/bridge_config.json`: host, puerto, endpoints y token local.
- `Docs/PROTOCOLO_API.md`: protocolo para desarrollar otros widgets/aplicaciones.
- `Docs/COMPATIBILIDAD_NUSA_WINDOWS.md`: capacidades y límites de Nusa y Windows.
- `Docs/PRUEBAS_Y_LIMITACIONES.md`: pruebas realizadas y pendientes.

## Instalación recomendada

1. Haz una copia de seguridad de la carpeta Glasstrack que funciona. No borres `img/`, `IMGi/`, ni otros recursos que ya estén en tu instalación: este ZIP, como las actualizaciones anteriores, contiene los tres archivos principales y los directorios nuevos de integración, no una copia de tus recursos personales.
2. Extrae el ZIP en una carpeta de prueba que conserve junto a ella las carpetas de recursos de tu versión actual. Sustituye `index.html`, `styles.css` y `script.js` por los incluidos aquí.
3. Abre `Bridge/START_Glasstrack_Connect.bat`. Deja abierta la consola mientras uses integraciones externas.
4. Abre `index.html` en Chrome o Edge. Entra en **Ajustes → Integraciones y conexiones**. El estado debe cambiar a **Glasstrack Connect conectado**.
5. Pulsa **Abrir widget de letras** o abre `http://127.0.0.1:47831/widget.html`.
6. Para OBS: agrega una **Fuente de navegador** y usa `http://127.0.0.1:47831/widget.html` como URL.

## Requisitos

- Windows 10/11: Python 3.10 o posterior recomendado; navegador Chromium reciente recomendado. El lanzador selecciona primero la versión más nueva instalada.
- Windows 7: el servidor puede ejecutarse con Python 3.8, la última línea compatible según la documentación de Python; Python 3.8 está fuera de soporte de seguridad desde octubre de 2024. Windows 7 no ofrece la integración SMTC de Windows 10 y Nusa exige Windows 10 1809 o posterior/Windows 11. El widget local puede funcionar si el navegador instalado admite WebSocket, pero no se garantiza Media Session/SMTC ni Nusa.
- No se instala ningún paquete Python de terceros. El servidor local y el widget funcionan sin conexión a internet una vez extraídos los archivos.
- La aplicación principal conserva las dependencias CDN que ya tenía la base B101.1 (por ejemplo, JSZip/jsmediatags); esas funciones que las utilizan pueden requerir internet si el navegador no tiene esos recursos en caché. Las letras guardadas localmente y el puente no hacen búsquedas externas.

## Seguridad y privacidad

- El servidor escucha únicamente en `127.0.0.1`, no en `0.0.0.0`; no acepta conexiones desde otros equipos de la red.
- La API exige el token incluido en `Bridge/bridge_config.json` para WebSocket y comandos REST. No compartas ese archivo ni el token públicamente.
- El puente no lee ni copia archivos de audio, no modifica IndexedDB y no escribe sobre la biblioteca. Recibe del reproductor los metadatos/letras que Glasstrack le envía en memoria.
- Los comandos de volumen cambian el volumen interno de Glasstrack mediante el deslizador principal, no el volumen maestro de Windows.

## Compatibilidad y límites conocidos

- Media Session publica metadatos, carátula, estado, posición y controles que admita el navegador. El navegador/Windows decide si muestra esos datos en el panel multimedia del sistema.
- El puente Glasstrack Connect comparte las letras que ya tienes (LRC/TXT, traducciones y tiempos de palabras) con el widget y con clientes que implementen el protocolo.
- Nusa puede detectar la sesión de reproducción de Glasstrack si la versión de Windows y el navegador la exponen como sesión multimedia del sistema. La documentación pública de Nusa menciona música y letras sincronizadas, pero no documenta una API pública para recibir letras de terceros ni para redirigir su propio deslizador de volumen al volumen de una aplicación externa. Por ello, no se afirma compatibilidad de inyección de letras ni control de volumen de Nusa.
- Para Nusa: Glasstrack puede compartir la canción mediante Media Session/SMTC; para mostrar nuestras letras exactamente, usa el widget incluido u otro cliente que implemente `Docs/PROTOCOLO_API.md`. La documentación pública revisada de Nusa no ofrece un adaptador público para recibir Lyrics Bridge ni para controlar el deslizador de volumen de Nusa desde Glasstrack.

## Detener

Cierra la consola del puente o presiona `Ctrl+C` en ella. La reproducción de Glasstrack sigue funcionando sin el puente.

## Si no conecta

- Comprueba que `START_Glasstrack_Connect.bat` siga abierto.
- Abre `http://127.0.0.1:47831/api/health`; debe responder `"ok": true`.
- Si muestra que el puerto está ocupado, cierra otra instancia del puente.
- Si aparece un aviso de firewall, permite solo el acceso local; no abras el puerto a redes públicas.
- Si el navegador rechaza WebSocket, verifica que `Bridge/bridge_config.json` y la constante de token de `script.js` pertenecen al mismo paquete. No mezcles archivos de distintas versiones.

## Complete Update 1.1 — Temas de Modo Cine

Abre **Ajustes → Tema y diseño → Modo Cine y Letras → Temas visuales de Modo Cine**. El tema original está seleccionado por defecto y no se altera. Elige uno de los ocho temas para abrir sus controles independientes. Usa **Restablecer este tema** para recuperar solamente los valores iniciales de ese tema.

### Aurora y el visualizador envolvente
Puedes activarlo desde dos lugares:

1. Acceso rápido: **Ajustes → Tema y diseño → Personalizar reproductor → Visualizador envolvente del Modo Cine · Aurora**. El interruptor está apagado por defecto. Al encenderlo, Glasstrack selecciona Aurora automáticamente; desde el mismo panel puedes cambiar la forma de la carátula (cuadrada/circular), el tipo de espectro, la intensidad y la separación.
2. Personalización avanzada: **Ajustes → Tema y diseño → Modo Cine y Letras → Temas visuales → 03 · Aurora**. Ahí están todos los controles avanzados: forma automática o forzada del visualizador, barras/onda/doble espectro, intensidad, grosor, separación, color, brillo, velocidad, segmentos y distribución de frecuencias.

El contorno `Auto` sigue la forma real de la carátula: circular para una portada redonda y rectangular con esquinas adaptadas para una portada cuadrada. La separación del espectro se mide desde el borde de la carátula, y el marco se dibuja alrededor de todo el perímetro. El visualizador usa el `AnalyserNode` existente del audio que reproduce Glasstrack. No usa el micrófono, no modifica el volumen, no crea una segunda reproducción y se detiene al cerrar Modo Cine o al ocultarse la pestaña.

El botón **Abrir ajustes avanzados de Aurora** del acceso rápido navega automáticamente al subapartado **Modo Cine y Letras**, aunque estés entrando desde **Tema y diseño**.

### Karaoke en Modo Cine
El botón **Karaoke** aparece junto a Traducción. Utiliza las marcas por palabra ya guardadas para la canción. Si no existen, la letra sigue visible normalmente y Glasstrack avisa que hace falta calibrar las palabras en Estudio de Letras.

### Selección de letras
- Arrastra con el mouse para seleccionar texto.
- Doble clic selecciona el párrafo completo.
- En pantallas táctiles se conserva la selección nativa de texto del navegador.
- `Ctrl+C` copia la selección.
- La selección no se interpreta como un salto de palabra.

Los ajustes de cada tema se guardan en una clave propia de `localStorage`, separada de IndexedDB, canciones, letras, sincronizaciones y preferencias del Modo Cine original.


## Modo Cine — Complete Cinema Themes 1.1.2

Esta actualización incorpora ocho composiciones visuales independientes además del Modo Cine original: Cinematic Classic, Neon Glow, Aurora, Minimal Focus, Karaoke Stage, Glass Wave, Monochrome y Cover Ambient. Cada tema conserva su configuración en una clave propia de `localStorage`; cambiar un tema no modifica los ajustes de los demás ni los datos musicales de IndexedDB.

Cada tema tiene 15 controles comunes y al menos 5 opciones específicas. Aurora incorpora 12 opciones adicionales para el visualizador envolvente. El espectro usa el `AnalyserNode` existente del reproductor, no solicita micrófono y está desactivado inicialmente. La forma `Auto` adapta el perímetro circular o cuadrado a la forma seleccionada para la carátula.

El botón Karaoke de Modo Cine utiliza los tiempos por palabra ya guardados; no crea ni altera marcas. La selección de texto permite arrastrar, doble clic para seleccionar una línea y copiar con `Ctrl+C`; la selección evita el salto de reproducción por clic.

El Modo Cine original sigue disponible y sus ajustes tradicionales se conservan. Ningún tema modifica Modo Vehículo, Modo Visual, la biblioteca, las canciones, traducciones, tiempos LRC o datos de Karaoke.


### Corrección 1.1.2 — Aurora
- Normalizada la equivalencia entre `circle` y `circular`; el visualizador automático ahora sigue correctamente la portada circular.
- El marco cuadrado se dibuja fuera de la carátula con separación real y adapta las esquinas al redondeo de la portada.
- Añadido acceso rápido desde **Tema y diseño → Personalizar reproductor**; el interruptor permanece apagado por defecto y selecciona Aurora al activarse.
- El botón de ajustes avanzados navega al subpanel correcto de **Modo Cine y Letras** antes de enfocar Aurora.


## B102 — Estabilidad de Modo Cine

B102 aisló el desplazamiento automático de letras dentro del panel de lectura. La carátula, controles, información y botón de cierre deben conservar su posición. Consulte `Docs/B102_MODO_CINE_SCROLL_FIX.md` para el registro histórico.


## B102.3 — Reorganización real de Minimal Focus y Cover Ambient

B102.3 reemplaza el ajuste visual anterior de B102.2, que no resolvió la superposición reportada. En **Minimal Focus**, carátula, información, controles y volumen quedan en filas separadas en PC; en móvil, la miniatura/metadatos permanecen en cabecera y los controles/volumen en dock inferior. En **Cover Ambient**, los controles tienen una fila independiente arriba o abajo de la portada según la preferencia. Se conservan los otros seis temas y el Modo Cine original.

La zona de letras mantiene su desplazamiento propio. El cambio de versión de caché es `b1023-cinema-layout-repair-20261206`. Para instalar, cierra Glasstrack, respalda la carpeta y reemplaza juntos `index.html`, `styles.css` y `script.js`. Conserva Bridge, Docs, recursos visuales, canciones e IndexedDB/LocalStorage; no borres los datos del navegador. Consulta `README_B102_3_ES.md` y `Docs/PRUEBAS_B102_3.md`.

La verificación automatizada con Chromium cubrió diez escenarios de distribución y scroll. No sustituye una prueba de reproducción real en el Chrome del equipo.

## B106.1 Rebuild — Tanda 3: Mobile Full Player Redesign (12 de diciembre de 2026)

La Tanda 3 rediseña únicamente el reproductor completo expandido en la interfaz celular. La fila principal centra Anterior, Reproducir/Pausar y Siguiente; la fila secundaria conserva Aleatorio, Repetir, A-B, Favorito y Velocidad. Se reutilizan los controles originales y sus listeners.

El visualizador de la expansión móvil usa barras horizontales simétricas y el `AnalyserNode` ya existente; en PC conserva su dibujo anterior. El fondo ambiental toma la carátula actual, la difumina y rota lentamente mientras la carátula principal permanece nítida. Un muestreo de la portada determina un acento visual y el contraste del botón principal; si el navegador impide leer la imagen, se utiliza el color principal ya configurado. La animación respeta `prefers-reduced-motion`.

La biblioteca, capas y barra compacta de Tanda 2.1, el reproductor normal de PC, la vista completa/teatro de PC, el Mini Reproductor flotante, el motor de audio y los datos personales se mantienen fuera del alcance. No se añaden operaciones de borrado ni migraciones de IndexedDB/LocalStorage.

**Validación:** sintaxis JS, parseo CSS, IDs HTML, dibujo aislado del visualizador, contraste con portadas sintéticas y geometría de un DOM móvil reducido (360×640, 390×844 y 430×932) superaron sus comprobaciones. El arranque integral fue bloqueado por el entorno de pruebas; la reproducción real y la biblioteca personal deben verificarse en el Chrome/Edge habitual. Consulta `Docs/B106_1_TANDA_3_VALIDACION.md`.

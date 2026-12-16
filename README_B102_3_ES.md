# Glasstrack Pro B102.3 — Reorganización de Minimal Focus y Cover Ambient

Esta versión reemplaza el ajuste visual anterior de B102.2. Corrige la superposición de los controles sobre la carátula en **Minimal Focus** y **Cover Ambient**, tanto en PC como en pantallas móviles y en Modo Interfaz Celular.

## Qué cambia

- **Minimal Focus en PC:** carátula, información de canción, controles y volumen ocupan filas independientes. La barra de controles deja de utilizar posicionamiento absoluto sobre la portada.
- **Cover Ambient en PC:** los controles tienen una fila propia arriba o abajo de la portada, respetando la preferencia guardada. No quedan flotando encima del arte.
- **Teléfono:** carátula miniatura y metadatos permanecen en una cabecera compacta; controles y volumen se distribuyen en un dock inferior separado. La zona de letras conserva su propio desplazamiento.
- **Modo Interfaz Celular en ventana amplia:** se aplican las mismas reglas de cabecera y dock aunque la ventana del navegador no sea estrecha.
- **Desplazamiento de letras:** continúa limitado al panel de letras; no debe desplazar la carátula, el botón de cierre ni los controles.
- **Caché:** los identificadores de CSS y JavaScript cambian a `b1023-cinema-layout-repair-20261206` para impedir que Chrome reutilice las reglas visuales de la compilación anterior.
- **Alcance:** no se modifican los otros seis temas, el Modo Cine original, las letras, sus tiempos, Karaoke, la biblioteca ni los datos locales.

## Instalación segura

1. Cierra Glasstrack y haz una copia completa de tu carpeta de trabajo.
2. Extrae este ZIP en una carpeta temporal.
3. Copia desde el ZIP y reemplaza juntos `index.html`, `styles.css` y `script.js` en tu copia de Glasstrack.
4. Conserva tus carpetas de canciones, imágenes, portadas, fondos y recursos personales. Conserva también `Bridge/` y `Docs/` de Complete Update.
5. Abre nuevamente `index.html` en Chrome o Edge. El identificador nuevo de caché solicita los archivos actuales sin tener que borrar datos del navegador.

**No borres IndexedDB, LocalStorage ni la biblioteca.** Esta actualización no necesita reiniciar datos ni recalibrar letras.

## Qué comprobar en tu equipo

- Minimal Focus: la carátula ya no queda tapada por los botones; los controles aparecen debajo de la carátula y metadatos.
- Cover Ambient: los controles se muestran en su propia fila arriba o abajo de la portada según su preferencia.
- En móvil, la miniatura y el título se quedan arriba, los controles y volumen se mantienen abajo, y la X permanece visible.
- Lleva las letras hasta el último párrafo: solo debe desplazarse el panel de letras.

## Informe de verificación

Se ejecutaron comprobaciones con el HTML real de `#cinema-mode` y la hoja CSS completa en Chromium, usando arte y letras sintéticas de prueba. Se verificaron diez escenarios: Minimal Focus y Cover Ambient con controles arriba/abajo; vista de 390 px y 320 px; y Modo Interfaz Celular en ventana amplia. En los diez escenarios no hubo solapamiento de controles con carátula ni con metadatos, los controles se mantuvieron dentro del viewport y el auto-scroll no movió la ventana, la portada ni el botón X.

También se validaron la sintaxis JavaScript, el parseo CSS, los identificadores HTML duplicados y la integridad del ZIP. No se ha certificado todavía una reproducción con la biblioteca personal y los archivos multimedia reales del equipo; esa comprobación debe hacerse en tu instalación de Chrome.

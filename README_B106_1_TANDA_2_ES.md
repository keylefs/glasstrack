# Glasstrack Pro B106.1 — Tanda 2

**Mobile Library & Compact Bar Recovery**

Esta actualización continúa directamente desde **B106.1 Tanda 1.1 — PC Theater Overlay Bugfix**. Incluye la Tanda 1.1 completa y agrega únicamente las correcciones de biblioteca y barra compacta de la interfaz celular.

## Qué incluye

1. **Marco de selección:** sigue la fila activa durante el desplazamiento móvil y conserva las animaciones de entrada. En el scroll se suspende brevemente la transición del propio marco para que no se quede rezagado.
2. **Biblioteca extendida:** ocupa el espacio disponible desde la cabecera/búsqueda hasta la barra compacta y la navegación inferior en el diseño móvil estándar.
3. **Vista Grande (2 Col):** se renderizan dos canciones por fila en móvil, con tarjetas compactas y un único marco de selección.
4. **Barra compacta:** metadatos a la izquierda; anterior, reproducir/pausar y siguiente anclados a la derecha. Se mantienen los controles originales y una sola instancia de audio.
5. **Menú duplicado:** solo el botón superior izquierdo «Menú de Ajustes» queda oculto visualmente en celular; no se aplica ninguna regla de ocultación a los botones vecinos ni a la franja completa; se conservan sus reglas de visibilidad originales. El acceso inferior «Ajustes» mantiene su función.
6. **Playlists:** se conserva la resolución por identidad estable de B106.1; las pruebas de regresión rechazan IDs reutilizados y coincidencias antiguas ambiguas, sin reemplazar una canción por otra.

## Qué se mantiene intacto

- Vista completa PC y las ventanas flotantes/translúcidas de la Tanda 1.1.
- Botones Vista completa y Pantalla completa de PC.
- Reproductor normal de PC y Mini Reproductor flotante de PC.
- Motor de audio, perfiles, letras, Smart Creator, Karaoke, playlists y datos personales.
- Archivos y funciones de `Bridge/`.

Los cambios nuevos de CSS están limitados a la interfaz móvil. No se incorporan funciones de Tanda 3.

## Instalación segura

1. Cierra Glasstrack.
2. Haz una copia completa de la carpeta que estás utilizando.
3. Extrae el parche ZIP en una carpeta temporal.
4. Sustituye únicamente `index.html`, `styles.css` y `script.js` en la copia de prueba.
5. Conserva `Bridge/`, imágenes, música, fondos y demás recursos.
6. Abre Glasstrack desde la misma ubicación/origen que utilizabas antes.

**No borres IndexedDB, LocalStorage ni los datos del sitio de Chrome/Edge.** Esta actualización no necesita reiniciar la biblioteca ni recrear perfiles.

## Validación y limitaciones

La compilación de JavaScript, la unicidad de IDs HTML, el parseo CSS, la preservación de los archivos de Bridge y las pruebas unitarias de coordenadas del marco se completaron. El entorno de navegador no pudo ejecutar Chromium en esta sesión (también falló al abrir una página `data:` de prueba), así que no se certifica aquí una sesión integral interactiva con la biblioteca personal. Debe completarse una prueba de aceptación en tu Chrome/Edge.

# Glasstrack Pro B106.1 — Tanda 3

**Mobile Full Player Redesign**  
Fecha de compilación: 12 de diciembre de 2026  
Base directa: `Glasstrack_Pro_B106_1_TANDA_2_1_PRIMARY_LAYER_OVERLAP_BUGFIX_20261212.zip`.

## Objetivo

Rediseñar exclusivamente el reproductor completo cuando se expande en la interfaz celular. La Tanda 3 conserva la estabilidad de Biblioteca y de las capas corregidas en Tanda 2.1, y no cambia el diseño del reproductor normal de PC ni el Mini Reproductor flotante.

## Cambios incluidos

1. **Jerarquía del reproductor:** reorganiza los controles sin crear botones nuevos ni duplicar acciones. La fila principal centra Anterior, Reproducir/Pausar y Siguiente. La fila secundaria ordena Aleatorio, Repetir, A-B, Favorito y Velocidad.
2. **Visualizador horizontal:** sustituye el anillo radial móvil por barras horizontales simétricas, centradas en una pista horizontal. Reutiliza el mismo canvas y el `AnalyserNode` existente; respeta la preferencia de visualizador de Ajustes. En PC se conserva la representación anterior.
3. **Fondo ambiental de carátula:** el fondo ya existente basado en la carátula se muestra desenfocado, oscurecido y con giro lento de 46 segundos. La carátula principal permanece nítida, cuadrada y sin rotación.
4. **Acento y contraste adaptativos:** toma una muestra pequeña de la carátula para obtener un color acentuado; adapta el color de texto del botón principal según la luminosidad. Si la imagen no se puede leer por restricciones del navegador, usa el color principal existente como alternativa. No cambia el ajuste de color global.
5. **Pantallas de poca altura:** adapta la carátula y el visualizador para que los elementos no se invadan en ventanas móviles compactas. Mantiene separados progreso, controles, volumen y accesos inferiores.
6. **Movimiento reducido:** con `prefers-reduced-motion: reduce`, se desactiva la animación de giro del fondo.
7. **Caché:** se actualizan los identificadores de consulta de CSS y JavaScript para evitar que el navegador reutilice archivos anteriores.

## Funciones y elementos conservados

- Los mismos botones, IDs y listeners del reproductor; no se reemplaza la lógica de reproducción.
- Anterior, Reproducir/Pausar, Siguiente, Aleatorio, Repetir, A-B, Favorito, Velocidad y Volumen.
- Accesos inferiores de Ecualizador, Letras, Voz y Música y Cola de reproducción.
- Cierre del reproductor y retorno a la interfaz móvil principal.
- Biblioteca, barra compacta, Playlists, Ocultos, paneles y solución de capas de Tanda 2.1.
- Reproductor normal de PC, vista completa/teatro PC y Mini Reproductor flotante de PC.
- Canciones, playlists, carátulas, perfiles, fondos, recursos `Bridge/` y datos ya guardados.

## Protección de datos

La Tanda 3 no incorpora operaciones de escritura, migración o borrado en IndexedDB ni limpieza de LocalStorage. No cambia el motor de audio, el volumen ni las preferencias globales de color. No borres los datos del sitio ni reconstruyas la biblioteca durante la instalación.

## Instalación segura

1. Cierra Glasstrack y crea una copia de seguridad de la carpeta que utilizas.
2. Extrae `Glasstrack_Pro_B106_1_TANDA_3_PATCH_3_ARCHIVOS_20261212.zip` en una carpeta temporal.
3. Sustituye únicamente `index.html`, `styles.css` y `script.js` en una copia de prueba de la Tanda 2.1.
4. Conserva el resto de carpetas y recursos, en especial `Bridge/`, imágenes, fondos y datos locales.
5. Abre Glasstrack en el mismo origen/ruta habitual de Chrome o Edge. No borres los datos del sitio.

## Estado de validación

Se completaron `node --check`, parseo CSS, verificación de IDs HTML, una prueba Chromium reducida con los elementos reales del reproductor y el CSS de Tanda 3 en tres tamaños móviles, una prueba específica de las ramas horizontal móvil/vertical PC del visualizador y pruebas de contraste con portadas sintéticas oscuras y claras. No se pudo iniciar la aplicación completa en el navegador de pruebas por el bloqueo del entorno (`ERR_BLOCKED_BY_ADMINISTRATOR`). Por ello, no se certifica todavía el arranque integral, la reproducción de audio real, el uso de la biblioteca personal ni la persistencia real de IndexedDB. La aceptación final debe hacerse en el Chrome/Edge habitual.

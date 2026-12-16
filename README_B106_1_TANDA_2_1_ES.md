# Glasstrack Pro B106.1 — Tanda 2.1

**Mobile Primary Layer & Overlap Bug Fix**  
Fecha de compilación: 12 de diciembre de 2026  
Base directa: `Glasstrack_Pro_B106_1_TANDA_2_MOBILE_LIBRARY_COMPACTBAR_RECOVERY_20261211.zip`.

## Objetivo

Corregir los solapamientos que quedaron en la distribución móvil de la Tanda 2, sin mezclar todavía el rediseño visual de la Tanda 3.

## Cambios incluidos

1. **Biblioteca como capa principal:** en la interfaz móvil estándar, el único nodo existente de `#mobile-nowplaying-bar` se monta dentro de `#library-panel`. No se clona la barra ni se crean controles duplicados. Un marcador DOM conserva su posición original para restaurarla al salir del modo móvil estándar o entrar al diseño móvil personalizado.
2. **Barra compacta dentro del flujo:** la barra deja de flotar fija por encima de la biblioteca. Se convierte en el pie de la columna flexible de Biblioteca, debajo de la lista y encima de la navegación inferior. El área de trabajo reserva el espacio de la navegación inferior, en vez de reservar un segundo espacio para una barra que ahora está dentro de Biblioteca.
3. **Estado coordinado de paneles:** el administrador de paneles aplica el mismo estado a Ecualizador, Voz y Música, Letras y Cola de reproducción. Al abrir cualquiera de esos paneles, suspende la capa principal: barra compacta, botón Ocultos y botón Playlists. Se aplican `aria-hidden`, `inert` y reglas visuales para que no queden visibles ni reciban toques.
4. **Restauración automática:** al cerrar el panel, los tres controles de la capa principal vuelven a estar disponibles. La navegación inferior Inicio/Buscar/Ajustes no se oculta por este nuevo estado.
5. **Reproductor completo:** cuando se expande el reproductor móvil, se suspende igualmente la capa Biblioteca para evitar que sus controles se crucen con el reproductor completo.
6. **Caché del navegador:** se actualizan las versiones de consulta de `styles.css` y `script.js` en `index.html`, de modo que Chrome/Edge solicite los archivos de esta actualización.

## Elementos que se conservan

- Vista Grande de Biblioteca en dos columnas y el marco único de selección de la Tanda 2.
- Ocultación exclusiva del botón superior izquierdo de Ajustes; el acceso inferior Ajustes se conserva.
- Identidad de canciones y resolución segura de playlists de la Tanda 2.
- Reproductor completo móvil y acciones existentes de anterior, reproducir/pausar y siguiente.
- Reproductor normal de PC, vista completa/teatro PC y Mini Reproductor flotante de PC.
- Música, perfiles, carátulas, fondos, playlists, recursos `Bridge/` y datos ya guardados.

No se añaden funciones de diseño de la Tanda 3.

## Protección de datos

La Tanda 2.1 no incorpora escrituras, migraciones ni llamadas de borrado de IndexedDB/LocalStorage. No se debe borrar el almacenamiento del sitio ni recrear la biblioteca durante la instalación.

## Instalación segura

1. Cierra Glasstrack y conserva una copia de seguridad de la carpeta que utilizas.
2. Extrae `Glasstrack_Pro_B106_1_TANDA_2_1_PATCH_3_ARCHIVOS_20261212.zip` en una carpeta temporal.
3. Sustituye únicamente `index.html`, `styles.css` y `script.js` en tu copia de prueba.
4. Conserva el resto de carpetas y recursos, en especial `Bridge/`, imágenes, fondos y datos locales.
5. Abre la misma ubicación/origen habitual en Chrome o Edge. No borres los datos del sitio.

## Alcance de validación

Se completaron comprobaciones de sintaxis JavaScript, parseo CSS, IDs HTML, movimiento reversible del mismo nodo y una prueba Chromium aislada con el CSS exacto de Tanda 2.1 y la lógica exacta de colocación/estado de paneles. La prueba de navegador usa un DOM reducido: valida las capas y la geometría, pero no equivale a ejecutar toda la aplicación con la biblioteca personal, audio real y datos IndexedDB del usuario. Esa aceptación final debe hacerse en el Chrome/Edge habitual antes de comenzar Tanda 3.

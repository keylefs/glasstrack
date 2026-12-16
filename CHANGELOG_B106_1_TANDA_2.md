# Glasstrack Pro B106.1 — Tanda 2

**Mobile Library & Compact Bar Recovery**  
Fecha de compilación: 11 de diciembre de 2026  
Base directa: `B106.1 Tanda 1.1 — PC Theater Overlay Bugfix`.

## Cambios incluidos

- El marco de selección móvil se posiciona mediante las coordenadas visuales de la fila activa, por lo que sigue la canción mientras `#playlist` se desplaza dentro de `.library-content`.
- El marco se actualiza al desplazarse, al cambiar el tamaño de la ventana, al cargar una pista y al cambiar la vista de lista. Durante el desplazamiento se desactivan temporalmente las transiciones del marco para evitar el efecto de retraso; se reactivan al terminar el scroll.
- La vista móvil estándar organiza `#app-layout` y `#library-panel` como un contenedor flexible de altura disponible, con un único scroll vertical en la lista de canciones.
- «Grande (2 Col)» (`list-large`) usa Grid de dos columnas en móvil. Encabezados de artista y mensajes vacíos ocupan ambas columnas.
- La barra compacta móvil usa una cuadrícula de tres zonas: carátula, metadatos y controles anclados a la derecha. Los botones existentes mantienen sus listeners y accionan el reproductor principal.
- Solo el botón superior izquierdo `#btn-main-menu` se oculta visualmente en la interfaz móvil; no se oculta la franja completa ni se añaden reglas sobre los botones vecinos. El tab inferior «Ajustes» sigue llamando al manejador original.
- Se conserva sin cambios la resolución de canciones de playlists por identidad estable ya existente en B106.1; las pruebas de regresión confirman que no se acepta un ID reutilizado ni una coincidencia antigua ambigua.
- Las nuevas reglas se limitan a los medios móviles y no modifican la vista completa PC, el acoplamiento de ventanas de Tanda 1.1, el reproductor normal de PC ni el Mini Reproductor flotante de PC.

## Fuera de alcance

No se implementan cambios de Tanda 3: rediseño del reproductor completo móvil, reorganización de sus controles, visualizador horizontal, fondo dinámico giratorio o contraste inteligente.

## Protección de datos

No se cambia el esquema ni se borran datos de IndexedDB/LocalStorage. No se modifica el almacenamiento de canciones, perfiles, carátulas, playlists, ni la carpeta `Bridge/`.

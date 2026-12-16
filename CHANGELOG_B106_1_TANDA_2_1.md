# Glasstrack Pro B106.1 — Tanda 2.1

**Mobile Primary Layer & Overlap Bug Fix**  
Fecha: 12 de diciembre de 2026  
Base: Tanda 2 Mobile Library & Compact Bar Recovery.

## Cambios

- Se traslada el mismo nodo `#mobile-nowplaying-bar` al interior de `#library-panel` en el modo móvil estándar. Un marcador temporal conserva el punto original del DOM para devolverlo sin duplicarlo al salir del modo móvil o cambiar al diseño móvil personalizado.
- Se convierte la barra compacta en un elemento de flujo de 64 px dentro de Biblioteca, en lugar de una capa `fixed` superpuesta. La biblioteca queda con su lista desplazable y la barra como pie, mientras la navegación inferior mantiene su espacio propio.
- Se unifica la suspensión de la capa principal para `eq-panel`, `vm-panel`, `lyrics-panel` y `playback-queue-panel`.
- Al abrir una de esas herramientas o expandir el reproductor móvil, se ocultan y desactivan temporalmente la barra compacta, `#btn-open-hidden` y `#btn-playlists-open`.
- Al cerrar el panel o contraer el reproductor, se restauran los controles de Biblioteca. Inicio/Buscar/Ajustes no se eliminan ni se ocultan por el nuevo gestor.
- Se filtra el observador de clases del `body` para reaccionar únicamente a cambios de estado que afectan la capa móvil, evitando ciclos de observación por clases visuales que añade el propio gestor.
- Se corrige la especificidad de la regla de ocultación de la barra para que prevalezca sobre la regla de `display:grid` usada cuando está en Biblioteca.
- Se renuevan los identificadores de caché de `styles.css` y `script.js` en `index.html`.

## Fuera de alcance

No se rediseñan las pantallas del reproductor completo, el visualizador, fondos dinámicos, colores, controles de PC ni Mini Reproductor flotante. No se modifica la lógica de playlists ni el esquema de almacenamiento.

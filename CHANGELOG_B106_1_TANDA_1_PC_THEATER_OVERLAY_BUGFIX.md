# Glasstrack Pro B106.1 — Tanda 1 Bugfix: PC Theater Floating Tool Overlay

**Fecha:** 11 de diciembre de 2026  
**Base:** B106.1 Rebuild Pre-Beta, reconstruida desde B106 Smart Creator + Karaoke Debug Fix  
**Alcance:** corrección puntual de la Tanda 1; solo Vista completa de PC.

## Motivo del bugfix
La primera entrega de Tanda 1 reservaba una fila inferior y acoplaba las herramientas dentro del grid. El usuario aclaró que no quería reducir ni desplazar el reproductor: las herramientas deben flotar encima del área del reproductor con fondo de cristal, dejando intactas sus dimensiones.

También se reportó que los botones Vista completa y Pantalla completa se superponían sobre Letras, Calibrar Letras y Modo Estudio.

## Cambios aplicados

### Herramientas flotantes sobre el reproductor
- Se elimina el diseño de fila inferior reservada.
- Se conserva una sola instancia de cada nodo DOM: Ecualizador, Voz/Música, Letras y Cola.
- En Vista completa PC, esos nodos se trasladan temporalmente a un portal flotante que sigue las coordenadas reales de `#player-card`.
- Los paneles aparecen sobre el reproductor, con fondo semitransparente, `backdrop-filter`, borde y sombra de cristal.
- El tamaño del grid, la tarjeta del reproductor y la biblioteca no cambia al abrir o cerrar herramientas.
- Las herramientas se ordenan por secuencia de apertura. Si no caben a la vez, el portal permite desplazamiento horizontal, sin solaparlas.
- Los controles internos y botones X permanecen en los nodos originales; no se clonan ni recrean.

### Cola de reproducción
- En Vista completa PC, la Cola deja temporalmente `popover="manual"` para salir de la top layer nativa del navegador.
- Al salir de Vista completa, se restaura el atributo `popover` y su comportamiento flotante habitual.
- La posición flotante y los estilos inline se recalculan al volver al contexto normal.

### Capas de los controles globales
- Los botones `#btn-player-theater` y `#btn-fullscreen` quedan en una capa estable, visible y funcional en Vista completa PC.
- El contenedor de notificaciones deja de utilizar el `z-index` extremo que lo colocaba por encima de cualquier diálogo.
- Letras, Calibrar Letras y Modo Estudio quedan por encima de la barra global, por lo que los botones superiores no tapan sus encabezados ni campos.
- Escape cierra primero la herramienta más reciente. Cuando Calibrar Letras o Modo Estudio están abiertos, su propio diálogo conserva prioridad sobre el gestor de ventanas.

## Aislamiento y datos
- Solo se activa con `gt-pc-theater-expanded` en escritorio.
- La interfaz celular no entra en el portal ni reubica los paneles.
- El reproductor PC normal y el Mini Reproductor flotante de PC conservan su comportamiento.
- No se modifica IndexedDB, LocalStorage, perfiles, canciones, carátulas, playlists ni archivos de `Bridge/`.

## Archivos de aplicación modificados
- `index.html`
- `styles.css`
- `script.js`

## Validación y límites
- `node --check script.js`: correcto.
- HTML: 1.326 IDs únicos, sin duplicados.
- CSS: 4.543 reglas top-level analizadas por tinycss2; cero errores de parseo.
- Chromium: fixture DOM construido con el HTML real, el CSS completo y el administrador de ventanas real. El controlador de Cola se representa con la acción DOM de sus controles originales porque la carga completa de la aplicación no puede inicializar IndexedDB en el contexto `about:blank` del banco.
- Se verificó que el rectángulo del portal coincide con `#player-card`, y que las dimensiones del grid y del reproductor no cambian al abrir cuatro herramientas.
- Se comprobó la capa de botones frente a Letras/Calibrar/Estudio, la prioridad de Escape y la restauración de padres/atributo popover.
- No es una prueba integral del motor de reproducción, de toda la aplicación ni de la biblioteca personal en el Chrome del usuario. La aceptación final debe realizarse en una copia de instalación.

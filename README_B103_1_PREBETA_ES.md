# Glasstrack Pro B103.1 Pre-Beta — Player UI Debug Fix

## Objetivo

Esta entrega reorganiza la interfaz móvil y la vista completa dividida de PC sin reconstruir el motor de audio. La adaptación móvil se activa por el ancho/propiedades de la ventana; no añade un selector manual nuevo.

## Cambios de interfaz móvil

### Biblioteca
- Cabecera móvil conserva Menú, Modo Vehículo, Pantalla completa, Opciones de tres puntos y Cuenta.
- El botón del ojo/Modo Enfoque no se muestra en la biblioteca móvil ni en su cabecera; su código y ajustes internos no se eliminan.
- Acciones de biblioteca: Añadir música, Ordenar y Vista.
- Pestañas: Canciones, Me Gusta, Ocultos y Playlists en una misma fila desplazable.
- Añadir música reutiliza el selector de archivos que ya tenía Glasstrack.
- Ordenar reutiliza el menú de ordenación existente. Vista cambia el tamaño de las filas usando los tamaños existentes.
- La búsqueda aparece debajo de las acciones y pestañas.
- La lista utiliza el ancho disponible y reserva espacio inferior para el reproductor compacto y la navegación para que la última canción no quede tapada.

### Reproductor compacto
- Queda fijo sobre la navegación inferior.
- El fondo de toda la barra utiliza la carátula actual desenfocada, incluyendo título, anterior, pausa, siguiente y progreso.
- La barra compacta reutiliza los mismos controles y la misma instancia de audio del reproductor principal.
- Tocar la barra abre la vista completa; los botones internos siguen actuando de forma independiente.

### Reproductor completo móvil
- Utiliza el reproductor real; no crea una segunda instancia de audio.
- La carátula queda centrada y no ejecuta una animación de entrada al abrir.
- El fondo usa la carátula actual desenfocada y oscurecida para mantener contraste.
- Orden visual: cabecera con X, carátula, título/artista, visualizador (cuando está activado), progreso/tiempos, controles, A–B/favorito/velocidad, volumen, letras y herramientas.
- El visualizador queda encima de la barra de progreso, nunca junto a la carátula.
- Las letras aparecen debajo del volumen y se desplazan dentro de su propio panel.
- Herramientas: Ecualizador, Letras, Voz/Música y Cola.
- Los paneles móviles se presentan como hojas que suben desde abajo, con cierre propio y desplazamiento interno. Se mantiene la exclusividad para evitar paneles bloqueándose unos a otros.
- Se elimina el asa inferior y su zona invisible de minimización. La X superior cierra la vista completa sin detener la música y vuelve a la biblioteca/barra compacta.

## Vista dividida de PC
- El reproductor normal de PC mantiene su distribución.
- La vista dividida independiente conserva dos columnas iguales (50/50): reproductor a la izquierda y biblioteca a la derecha.
- La biblioteca simplificada conserva Canciones, Me Gusta y Playlists.
- Los controles del reproductor dividido son más grandes, con pausa circular y herramientas visibles.
- La biblioteca usa un fondo ambiental basado en la carátula actual, con desenfoque y capa de contraste.

## Ajustes funcionales y protección
- Se conserva el sistema de cuentas; solo se mantiene su acceso en la cabecera móvil. No se elimina código ni datos de cuentas.
- Se conserva el sistema de biblioteca, perfiles, canciones, imágenes, fondos, IndexedDB, LocalStorage, Bridge, letras y sincronizaciones.
- El código existente de balance L/R mantiene el estado compartido entre control móvil y escritorio, actualiza el StereoPanner, guarda ajustes y desactiva la automatización 8D al hacer un ajuste manual.
- La navegación entre modos no debe crear una instancia de audio duplicada.
- La vista normal de PC no recibe las reglas de la vista dividida.

## Instalación segura

1. Cierra Glasstrack.
2. Haz una copia completa de la carpeta actual.
3. Extrae este ZIP en una carpeta temporal.
4. Reemplaza juntos `index.html`, `styles.css` y `script.js` en una copia de la instalación.
5. Conserva `Bridge`, carpetas de imágenes/fondos, música y demás recursos existentes. El Bridge incluido en el ZIP se conserva como estaba en B103.
6. Abre Glasstrack en Chrome/Edge.
7. No borres IndexedDB, LocalStorage ni los perfiles.

El HTML actualiza el identificador de caché a `b1031-player-ui-debug-fix-20261206-v3` para que el navegador solicite los estilos y scripts nuevos.

## Validación y límites

- `node --check script.js`: correcto.
- HTML: 1.265 IDs; sin duplicados.
- CSS: analizado con tinycss2; sin errores de parseo.
- Previsualizaciones renderizadas en Chromium usando el HTML/CSS real y contenido de demostración.
- Medidas móviles probadas: 320×640, 360×740, 390×844, 600×900 y 900×900 con contexto táctil.
- Vista dividida probada en 1365×900 y 1920×1080; columnas iguales y sin desbordamiento horizontal.
- Las capturas son maquetas de validación visual con canciones/carátulas de demostración. No certifican la reproducción de la biblioteca personal, la persistencia real ni el comportamiento de los dispositivos del usuario.

Consulta `Docs/B103_1_PLAYER_UI_DEBUG_FIX.md`, `Docs/B103_1_PREBETA_VALIDACION.md` y `Docs/B103_1_PREBETA_TEST_MATRIX.json` para el detalle de pruebas.

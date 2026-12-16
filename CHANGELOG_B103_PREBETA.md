# Glasstrack Pro B103 Pre-Beta — Registro de cambios

## Reproductor móvil automático
- Detección automática por tamaño disponible/tipo de puntero; no añade un modo manual nuevo.
- Biblioteca móvil expandida para ocupar el espacio disponible.
- Acciones rápidas en la cabecera: añadir música, enfoque y modos de vista.
- Barra inferior compacta con carátula, metadatos, anterior, reproducir/pausar, siguiente y progreso.
- Al tocar la barra se expande el reproductor ya existente a una vista completa móvil.
- Letras visibles debajo del control de volumen.
- Accesos de Ecualizador, Letras, Voz/Música y Cola en una fila independiente; los paneles se presentan desde abajo.
- Asa inferior y botón X para plegar sin detener la reproducción.
- Fondo opaco del reproductor expandido para evitar que la biblioteca se transparente debajo.
- Reglas de CSS heredadas que fijaban letras y herramientas en el mismo borde inferior fueron anuladas; el orden se verifica como volumen → letras → herramientas → asa.

## Vista completa PC
- Botón dedicado para abrir/cerrar la vista panorámica.
- Distribución 50/50 para reproductor y biblioteca.
- Fondo ambiental derivado de la carátula activa.
- Cabecera de biblioteca reducida a Canciones, Me Gusta y Playlists; se ocultan Ocultos, Ordenar y herramientas de tres puntos.
- Salida mediante botón de cierre o Escape.
- La distribución PC normal permanece intacta cuando la vista panorámica está cerrada.

## Protección de comportamiento
- Se utiliza el mismo `#player-card` y el mismo motor de audio; no se clona el reproductor.
- No se modifica la biblioteca, los perfiles, las letras, la cola, IndexedDB ni los datos locales.
- Los controles móviles reenvían acciones a los controles originales.

## Versionado
- Caché CSS/JS: `b103-prebeta-mobile-full-player-split-pc-20261206-v4`.
- Información del reproductor: B103 Pre-Beta.

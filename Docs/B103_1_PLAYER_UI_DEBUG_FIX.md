# B103.1 — Especificación implementada

## A. Biblioteca móvil

La cabecera conserva los accesos principales. El ojo/Modo Enfoque no se muestra en la interfaz móvil, pero el sistema original no se elimina. La fila rápida contiene Añadir música, Ordenar y Vista. La fila de pestañas contiene Canciones, Me Gusta, Ocultos y Playlists. El botón Playlists se coloca dentro de la barra de pestañas en móvil y vuelve a su posición de escritorio cuando la vista cambia a PC.

El panel de biblioteca usa el ancho disponible. La barra compacta y la navegación inferior reservan espacio vertical, de modo que la lista de canciones pueda desplazarse hasta el final sin quedar tapada.

## B. Barra compacta móvil

La carátula actual se comparte como variable CSS para el fondo completo de la barra. Una capa desenfocada y otra de contraste cubren thumbnail/título/controles/progreso. Los botones anteriores, reproducir/pausa y siguiente conservan los listeners existentes.

## C. Reproductor móvil expandido

El reproductor real se expande a toda la ventana. La biblioteca y la barra global quedan ocultas mientras está abierto; la carátula permanece fija y centrada. El fondo se obtiene de la portada y se difumina. El visualizador usa un contenedor propio anterior al progreso; solo reserva el espacio cuando el visualizador está activo. Las letras ocupan el área restante debajo del volumen y se desplazan dentro de ese panel. La fila inferior contiene EQ, Letras, Voz/Música y Cola.

Se elimina la zona inferior invisible de minimización. La X superior cierra la vista completa y conserva el estado de reproducción.

## D. Paneles de herramientas

EQ, Letras, Voz/Música y Cola comparten comportamiento de panel inferior en móvil: uno abierto a la vez, desplazamiento interno, encabezado y cierre propios. PC conserva los paneles en su comportamiento de escritorio y evita que el contenido de letras pierda su scroll.

## E. Vista dividida PC

Solo se modifican los estilos cuando `gt-pc-theater-expanded` está activo. Las dos columnas se igualan. El reproductor conserva portada/controles/volumen/herramientas; los controles principales y el botón de pausa aumentan de tamaño. La biblioteca simplificada queda a la derecha, con un fondo de carátula difuminada. El reproductor PC normal no cambia.

## F. Datos, audio y cuenta

El botón Cuenta se conserva en la cabecera móvil, sin eliminar la lógica de cuentas. Se reutiliza el mismo reproductor de audio. La capa de interfaz no borra almacenamiento ni datos. El balance L/R comparte los valores entre móvil y escritorio y aplica el valor al StereoPanner; la modificación manual desactiva la automatización 8D para que el control manual tenga prioridad.

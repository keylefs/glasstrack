# B106.1 — Mobile Layers Debug Fix + Library Storage Recovery

- Se delimitaron los cambios de interfaz a la experiencia móvil; el reproductor PC normal no cambia.
- Se distingue expresamente la barra compacta móvil situada sobre Inicio / Buscar / Ajustes del Mini Player flotante de PC.
- La barra compacta móvil y la navegación inferior permanecen en la biblioteca; se ocultan en reproductor expandido, paneles de herramientas y modos móviles exclusivos.
- Se oculta en móvil el botón superior de Ajustes duplicado, manteniendo el acceso inferior de Ajustes.
- El reproductor móvil usa carátula centrada sin animación, visualizador sobre el progreso, controles principales y secundarios en dos filas, botón central de 62 px, volumen y tarjeta de letras compacta.
- EQ, Voz/Música, Letras y Cola se convierten en hojas inferiores independientes con scroll interno, X propia y sin reflujo del reproductor.
- En PC dividido solo se muestran Vista completa y Pantalla completa. El reproductor PC normal y el Mini Player flotante PC quedan intactos.
- Se reabre una conexión IndexedDB cerrada y se evita crear una nueva base vacía si hay señales de una biblioteca previa en otro origen.
- El guardado de audio local verifica el Blob después de escribirlo y antes de confirmar la canción en la biblioteca.
- Los errores de lectura no vacían la lista visible.
- Las playlists ya no resuelven canciones solo por ID; las referencias ambiguas o discordantes quedan pendientes y no reproducen pistas equivocadas.
- La limpieza de referencias de playlists requiere confirmación y no elimina archivos ni letras.
- No se modifican los almacenes existentes, no se incrementa la versión IndexedDB y `Bridge/` queda intacto.

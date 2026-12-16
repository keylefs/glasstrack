# B106.2.1 — STARTUP CRASH FIX

Base: B106.2 Pre-Beta.

## Correcciones

1. Retiradas las etiquetas CDN síncronas de `jsmediatags` y `JSZip` del `<head>`.
2. Añadido cargador asíncrono de dependencias opcionales con promesa compartida, timeout de 12 segundos y mensajes de error controlados.
3. JSZip ahora se solicita al crear/importar/exportar archivos ZIP/JAR o paquetes LRC.
4. jsmediatags ahora se solicita al importar audio o abrir el editor de metadatos.
5. Añadido diagnóstico de arranque en `window.__GLASSTRACK_BOOT_STATUS__`.
6. Añadido manejo de errores y rechazos no controlados durante el arranque.
7. La carga inicial de biblioteca ahora captura errores inesperados y muestra aviso sin borrar datos.

## Sin cambios

- No se hizo optimización general ni minificación.
- No se cambiaron estilos ni diseño de reproductor.
- No se modificó el esquema de IndexedDB.
- No se modificaron las playlists de B106.2.
- No se alteraron canciones, letras, perfiles ni fondos.
- Bridge permanece idéntico a B106.2.

## Limitaciones

No se certificó la ejecución en el Chrome real del usuario. La comprobación disponible es estática y unitaria del cargador; el test real debe realizarse en el mismo origen que contiene su biblioteca.

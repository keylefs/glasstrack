# Glasstrack Pro B106.2.1 Pre-Beta

## STARTUP CRASH FIX

Esta revisión parte directamente de B106.2. El alcance es deliberadamente limitado al bloqueo de arranque detectado y no incluye una optimización general ni rediseños visuales.

### Causa abordada

B106.2 cargaba `jsmediatags` y `JSZip` mediante etiquetas `<script>` externas síncronas en el `<head>`. Cuando el CDN tardaba, no respondía o no había conexión, el navegador detenía el análisis del HTML antes de llegar al `script.js` local. Esto podía dejar la página mostrando la carga y sin que aparecieran los mensajes de inicio de Glasstrack en la consola.

### Cambio aplicado

- Se retiraron las dos etiquetas externas síncronas del `<head>`.
- `JSZip` se carga de forma asíncrona cuando se importa o exporta un ZIP/JAR o se exportan letras en ZIP.
- `jsmediatags` se carga de forma asíncrona al importar audio o abrir el editor de metadatos.
- Cada dependencia comparte una única promesa de carga para evitar descargas duplicadas.
- Las cargas opcionales tienen un tiempo límite y muestran un error localizado si el CDN no responde; no bloquean el arranque de la aplicación.
- Se añadió `window.__GLASSTRACK_BOOT_STATUS__` para consultar las fases de inicio, almacenamiento y biblioteca.
- Se añade captura de errores no controlados durante el arranque y manejo explícito de fallos de lectura inicial de biblioteca.

### Qué no se cambió

- No se hizo minificación ni optimización general de HTML/CSS/JavaScript.
- No se rediseñaron componentes ni se cambiaron las funciones de Karaoke o Smart Creator.
- No se cambió la versión ni el esquema de IndexedDB.
- No se borran ni migran destructivamente canciones, playlists, letras, perfiles, fondos ni configuraciones.
- No se alteró `Bridge/`.

### Prueba recomendada

1. Conserva B106.2 como respaldo.
2. Extrae B106.2.1 en una carpeta nueva de prueba.
3. Ábrela desde el mismo origen/ubicación de la biblioteca habitual.
4. Comprueba que aparezca la interfaz y que la biblioteca termine de cargar.
5. Abre la consola y ejecuta `window.__GLASSTRACK_BOOT_STATUS__`.
6. Importa un archivo de audio para probar la carga diferida de etiquetas.
7. Exporta una copia ZIP de prueba para comprobar la carga diferida de JSZip.

No borres IndexedDB ni LocalStorage.

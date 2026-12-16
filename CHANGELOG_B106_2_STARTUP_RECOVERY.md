# B106.2 — Startup Recovery Patch

## Problema atendido
La carga inicial podía quedar bloqueada esperando scripts externos de terceros antes de que el navegador terminara de procesar el documento. Si el CDN tardaba o no respondía, el inicio de Glasstrack podía quedarse mostrando la carga y Chrome podía terminar marcando la pestaña como no responde.

## Cambios
- `jsmediatags` y `JSZip` ahora se descargan con `defer`: ya no bloquean el análisis inicial del HTML.
- La hoja remota de Google Fonts se carga de forma no bloqueante; el CSS local conserva sus fuentes alternativas mientras tanto.
- Se actualizaron los identificadores de caché de CSS y JS para evitar reutilizar los recursos antiguos del parche B106.2.
- No se modificó el código de IndexedDB, los almacenes, las canciones, las letras, las playlists ni el sistema de cuentas.
- Se conserva `Bridge/` y la estructura original del paquete.

## Verificación realizada
- `node --check script.js`: sintaxis JavaScript correcta.
- Inspección del HTML: etiquetas externas de dependencias marcadas `defer`; recursos de estilos remotos no bloqueantes.
- Integridad del ZIP y estructura de los tres archivos principales comprobadas.

## Nota de compatibilidad
Las funciones que necesitan JSZip o jsmediatags los utilizan después de que el navegador haya terminado de procesar los scripts diferidos. Si una CDN externa no está disponible, el reproductor puede iniciar y las funciones dependientes mostrarán su propio aviso cuando se utilicen.

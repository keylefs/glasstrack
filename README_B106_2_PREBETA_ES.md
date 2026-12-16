# Glasstrack Pro B106.2 Pre-Beta

**Playlist Order + Startup Performance Fix**

Esta versión parte de B106.1 y corrige el orden y la persistencia de las playlists, además de reducir trabajo innecesario al iniciar y representar bibliotecas grandes.

## Cambio principal: playlists persistentes

Una playlist es una lista guardada de referencias. Borrar el audio de la biblioteca no borra la fila de la playlist. Por ejemplo, si una lista contiene 1, 2 y 3 y se elimina el audio 2, seguirá mostrando 1, 2 y 3 en ese mismo orden; la segunda fila indicará **No disponible**. Si se eliminan los tres audios, seguirán apareciendo las tres referencias. No se reproducirá una canción distinta por coincidencia de ID.

La X de cada fila permite quitar expresamente esa referencia de la playlist. Ya no existe la acción de retirar en bloque las referencias no resueltas.

## Rendimiento

- Resolución de canciones con índices Map reutilizados.
- Validación de la cola con Set.
- Deduplicación de migraciones con Set.
- Índice de posiciones de canciones en memoria para renderizado.
- Render de la biblioteca por lotes de 120 filas para ceder el hilo principal.

## Protección

No cambia la versión ni la estructura de IndexedDB. No borra canciones, letras, traducciones, perfiles, fondos o Bridge. Mantén la misma carpeta y el mismo origen de Glasstrack. No borres los datos del navegador.

## Limitación de recuperación

Si una versión anterior ya eliminó una referencia de playlist y no existe en un respaldo, esta versión no puede adivinar esa entrada faltante. El parche impide nuevas pérdidas de referencias al borrar audio.

## Instalación de prueba

1. Cierra Glasstrack.
2. Conserva una copia completa de B106.1.
3. Extrae B106.2 en una carpeta nueva o aplica los tres archivos principales sobre una copia de trabajo.
4. Conserva `Bridge/` y los mismos archivos auxiliares.
5. Abre Glasstrack desde el mismo origen que usabas anteriormente.
6. Prueba primero una playlist con tres canciones y elimina solo una de la biblioteca. Deben seguir apareciendo las tres filas, en el mismo orden.

No limpies IndexedDB ni LocalStorage.

## Validación disponible

Las comprobaciones de sintaxis, estructura y regresión aislada están documentadas en `Docs/B106_2_VALIDACION.md`. La prueba con el perfil real de Chrome sigue pendiente.

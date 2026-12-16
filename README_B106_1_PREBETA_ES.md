# Glasstrack Pro B106.1 Pre-Beta

**Mobile Layers Debug Fix + Library Storage Recovery**  
Base directa: B106 Pre-Beta.

## Resumen

B106.1 corrige la distribución móvil, aísla las capas de las ventanas y protege la biblioteca ante fallos de IndexedDB. El rediseño de capas se limita a la interfaz celular. En PC solo cambia la visibilidad de los botones de la Vista completa dividida; el reproductor normal y el Mini Player flotante de PC permanecen sin cambios.

## Archivos y documentación

- `index.html`, `styles.css`, `script.js`: aplicación.
- `Bridge/`: se conserva idéntico a B106.
- `Docs/B106_1_VALIDACION.md`: informe de validación.
- `Docs/B106_1_TEST_MATRIX.json`: matriz de 29 casos.
- `Docs/B106_1_FUNCTIONAL_TESTS.json`: pruebas de almacenamiento y playlists.
- `Docs/B106_1_STATIC_QA.json`: comprobaciones de sintaxis/DOM/CSS.
- `Docs/Previews/`: capturas de las vistas móviles y PC.

## Alcance móvil

- La barra compacta móvil `Reproduciendo ahora`, colocada encima de Inicio / Buscar / Ajustes, permanece en la biblioteca.
- Esa barra no es el Mini Player flotante de PC.
- La barra compacta y las pestañas inferiores se ocultan al abrir el reproductor expandido, EQ, Voz/Música, Letras, Cola, Vehículo, Visual, Cine, Ambiente, Concluidor o pantalla completa.
- El botón superior de Ajustes se oculta en móvil porque Ajustes ya está en la navegación inferior.
- Carátula centrada y quieta; visualizador sobre progreso; controles en dos filas; botón circular de 62 px; volumen y letras en una tarjeta compacta.
- EQ, Voz/Música, Letras y Cola aparecen en paneles inferiores independientes con cierre y scroll propios, sin desplazar al reproductor.

## Alcance PC

- En Vista completa dividida quedan visibles solo Vista completa y Pantalla completa.
- El reproductor PC normal conserva su distribución.
- El Mini Player flotante de PC no recibe cambios de diseño o comportamiento.

## Biblioteca y playlists

- Se intenta reconectar la misma `MusicPlayerDB` si una conexión se cerró.
- El guardado local se confirma después de verificar que el Blob puede leerse desde IndexedDB.
- Ante una lectura fallida no se vacía la lista visible.
- Si hay evidencia de una biblioteca anterior pero no se encuentra la DB en el origen actual, se evita crear una base vacía y se informa al usuario.
- Las playlists ya no consideran el ID autoincremental como identidad musical. Referencias dudosas quedan pendientes y no reproducen otra canción.

## Instalación segura

1. Cierra Glasstrack.
2. Copia toda la carpeta B106 como respaldo.
3. Extrae el ZIP sobre la carpeta existente, en la misma ubicación/origen que usabas antes. No abras una copia desde otra ruta si tu instalación usa `file://`.
4. Conserva Bridge y todos tus recursos, canciones, fondos y carátulas.
5. No limpies IndexedDB ni LocalStorage.
6. Verifica primero la biblioteca antes de probar los modos móviles.

## Límite importante

B106.1 protege datos existentes y evita presentar una base nueva vacía cuando detecta señales de una biblioteca previa. No puede reconstruir un archivo de audio que ya no exista en IndexedDB o que esté guardado bajo otro origen del navegador. Las pruebas realizadas no accedieron a la biblioteca real del usuario.

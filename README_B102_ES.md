# Glasstrack Pro B102 — Instalación

## Contenido

El ZIP conserva los módulos y documentos de Complete Update 1.1.2 y actualiza los tres archivos principales: `index.html`, `styles.css` y `script.js`.

## Instalación recomendada

1. Cierra Glasstrack.
2. Haz una copia completa de la carpeta actual, incluyendo imágenes y recursos.
3. Extrae el ZIP B102 en una copia de la instalación anterior y reemplaza los tres archivos principales. Conserva `Bridge/`, `Docs/`, las carpetas de recursos y los datos locales.
4. Abre `index.html` en Chrome o Edge. El identificador de caché cambió a B102 para que se vuelvan a cargar CSS y JavaScript.
5. Abre Modo Cine y prueba varias líneas hasta llegar al último párrafo.

## Qué debe ocurrir

- Solo se desplaza el panel de letras.
- La carátula, la información de canción, los controles y la X no cambian de posición.
- Minimal Focus y Cover Ambient conservan sus diseños propios sin empujar la escena.
- En Modo Interfaz Celular, el desplazamiento sigue contenido dentro de la zona de letras.

No borres IndexedDB, LocalStorage ni la biblioteca. Esta actualización no necesita reiniciar los datos.

## Nota de verificación

Se validan sintaxis y estructura en el paquete. La confirmación final de reproducción y desplazamiento debe hacerse en el Chrome del equipo con una canción y letras reales, porque la altura del viewport y la configuración de interfaz móvil dependen del dispositivo.

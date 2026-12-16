# Glasstrack Pro B106.1 — Tanda 1 Bugfix: ventanas flotantes PC

Esta entrega corrige la primera versión de Tanda 1. Las herramientas dejan de ocupar una fila inferior y pasan a mostrarse como ventanas de cristal superpuestas sobre el área del reproductor en Vista completa de PC.

## Cómo queda

- El reproductor y la biblioteca conservan sus dos columnas 50/50.
- Abrir Ecualizador, Voz/Música, Letras o Cola no cambia la altura ni el tamaño del reproductor.
- Cada herramienta aparece encima del área del reproductor con fondo semitransparente y desenfoque, de modo que se reconoce el contenido de fondo.
- Si abres varias herramientas, se ordenan según la secuencia de apertura. Si no caben, puedes recorrer la capa horizontalmente; no se superponen entre sí.
- Cada ventana conserva su propia X y los controles existentes.
- La Cola deja temporalmente la Popover API mientras está en Vista completa y recupera el popover flotante normal al salir.
- Los botones Vista completa y Pantalla completa siguen accesibles. Letras, Calibrar Letras y Modo Estudio quedan por encima de ellos cuando están abiertos, para que no tapen esos apartados.
- Escape cierra la herramienta más reciente. Los diálogos de calibración y Estudio mantienen su propio control de Escape.

## Qué no cambia

- Interfaz celular y barra compacta móvil.
- Reproductor normal de PC.
- Mini Reproductor flotante de PC.
- Biblioteca, playlists, perfiles y almacenamiento.
- Motor de audio, canciones y Bridge.

## Instalación segura

1. Cierra Glasstrack.
2. Haz una copia completa de la carpeta que estás utilizando.
3. Extrae el parche de tres archivos en una carpeta temporal.
4. Sustituye juntos `index.html`, `styles.css` y `script.js` en una copia de tu instalación.
5. Conserva todos los recursos personales y carpetas existentes.
6. Abre Glasstrack desde la misma ubicación habitual y prueba primero Vista completa en PC.

No borres IndexedDB, LocalStorage, perfiles ni archivos de música. Este parche no cambia el esquema de la base de datos.

## Pruebas y límites

Se comprobaron sintaxis JavaScript, identificadores HTML, parseo CSS, posición del portal, dimensiones del grid, orden de apertura, aislamiento táctil, jerarquía de capas y restauración del DOM. El banco Chromium utilizó el HTML y CSS reales, más el controlador del portal; las acciones de cierre se simularon como eventos DOM y no equivalen a ejecutar todos los handlers, el audio o la biblioteca real. La aceptación final en el Chrome/Edge del equipo sigue siendo necesaria.

Consulta `Docs/B106_1_TANDA_1_VALIDACION.md` y `Docs/B106_1_TANDA_1_TEST_MATRIX.json`.

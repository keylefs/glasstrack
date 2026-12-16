# B106.1 Tanda 2 — Informe de validación

## Comprobaciones estáticas

| Prueba | Resultado |
|---|---|
| `node --check script.js` | Correcto |
| HTML | 1.327 IDs únicos; sin duplicados |
| PostCSS | Parseo completo sin errores |
| tinycss2 | 4.544 reglas principales; sin errores de nivel superior |
| CSS de Tanda 1.1 | Prefijo completo sin cambios; Tanda 2 se añadió al final |
| `Bridge/` | Archivos idénticos al paquete Tanda 1.1 |
| Esquema de almacenamiento | Sin cambios; no se borra IndexedDB ni LocalStorage |

## Prueba unitaria del marco de selección

Se ejecutó la función real `updateLibrarySelectionFrame()` en un harness DOM controlado. Se simuló una fila activa dentro de `#playlist`, que se desplaza dentro de `.library-content`.

- Posición inicial: marco `left=10px`, `top=55px`.
- Después de desplazar la lista 47px: marco `left=10px`, `top=8px`.
- Tamaño conservado: `200px × 74px`.
- Resultado: el marco sigue el rectángulo visual de la fila activa y no suma dos veces `scrollTop`.
- Se comprueba que el evento `scroll` de `#playlist` programa una nueva medición. Mientras dura el scroll, la transición del marco se suspende temporalmente y se reactiva al terminar.

## Revisión de la Vista Grande móvil

- La clase persistida `list-large` se conserva.
- En el media query móvil, `#playlist.list-large` pasa a `display:grid` con dos columnas `minmax(0, 1fr)`.
- Las tarjetas usan `width:auto`, `min-width:0` y contenido truncado para evitar desbordamiento.
- Los encabezados de artista y mensajes vacíos ocupan ambas columnas.
- La fila activa no dibuja un segundo borde mientras está activo el marco flotante.

## Regresión de identidades de playlists

La función existente `findSongInLibrary()` se mantuvo sin modificaciones y se ejecutó en pruebas unitarias de regresión:

- Rechaza un ID autoincremental reutilizado si huella/identidad difieren.
- Acepta coincidencia exacta por huella/identidad estable.
- Resuelve playlists antiguas sin identidad fuerte solo si título+artista producen una coincidencia única.
- Rechaza coincidencias antiguas ambiguas.

No se reescriben ni eliminan entradas de playlists en esta tanda.

## Barra compacta móvil

- La estructura HTML y los IDs originales se conservan.
- La carátula y metadatos ocupan las columnas izquierda/central.
- Anterior, reproducir/pausar y siguiente ocupan la columna derecha.
- La barra de progreso sigue posicionada de forma absoluta y no desplaza el contenido.
- Los listeners existentes siguen reenviando acciones a los controles del reproductor principal.

## Aislamiento y regresión

- `#btn-main-menu` se oculta visualmente solo cuando existe la clase de interfaz móvil.
- El tab inferior Ajustes sigue presente y conserva su llamada al manejador original.
- El CSS nuevo está dentro del media query móvil y no añade reglas a PC normal ni PC Theater.
- Se conserva el código de Tanda 1.1 de ventanas flotantes, Cola Popover, botones Vista completa/Pantalla completa y capas.
- No se implementan funciones de Tanda 3.

## Limitación de ejecución

Chromium headless quedó bloqueado/colgado en este entorno incluso con una prueba mínima `data:`; por eso no se certifica aquí el cálculo de layout en un navegador visual completo ni la interacción real de reproducción. La prueba de aceptación final debe realizarse en el Chrome/Edge del usuario con su biblioteca personal. No se afirma que esa prueba se haya completado.

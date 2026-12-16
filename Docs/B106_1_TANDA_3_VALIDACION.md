# B106.1 Tanda 3 — Informe de validación

Fecha: 12 de diciembre de 2026. Base: paquete completo B106.1 Tanda 2.1.

## Comprobaciones estáticas

| Prueba | Resultado |
|---|---|
| `node --check script.js` | Correcto, sin errores de sintaxis |
| HTML | 1.327 IDs; sin duplicados |
| `tinycss2` | 4.548 reglas de nivel superior; cero errores de parseo |
| Cache tokens | El nuevo token de CSS/JS aparece dos veces en `index.html` |
| Bloque nuevo de contraste | No incorpora IndexedDB, `deleteDatabase`, limpieza de LocalStorage ni borrado de object stores |
| Alcance CSS | Las reglas añadidas requieren estado de reproductor móvil expandido y media query móvil |

## Visualizador

Se ejecutó la función real `drawPlayerVisualizer()` en un Chromium aislado con un canvas controlado y un analizador simulado:

| Estado | Resultado |
|---|---|
| Móvil expandido (calidad media) | 44 barras horizontales redondeadas |
| PC / estado no móvil expandido | Se conserva el dibujo anterior de 32 barras verticales |

La prueba valida la selección del algoritmo de dibujo, no una sesión de audio real.

## Distribución móvil en Chromium reducido

Se usó el HTML real de `#player-card`, las hojas CSS del proyecto y el bloque real de contraste, en un DOM controlado. Se probaron estos viewports:

| Viewport | Portada calculada | Alto de visualizador | Solapamientos detectados |
|---|---:|---:|---:|
| 360 × 640 | 128 × 128 px | 26 px | 0 |
| 390 × 844 | 228 × 228 px | 32 px | 0 |
| 430 × 932 | 242 × 242 px | 32 px | 0 |

También se comprobó que `prefers-reduced-motion: reduce` devuelve `animation-name: none` para el fondo rotatorio y que la página de prueba no generó excepciones JavaScript.

## Contraste de carátula

El bloque de contraste se ejecutó con imágenes SVG sintéticas, no con la biblioteca personal:

- Portada morada sobre fondo oscuro: acento `rgb(160 96 224)` y texto blanco.
- Portada clara amarilla: acento `rgb(255 224 128)` y texto oscuro.

La lectura de carátulas remotas que no permitan lectura de píxeles usa el color global existente como alternativa. No se cambia la preferencia global de color.

## Límites y aceptación pendiente

El navegador de pruebas bloqueó la navegación/carga integral del proyecto con `ERR_BLOCKED_BY_ADMINISTRATOR`. Por ello, el entorno no pudo ejecutar la aplicación completa con todas sus dependencias. Este informe no certifica:

- inicio integral de Glasstrack en Chrome/Edge del usuario;
- reproducción/pausa/siguiente y análisis de frecuencia con audio real;
- carga de portadas personales desde IndexedDB o persistencia tras recargar;
- funcionamiento de toda la biblioteca personal y de las capas combinadas en la instalación real.

Se recomienda probar la Tanda 3 primero en una copia de la carpeta actual, sin borrar datos del sitio, y confirmar apertura del reproductor, reproducción, visualizador activado/desactivado, acciones inferiores, cierre y retorno a Biblioteca.

## Aislamiento de PC y de la capa Biblioteca

- Se compararon estilos calculados de `#player-card` entre el CSS original de Tanda 2.1 y el CSS de Tanda 3 a 1366×768, en escritorio normal y con `gt-pc-theater-expanded`: no hubo diferencias en las propiedades verificadas (display, posición, dimensiones, grid, fondo, overflow, z-index, transformación y animación).
- El bloque JavaScript de Tanda 2.1 que administra el traslado de la barra compacta a Biblioteca se conserva byte por byte. El cambio al visualizador utiliza la rama móvil expandida; fuera de ese estado permanece la rama vertical anterior.

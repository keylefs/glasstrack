# B106.1 Tanda 2.1 — Informe de validación

## Comprobaciones estáticas

| Prueba | Resultado |
|---|---|
| `node --check script.js` | Correcto, sin errores de sintaxis |
| HTML | 1.327 IDs; sin duplicados |
| `tinycss2` | Parseo completo; sin errores CSS de nivel superior |
| HTML base | Se conserva la estructura de Tanda 2; solo cambia el identificador de caché de CSS/JS |
| Archivos añadidos a JS | No incorporan `indexedDB`, transacciones, `deleteDatabase`, `localStorage.clear()` ni `localStorage.removeItem()` |
| `Bridge/` y recursos previos | Copiados sin modificaciones desde el paquete base |

## Prueba del movimiento de la barra

Se ejecutó la función real `syncMobileNowplayingLibraryPlacement()` en un DOM controlado.

- Modo móvil estándar: el mismo nodo pasa al interior de `#library-panel`.
- Modo escritorio: vuelve exactamente al punto original del DOM.
- Cambio de móvil estándar a diseño móvil personalizado: vuelve al punto original.
- Retorno al modo móvil estándar: vuelve a Biblioteca.
- En todas las transiciones se conserva una sola instancia de la barra y sus listeners no se clonan.

Resultado: correcto.

## Prueba Chromium de la capa móvil

Se ejecutó Chromium headless con un DOM reducido, el bloque CSS exacto añadido en Tanda 2.1 y los fragmentos exactos de la función de colocación y `syncPanelState()`.

Viewport: `390 × 844`, modo táctil.

| Estado | Resultado |
|---|---|
| Biblioteca principal | La barra queda dentro de `#library-panel`, con `position: relative` y altura de 64 px |
| Separación respecto a la navegación inferior | 12 px en el harness de prueba; no hay superposición |
| Ecualizador abierto | Barra, Ocultos y Playlists ocultos e inertes |
| Voz y Música abierta | Barra, Ocultos y Playlists ocultos e inertes |
| Letras abierta | Barra, Ocultos y Playlists ocultos e inertes |
| Cola de reproducción abierta | Barra, Ocultos y Playlists ocultos e inertes |
| Navegación inferior | Permanece visible durante estos estados en la prueba reducida |
| Panel cerrado | Barra, Ocultos y Playlists se restauran |

Durante la primera prueba del selector de ocultación se observó que una regla más específica mantenía visible la barra. Se elevó la especificidad del selector y se repitió la prueba: la barra quedó oculta en los cuatro paneles.

## Límites de la prueba

La prueba Chromium cubre la capa y sus selectores en un DOM reducido; no es una sesión integral de toda la aplicación. El intento de cargar todos los 1,2 MB de CSS y el JavaScript completo en el navegador de pruebas excedió el tiempo disponible. No se certifica aquí la reproducción de audio, el arranque completo con todas las dependencias, la biblioteca personal ni la persistencia real del IndexedDB del usuario. La prueba final en el Chrome/Edge habitual sigue siendo necesaria antes de aprobar Tanda 3.

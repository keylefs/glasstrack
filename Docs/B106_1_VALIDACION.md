# B106.1 — Informe de validación

Fecha de preparación: 10-12-2026.  
Base: B106 Pre-Beta.

## Resultado general

La validación estática, las pruebas funcionales aisladas y la matriz de renderizado Chromium finalizaron sin fallos en los casos incluidos. La prueba funcional de IndexedDB utiliza una base simulada; el navegador del equipo y los datos personales del usuario no están disponibles para esta prueba.

## 1. Alcance comprobado

- Interfaz móvil separada por clases `mobile-layout` / `mobile-mode` y media queries estrechas/táctiles.
- Barra móvil `#mobile-nowplaying-bar` distinguida del disparador `#btn-mini-player` del Mini Player flotante de PC.
- En móvil normal: barra compacta y navegación inferior visibles, menú superior duplicado oculto.
- En móvil exclusivo: toolbar global, barra compacta y navegación inferior ocultas.
- En PC normal: `#btn-mini-player`, menú, cuenta, Vista completa y Pantalla completa visibles como antes.
- En PC dividido: solamente `#btn-player-theater` y `#btn-fullscreen` quedan visibles dentro de las barras globales.

## 2. Matriz Chromium

Se ejecutaron 29 casos:

- 5 anchos móviles (320, 360, 393, 600 y 900 px) por 5 estados (biblioteca, reproductor expandido, panel Voz/Música, Vehículo y Visual): 25 casos.
- 2 resoluciones PC (1365×900 y 1920×1080), cada una en reproductor normal y vista dividida: 4 casos.

Todos los casos pasaron. No se detectó desbordamiento horizontal. El botón central de reproducción mantiene 62 px en el reproductor expandido. La hoja Voz/Música se posiciona como panel fijo inferior y no desplaza el reproductor. En PC normal, el mini reproductor de PC permanece disponible; en Vista dividida se ocultan los demás botones de toolbar, dejando los dos solicitados.

Los detalles completos se encuentran en `B106_1_BROWSER_MATRIX.json`.

## 3. Pruebas funcionales de biblioteca

Se ejecutó un harness JavaScript con IndexedDB simulada:

- Bloqueo de ID reutilizado cuando título/artista no coinciden: correcto.
- Coincidencia única por título + artista cuando no hay huella contradictoria: correcta.
- Coincidencias ambiguas: rechazadas.
- Huella de audio discordante: bloquea la degradación a una coincidencia débil.
- Guardado local de Blob y lectura posterior: verificados.
- Canción local sin Blob: rechazada, sin crear registro vacío.
- Reconexión de conexión cerrada: conserva el registro.
- Historial local presente y DB ausente: no crea una nueva DB vacía y muestra advertencia.

Resultados en `B106_1_FUNCTIONAL_TESTS.json`.

## 4. Comprobaciones estáticas

- `node --check script.js`: correcto.
- HTML: 1.325 IDs, sin duplicados.
- CSS: 4.543 reglas superiores, sin errores del parser en reglas, declaraciones, grupos ni keyframes.
- Referencias DOM clave del módulo: todas presentes.
- `Bridge/`: comparación recursiva byte por byte contra B106, idéntica.
- ZIP: prueba `testzip()` y comparación del manifiesto SHA-256 al empaquetar.

Los detalles estáticos están en `B106_1_STATIC_QA.json`.

## 5. Capturas

`Previews/` incluye capturas de Chromium generadas con el HTML/CSS del proyecto y datos demostrativos: reproductor móvil, biblioteca móvil, hoja Voz/Música y vista dividida PC.

## 6. Limitaciones

- No se ejecutó sobre la instalación real ni el perfil Chrome del usuario.
- No se puede recuperar automáticamente un Blob que ya fue eliminado del almacenamiento del navegador o que pertenece a otro origen.
- Las pruebas de importación y persistencia de audio son simuladas; el usuario debe validar la importación y reproducción con archivos propios después de instalar.
- No se certifica que todas las combinaciones posibles de modos/plugins externos funcionen en todos los dispositivos. La matriz cubre los estados y tamaños enumerados.

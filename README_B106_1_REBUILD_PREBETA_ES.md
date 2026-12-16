# Glasstrack Pro B106.1 Rebuild Pre-Beta

**Mobile Interface + Library Recovery**  
**Base exacta:** Glasstrack Pro B106 Pre-Beta — Smart Creator + Karaoke Debug Fix (09-12-2026)  
**Fecha de reconstrucción:** 11-12-2026  
**Versión de IndexedDB:** se conserva la versión 8 de B106.

## Objetivo

Reconstruir el trabajo de interfaz móvil y recuperación de biblioteca desde la base B106 original, sin incorporar como base los cambios posteriores de Mobile Layers ni B106.2. La actualización mantiene el reproductor y las funciones existentes, y evita reconstruir el motor de audio o crear una segunda instancia de reproducción.

## Alcance implementado

### Biblioteca y almacenamiento

- `loadStoredSongs()` recorre la tienda `songs` mediante `openCursor()` y captura errores del procesamiento asíncrono después de la lectura.
- Se añade un límite de espera visual de 45 segundos. El aviso no vacía la biblioteca ni autoriza borrar o recrear la base de datos.
- Las lecturas de preferencias usadas durante la carga están protegidas cuando `localStorage` no está disponible.
- La lectura de `songProfiles` también usa cursor y un `Map` para evitar comparar cada registro con toda la bóveda secundaria.
- Las migraciones de identidad/perfil se escriben en lotes acotados de 120 registros por transacción.
- Se conserva `MusicPlayerDB` versión 8, los almacenes existentes y los datos de Smart Creator/Karaoke. No se añade una migración destructiva.

### Playlists

- Cada nueva referencia conserva la identidad estable, nombre original del archivo, huella disponible, título, artista y carátula.
- Una ID de IndexedDB no se considera suficiente por sí sola. Si una identidad fuerte contradice el registro actual, la entrada no se reasigna.
- Las playlists antiguas sin identidad estable pueden resolverse por título y artista solo si existe una única coincidencia.
- Al retirar un audio, las referencias de playlist se conservan como entradas no disponibles; no se borran silenciosamente.
- El conteo de playlists distingue canciones disponibles y no disponibles.

### Interfaz celular

- El reproductor completo sigue la referencia aprobada: carátula cuadrada centrada, metadatos, visualizador independiente, barra de progreso, controles principales grandes, segunda fila A–B/favorito/velocidad, volumen, letras compactas y herramientas inferiores.
- Se oculta la barra global al abrir el reproductor completo para evitar el menú duplicado y los botones flotantes.
- La barra compacta sobre Inicio/Buscar/Ajustes se conserva y sigue usando la instancia de audio principal. No es el Mini Reproductor flotante de PC.
- Ecualizador, Letras, Voz/Música y Cola usan hojas inferiores con encabezado/cierre y desplazamiento interno.
- Un administrador central hace que solo quede abierta una hoja móvil a la vez.

### Escritorio

- La vista completa mantiene dos columnas 50/50: reproductor a la izquierda y biblioteca a la derecha.
- Dentro de la vista completa quedan visibles solamente el control de vista completa y el de pantalla completa.
- Las nuevas reglas de distribución móvil no se aplican al reproductor normal de PC ni al Mini Reproductor flotante de PC.

## Archivos principales

- `index.html`
- `styles.css`
- `script.js`

Se conserva `Bridge/` y el resto de recursos existentes de B106. Las dos capturas de referencia recibidas se guardan en `Docs/References/`.

## Instalación segura

1. Cierra todas las pestañas de Glasstrack.
2. Haz una copia completa de tu carpeta actual, incluidos `img/`, `IMGi/`, fondos y recursos propios.
3. Extrae el ZIP pequeño de parche en una carpeta temporal.
4. Reemplaza juntos únicamente `index.html`, `styles.css` y `script.js` en una copia de tu instalación B106.
5. Abre el mismo `index.html` desde la misma ubicación/origen que ya utilizas.
6. No borres IndexedDB, LocalStorage, perfiles, música, carátulas ni respaldos.

El ZIP completo incluye el proyecto B106 con la documentación de esta reconstrucción. No se debe reemplazar una carpeta con recursos personales sin hacer antes una copia.

## Limitaciones de validación

Se superaron las comprobaciones estáticas y cinco pruebas aisladas de resolución de referencias de playlist. El entorno de construcción bloqueó la navegación Chromium al archivo local con `ERR_BLOCKED_BY_ADMINISTRATOR`; por ello no se certificó aquí una sesión completa con tu Chrome, tus canciones, IndexedDB personal ni el sonido real. Esta entrega continúa siendo **Pre-Beta** hasta esa prueba de aceptación.

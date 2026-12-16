# Glasstrack Pro B105 Pre-Beta — Smart Creator Knowledge & Intelligence

**Base:** B104 Pre-Beta — Smart Creator Intelligence  
**Objetivo:** ampliar los perfiles de creadores sin reconstruir el reproductor ni alterar la biblioteca existente.

## Novedades

- Búsqueda global de artistas, productores, compositores y colaboradores aunque no haya canciones locales.
- Spotify pasa a ser la primera fuente de identidad/catálogo cuando está conectado mediante OAuth PKCE.
- Confirmación manual de coincidencias de Spotify y canales de YouTube cuando existen homónimos; al conectar Spotify, se vuelven a investigar automáticamente los perfiles que aún no tienen una identidad Spotify asociada.
- Avatar y cabecera artística independientes. El avatar de Spotify tiene prioridad cuando hay una coincidencia; la cabecera usa un banner de un canal de YouTube confirmado o una imagen panorámica con licencia de Wikimedia Commons. Nunca se estira el avatar para simular una cabecera.
- Biografía y datos profesionales de Wikidata/Wikipedia, géneros y enlaces públicos disponibles.
- Catálogo Spotify paginado (hasta 30 álbumes/lanzamientos y hasta 30 canciones encontradas), con `appears_on` para apariciones y colaboraciones.
- Catálogo de álbumes de Apple Music/iTunes; descripción pública del canal, país/fecha de creación si están disponibles, videos musicales, cantidad de videos y métricas de canal de YouTube cuando hay clave de API y canal confirmado.
- Redes oficiales encontradas en metadatos públicos; cuando no hay una cuenta confirmada, se muestran enlaces de búsqueda claramente identificados como búsquedas.
- Créditos locales de artista, artista del álbum, compositor, productor y colaborador; perfiles relacionados por colaboraciones de la biblioteca.
- Historial de métricas externas separado por unidad/plataforma y estadísticas personales locales por reproductor normal, Modo Cine, Modo Visual y Karaoke.
- La sección Información del reproductor presenta B105 como versión actual, B104 como anterior y B103.1 como anterior previa.

## Configuración de fuentes

### Spotify

1. Crear/configurar una aplicación Spotify Developer y copiar su **Client ID**.
2. Registrar como Redirect URI exactamente la dirección que muestra Glasstrack.
3. Pegar el Client ID en Integraciones de Smart Creator y conectar mediante OAuth PKCE.
4. Abrir Glasstrack desde HTTPS o desde `127.0.0.1` configurado. `file://` no sirve para OAuth.

No se utiliza Client Secret en el navegador. Las aplicaciones nuevas en Development Mode tienen restricciones de cuenta, cantidad de usuarios y acceso; comprobar los requisitos actuales del panel de Spotify Developer antes de configurar la integración.

### YouTube

1. Crear una clave de YouTube Data API v3 en Google Cloud.
2. Restringir la clave a YouTube Data API y, cuando sea posible, al origen de la instalación.
3. Introducirla en la configuración de Smart Creator. Se guarda solo en `sessionStorage` durante la sesión.
4. Los canales sugeridos por coincidencia de nombre deben confirmarse antes de mostrar sus estadísticas, imágenes o videos.

### Instagram y Facebook

Glasstrack muestra enlaces públicos procedentes de Wikidata/MusicBrainz cuando existen y ofrece búsquedas cuando no hay una cuenta confirmada. Esta entrega no consulta automáticamente seguidores, biografía ni fotos de cualquier cuenta de Instagram/Facebook: para esos datos se requiere una integración Meta autorizada y cuentas compatibles. No se extraen perfiles mediante scraping.

## Límites de datos que se muestran de forma explícita

- La Web API pública de Spotify entrega el avatar y datos de catálogo disponibles, pero no expone el encabezado de Spotify for Artists, la biografía completa ni el contador de oyentes mensuales. El módulo enlaza al perfil de Spotify para consultar el dato de oyentes mensuales en Spotify.
- Spotify retiró en febrero de 2026 el endpoint `Get Artist's Top Tracks` y redujo el máximo de `limit` de `Search` a 10. Por eso B105 pagina búsquedas y rotula sus resultados como canciones encontradas en el catálogo, no como un ranking oficial de Spotify.
- El endpoint de álbumes permite un máximo de 10 resultados por petición; B105 pagina hasta 3 páginas (30 elementos) e incluye álbumes, sencillos, compilaciones y apariciones.
- En Development Mode, algunos campos de artista como `followers` y `popularity` pueden no venir en las respuestas. Se omiten si faltan; nunca se sustituyen por oyentes mensuales.
- La API de YouTube devuelve vistas sumadas del canal en todos los formatos, no solo videos musicales. `subscriberCount` puede estar redondeado y puede estar oculto. Por eso se etiqueta como estadística de canal.
- El endpoint de artistas relacionados de Spotify aparece restringido/deprecado en la documentación actual. B105 muestra colaboraciones obtenidas de créditos locales y un enlace a Spotify para explorar “Fans también escuchan”; no finge obtener una lista privada mediante un endpoint que no está disponible.
- Los resultados dependen de conexión, permisos, cuotas, disponibilidad de fuentes, CORS y coincidencia de identidad. El módulo puede tener perfiles parciales.

## Datos y compatibilidad

- El almacén `creatorProfiles` ya existente (IndexedDB versión 7) se reutiliza; no se cambia el esquema ni se borra la base de datos.
- `Bridge/` se conserva sin modificaciones.
- No se reemplazan archivos de audio, carátulas, fondos, cuentas ni perfiles de canciones.
- Los perfiles y estadísticas personales se guardan por cuenta local; las imágenes y consultas externas requieren conexión para actualizarse.

## Instalación de prueba

1. Mantener B104 como respaldo.
2. Extraer B105 en una carpeta nueva.
3. Abrir desde el mismo entorno local/servidor que utiliza Glasstrack.
4. Comprobar primero que aparecen la biblioteca, las canciones, las carátulas, las cuentas y Bridge.
5. Abrir el nombre del artista bajo la carátula o usar **Buscar creador**.
6. Configurar Spotify y YouTube de forma opcional, según las indicaciones anteriores.
7. No borrar IndexedDB ni LocalStorage.

Las capturas de `Docs/Previews/` son renderizados de muestra con datos ficticios y marca de maqueta; no son estadísticas reales ni una prueba de las cuentas del usuario.

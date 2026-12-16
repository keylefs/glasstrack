# B105 — Smart Creator Knowledge & Intelligence

- Se amplía Smart Creator con búsqueda global independiente de la biblioteca local.
- Spotify queda como fuente prioritaria para identidad, avatar y catálogo cuando el usuario conecta OAuth PKCE.
- Se añade confirmación manual de artista de Spotify para resolver homónimos; la selección se conserva en futuras investigaciones.
- Se añade selección manual de canal YouTube. Un canal sugerido por nombre no aporta avatar, banner, estadísticas ni videos hasta que se confirme.
- Se separan fotografía circular de perfil y cabecera horizontal. La imagen de perfil de Spotify tiene prioridad; Wikidata/Wikimedia solo completan el avatar si no existe una imagen Spotify. La cabecera se obtiene de un canal YouTube confirmado o de Wikimedia Commons con licencia/atribución.
- Se amplían los catálogos Spotify con paginación de búsquedas y álbumes, incluyendo `appears_on`; se amplía la discografía de Apple Music/iTunes.
- Los canales YouTube confirmados también aportan descripción pública, país/fecha de creación si están disponibles y número de videos, además de vistas y suscriptores.
- Se añaden enlaces de búsqueda para Spotify y YouTube cuando no se encontró un perfil oficial confirmado.
- Se muestran series históricas independientes por tipo de métrica y fuente; se mantiene separada la actividad local de Glasstrack.
- Se actualiza Información del reproductor: B105 actual, B104 anterior y B103.1 anterior previa.
- Se actualizan los textos de conexión y limitaciones de API para no presentar valores ausentes como datos verificados.
- La ficha genérica «Creador desconocido» agrupa canciones sin créditos sin buscar esa etiqueta como si fuera una persona.
- Se conserva IndexedDB v7 y la carpeta Bridge sin cambios.

## Límites de esta pre-beta

- Spotify: requiere Client ID y OAuth PKCE. El contador de oyentes mensuales, la biografía/Acerca de completa y la cabecera de Spotify for Artists no se obtienen de la Web API pública estándar. No se usa scraping de la web de Spotify.
- Spotify: el endpoint oficial de Top Tracks fue retirado en febrero de 2026; los resultados de búsqueda del catálogo no se muestran como ranking oficial.
- YouTube: requiere clave Data API y confirmar el canal. Vistas y suscriptores se refieren al canal, no equivalen necesariamente a reproducciones musicales.
- Instagram/Facebook: se muestran enlaces y perfiles públicos hallados en fuentes permitidas; la recuperación de estadísticas requiere una integración Meta autorizada, no incluida en esta entrega.
- Se requiere todavía una prueba en el Chrome del usuario con credenciales reales y su biblioteca. El entorno de validación de esta entrega no pudo abrir la aplicación completa en un navegador de prueba.

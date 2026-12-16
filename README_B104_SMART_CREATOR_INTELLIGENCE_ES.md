# Glasstrack Pro B104 Pre-Beta — Smart Creator Intelligence

Esta actualización parte de **B103.1 Player UI Debug Fix** y añade perfiles automáticos de creadores musicales.

## Uso
- Reproduce una canción y pulsa el nombre del artista debajo de la carátula.
- El perfil se crea a partir de los metadatos de la biblioteca. Con Internet, se investiga progresivamente en fuentes públicas.
- El escaneo de biblioteca detecta artistas, artistas del álbum, compositores, productores y colaboradores; vuelve a revisar esos campos cuando cambian los metadatos y pone sus perfiles en cola sin volver a consultar fichas recientes durante 30 días. Los créditos de otras personas abren sus fichas, mientras que los nombres de obras o sellos no se convierten en perfiles de personas.
- Las coincidencias ambiguas se muestran como candidatos, sin atribuir automáticamente biografías, fotos o estadísticas a una persona equivocada. Si una canción carece de todos los créditos, se abre una ficha genérica local «Creador desconocido»; no se envía ese texto a las fuentes de investigación. Los nombres de los créditos se pueden pulsar para abrir sus propias fichas.
- Las canciones locales se abren con el motor de reproducción existente. Para música no local se ofrece una búsqueda en YouTube.

## Información que puede aparecer
Nombre artístico; nombre real publicado cuando está documentado; biografía/trayectoria profesional; imagen y atribución; géneros; álbumes y lanzamientos; créditos; enlaces oficiales; métricas externas disponibles; y estadísticas de escucha del perfil local.

## Fuentes y conectores
- **MusicBrainz, Wikidata y Wikipedia:** investigación automática sin iniciar sesión cuando los servicios responden desde el navegador.
- **Spotify:** conector opcional con Authorization Code + PKCE. Se necesita Client ID y registrar exactamente la Redirect URI. No se coloca Client Secret en el navegador.
- **YouTube Data API:** opcional; la clave se conserva solo en la sesión del navegador. Sin clave, se ofrece búsqueda pública, pero no se inventan cifras.
- La conexión directa desde una app local puede encontrar límites de CORS, cuotas o permisos. Las imágenes y las consultas nuevas requieren Internet; los datos guardados y las estadísticas locales pueden consultarse sin conexión.

## Métricas
No se suman reproducciones, visualizaciones, seguidores y popularidad de distintas plataformas. Las vistas de un canal de YouTube no equivalen a reproducciones musicales del artista. Spotify puede no devolver popularidad o seguidores porque algunos campos de su API figuran como obsoletos.

## Privacidad y almacenamiento
- Solo se investiga trayectoria y presencia pública profesional; no se recopilan rumores ni datos privados.
- Las estadísticas personales se guardan por cuenta activa en IndexedDB. Los conteos por reproductor normal, Cine, Visual y Karaoke empiezan a acumularse desde B104; no se fabrican datos de escucha históricos.
- IndexedDB sube de versión 6 a 7 para crear `creatorProfiles`. Las stores anteriores no se eliminan ni se vacían.
- Spotify access/refresh tokens y la clave de YouTube permanecen en `sessionStorage`; el Client ID (que no es secreto) se guarda en `localStorage`.
- No borres IndexedDB ni LocalStorage al instalar.

## Instalación segura
1. Cierra todas las pestañas de Glasstrack para permitir la actualización de IndexedDB.
2. Haz una copia completa de tu carpeta B103.1.
3. Extrae B104 en una carpeta nueva de prueba.
4. Si actualizas una copia existente, reemplaza juntos `index.html`, `styles.css` y `script.js`.
5. Conserva `Bridge`, música, carátulas, fondos, perfiles y demás recursos.
6. No borres IndexedDB ni LocalStorage.
7. Abre B104 y prueba con conexión un artista conocido y otro con nombre ambiguo.

## Alcance de validación
La entrega pasó comprobaciones estáticas de sintaxis JavaScript, estructura HTML/IDs, análisis CSS, integridad del ZIP y conservación de `Bridge`. Las consultas externas, OAuth, la reproducción en tu biblioteca y las estadísticas sobre tu instalación necesitan tu prueba real en Chrome/Edge. Consulta `Docs/B104_VALIDACION.md` y `Docs/B104_TEST_MATRIX.json`.

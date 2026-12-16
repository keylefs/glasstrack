# B104 — Smart Creator Intelligence

- Nuevo módulo de perfiles musicales: el nombre del artista debajo de la carátula abre su ficha.
- Escaneo automático de artistas, artistas del álbum, compositores, productores y colaboradores declarados en los metadatos de la biblioteca activa; crea fichas locales y pone en cola la investigación disponible. Los nombres de créditos relacionados también abren sus perfiles.
- Investigación multifuente en MusicBrainz, Wikidata y Wikipedia; coincidencias exactas y control explícito de homónimos.
- Fotografía circular, fondo ambiental del creador, nombre artístico, nombre real publicado cuando la fuente lo confirma, biografía profesional, géneros, enlaces, discografía y créditos.
- Coincidencias alternativas visibles para revisión; no se adjudican automáticamente cuando la identidad es ambigua. Si una canción no contiene ningún crédito identificable, se crea una ficha local genérica «Creador desconocido», sin investigar ese texto como si fuera una persona.
- Spotify opcional mediante OAuth PKCE con Client ID propio. YouTube Data API opcional con clave de sesión. Sin credenciales, se mantienen las fuentes abiertas y un enlace de búsqueda de YouTube.
- Canciones locales reproducibles desde el perfil usando el motor actual de Glasstrack. La música no local abre una búsqueda externa de YouTube.
- Estadísticas locales por creador: reproducciones, tiempo, primera/última escucha, franja horaria y reproducciones/segundos por reproductor normal, Modo Cine, Modo Visual y Karaoke desde B104.
- Nuevo almacén IndexedDB `creatorProfiles` (versión 7), separado de canciones, perfiles de canción y preferencias.

## Límites explícitos
- Se recopila información pública y profesional; no se investigan datos privados, rumores ni información sensible.
- No se promete un perfil completo para cada nombre: la cobertura depende de fuentes disponibles, coincidencias, permisos, CORS y límites de API.
- Las imágenes externas y la investigación necesitan conexión; los textos y estadísticas ya guardados quedan disponibles localmente.
- Las métricas externas no se suman entre plataformas. Las visualizaciones de YouTube son del canal, no necesariamente reproducciones musicales.

# B104 — Smart Creator Intelligence

## Alcance funcional
- Perfil interactivo al pulsar el nombre del artista bajo la carátula.
- Escaneo automático de intérpretes, artistas del álbum, compositores, productores y colaboradores en los metadatos de la biblioteca activa; creación de fichas locales y cola serializada de investigación. Los nombres relacionados en créditos permiten abrir sus fichas; solo las relaciones con otras entidades de tipo artista se tratan como personas, no las obras ni los sellos.
- Investigación pública progresiva con MusicBrainz, Wikidata y Wikipedia; coincidencias exactas antes de asociar identidad.
- Si hay homónimos o resultados poco concluyentes, se muestran candidatos y enlaces de comprobación sin fusionar datos. Si una canción no contiene nombres de créditos identificables, se ofrece una ficha local genérica «Creador desconocido», sin atribuciones externas.
- Ficha: avatar circular, fondo relacionado, nombre artístico, nombre real publicado (solo cuando está documentado), estado/confianza, biografía profesional, géneros, hechos, redes, enlaces, discografía, créditos y fuentes.
- Estadísticas públicas externas solo si una fuente las entrega; cada métrica conserva su contexto y plataforma.
- Conexión opcional de Spotify mediante Authorization Code + PKCE con Client ID del usuario. No hay Client Secret en el cliente.
- YouTube Data API opcional; sin clave se proporciona búsqueda pública, sin mostrar cifras inventadas. Los resultados de canal candidatos se identifican como candidatos.
- Canciones locales reproducibles con `loadSong(index, true)` del motor actual. Si no hay canciones locales, se ofrece búsqueda externa en YouTube.
- Estadísticas personales por cuenta: reproducciones, tiempo, primera/última reproducción, franja horaria y conteos/segundos para normal, Cine, Visual y Karaoke a partir de B104. Los créditos detectados conectan a las otras personas participantes.

## Fuentes y límites
- MusicBrainz: solicitudes serializadas con separación mínima de 1.125 s. El acceso directo desde navegador depende de CORS, disponibilidad y políticas del servicio.
- Wikidata/Wikipedia: nombres, descripciones, enlaces, imágenes y resumen biográfico cuando existe una coincidencia exacta razonable.
- Spotify: datos de artistas e imágenes solo después de conexión opcional. Algunos campos como popularidad y total de seguidores están marcados como obsoletos en la API y pueden no estar disponibles.
- YouTube: `viewCount` mide vistas del canal completo, no necesariamente reproducciones musicales del artista. Las estadísticas requieren una clave de YouTube Data API.
- No se suman métricas heterogéneas entre plataformas. No se promete cobertura para cada persona ni se recopilan datos privados o rumores.
- Las imágenes remotas y las consultas nuevas necesitan Internet; los perfiles y estadísticas ya guardados pueden leerse localmente.

## Protección de datos
- IndexedDB avanza de versión 6 a 7 y crea únicamente el almacén `creatorProfiles` e índices no únicos. No elimina ni recrea `songs`, `settings`, `streamMedia`, `charts` ni `songProfiles`.
- No se modifica ni reemplaza ningún registro de canción para guardar perfiles.
- Las estadísticas personales se guardan en `creatorProfiles` con clave compuesta por cuenta activa y nombre normalizado.
- Tokens temporales de Spotify y clave opcional de YouTube quedan en `sessionStorage`. El Client ID de Spotify se guarda en `localStorage` y no es secreto.

## Prueba manual recomendada
1. Abrir una canción con artista identificado y pulsar su nombre debajo de la carátula.
2. Comprobar que el perfil local abre aun sin conexión.
3. Con Internet, investigar un artista conocido y verificar enlaces, fuentes e imagen.
4. Probar un nombre con homónimos; la ficha no debe asignar la identidad sin confirmación.
5. Abrir una canción local desde la ficha y comprobar que usa el reproductor actual.
6. Escuchar en Modo Cine, Modo Visual, modo normal y Karaoke; confirmar conteos y tiempo por modo.
7. Comprobar el perfil con otro perfil/cuenta de Glasstrack; las estadísticas deben quedar separadas.
8. Revisar IndexedDB: solo aparece el nuevo almacén `creatorProfiles`; stores anteriores y recursos de usuario permanecen intactos.

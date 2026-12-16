# Glasstrack Pro B106 Pre-Beta — Smart Creator + Karaoke Debug Fix

## Base

Construida directamente sobre `Glasstrack_Pro_B105_PREBETA_SMART_CREATOR_KNOWLEDGE_INTELLIGENCE_20261208`. Se mantiene la aplicación completa y la carpeta `Bridge/`.

## Novedades

### Smart Creator — Personalidad visual

- El nombre del artista en el reproductor abre el perfil; se elimina el acceso redundante «Buscar creador» junto al nombre.
- La ficha mantiene separadas la fotografía circular y la cabecera horizontal.
- Se amplía el almacén visual de fotografías del creador (perfil, cabecera y galería) con atribución, fuente, página de origen y licencia disponible.
- Se añade un icono de paleta en la cabecera del perfil. El panel permite elegir color de acento y tipografía.
- Si el navegador permite leer los píxeles de la imagen (CORS), se extrae un color de la fotografía del creador y se ofrece como muestra independiente. Si no, se usa una propuesta estética por género musical.
- Las tipografías son propuestas visuales; no se presentan como preferencias personales del artista salvo que exista una fuente pública que lo diga.
- Las selecciones manuales quedan guardadas por perfil.
- Se conserva la investigación al abrir el perfil: se muestra primero la ficha local y solo se consulta de nuevo cuando vence el caché. No se investiga con el perfil cerrado.

### Karaoke Calibration Debug Fix

- Las marcas automáticas heredadas de la distribución de palabras se identifican por su patrón, se respaldan y se limpian por línea; las marcas manuales reconocibles se conservan.
- La primera palabra pendiente se obtiene de los tiempos realmente guardados para evitar saltos provocados por un índice de progreso antiguo.
- El restablecimiento de Karaoke limpia las marcas/progreso de palabras, pero conserva letra original, líneas LRC y traducciones.
- El restablecimiento normal conserva su función separada de limpiar únicamente los tiempos de las líneas LRC.
- Se ocultan correctamente los controles de Letras Normales mientras está abierta la pestaña de Karaoke.
- Los guardados de traducción actualizan solo los campos de traducción y fusionan los cambios con el registro más reciente de IndexedDB para no sobrescribir tiempos LRC/Karaoke.

## Conservación de datos

- IndexedDB pasa de la versión 7 de B105 a la versión 8 mediante una ampliación aditiva.
- Se crea únicamente el almacén `creatorImages` con índices `profileKey` y `accountId`.
- No se elimina ni recrea `songs`, `settings`, `streamMedia`, `charts`, `songProfiles` ni `creatorProfiles`.
- `Bridge/` se conserva byte por byte respecto a B105.
- No borrar IndexedDB ni LocalStorage al instalar.

## Instalación sugerida

1. Cierra todas las pestañas de Glasstrack B105.
2. Conserva una copia completa de B105 como respaldo.
3. Extrae B106 en una carpeta nueva.
4. Abre B106 desde la misma forma de lanzamiento que utilizas normalmente.
5. Acepta que el navegador complete la ampliación de IndexedDB; no interrumpas la primera carga.
6. Comprueba primero la biblioteca, el reproductor y el Estudio de Letras antes de probar las consultas externas.

## Límites de esta Pre-Beta

- El muestreo de color de fotografías externas depende de que el servidor de imagen permita CORS. Si se bloquea, se usa la paleta sugerida por género; no se descarga la imagen a la fuerza.
- La galería conserva referencias y atribuciones de imágenes. No copia archivos protegidos que los términos de la fuente no permitan almacenar.
- Las fuentes externas requieren sus permisos/credenciales cuando corresponda. Este paquete no incluye claves privadas de Spotify, YouTube o Meta.
- No se pudo certificar la integración completa con la biblioteca real del usuario, su audio y sus credenciales OAuth en el Chrome de destino. Las verificaciones incluidas son estáticas, de lógica aislada y de renderizado de componentes.

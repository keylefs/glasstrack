# B104 Pre-Beta — Informe de validación

**Fecha:** 8 de diciembre de 2026  
**Base:** `Glasstrack_Pro_B103_1_PREBETA_PLAYER_UI_DEBUG_FIX_20261206.zip`  
**Módulo:** Smart Creator Intelligence  
**Build:** B104 · cache-bust `b104-smart-creator-intelligence-20261208-v2`

## Resultado de comprobaciones estáticas

| Comprobación | Resultado |
|---|---|
| Sintaxis JavaScript (`node --check`) | Superada |
| HTML: IDs únicos | Superada — 1.303 IDs, sin duplicados |
| CSS (`tinycss2`) | Superada — 4.400 reglas de nivel superior, sin errores |
| JSON de documentación | Superada — 5 archivos JSON de documentación válidos (más el manifiesto de paquete) |
| Modal y elementos B104 | Presentes en HTML |
| Enlace del artista | Evento de clic y teclado incorporado |
| Reproducción local desde perfil | Reutiliza `loadSong(index, true)` del reproductor existente |
| Créditos | Detección de artista, artista del álbum, compositor, productor, colaborador y relaciones de otros artistas |
| Migración IndexedDB | Inspección estática superada: versión 7 añade `creatorProfiles`; no contiene operaciones de borrado/vaciado de almacenes existentes |
| Bridge | Superada — 8 archivos idénticos a la base B103.1 |
| Capturas de escritorio y móvil | Renderizadas desde el HTML y CSS reales del perfil con datos ficticios marcados |
| ZIP y manifiesto SHA-256 | Superada — 51 entradas ZIP, CRC íntegro y 50 archivos con SHA-256 en el manifiesto |

## Comprobación visual
- Se generaron maquetas de escritorio y móvil desde el HTML y CSS del perfil B104.
- Las cifras, fechas, artista de ejemplo, enlaces y canciones del preview son datos ficticios de demostración; no representan información real de una persona.
- Se revisó la composición completa: identidad, imagen/fondo, enlaces, métricas externas, biografía, estadísticas personales, modos normal/Cine/Visual/Karaoke, canciones locales, créditos, discografía, fuentes, candidatos ambiguos y conectores opcionales.
- Las capturas validan la distribución y los estilos; no equivalen a una prueba E2E de la biblioteca real.

## Pendiente de prueba real en el equipo
Estas pruebas requieren el navegador, la conectividad, las cuentas, las claves/API y la biblioteca real del usuario:
- Consultas reales a MusicBrainz, Wikidata y Wikipedia desde la instalación local (CORS, disponibilidad, cuotas y políticas).
- Spotify OAuth PKCE y YouTube Data API con credenciales propias.
- Reproducción de canciones locales desde la ficha.
- Persistencia de estadísticas al cambiar de cuenta y reiniciar el navegador.
- Confirmación de detección automática tras importar o editar campos de crédito.
- Comprobación del modal y las herramientas en el Chrome/Edge y los tamaños de pantalla del usuario.

No se certifica una prueba end-to-end en la instalación del usuario ni una conexión de red real en esta sesión.

## Límites funcionales conocidos
- El módulo consulta fuentes públicas y profesionales; no recopila datos privados, rumores ni información sensible.
- No se garantiza un perfil completo para cada creador. La cobertura depende de coincidencias exactas, datos publicados, permisos, CORS, cuotas y disponibilidad de imágenes.
- Los nombres ambiguos se dejan como candidatos sin asignar automáticamente biografías o fotografías de una persona posiblemente distinta. Las canciones sin créditos identificables usan una ficha genérica local, sin atribuir datos externos.
- Las estadísticas por modo empiezan a registrarse en B104; no se reconstruye un historial que no existía.
- Las métricas externas conservan su significado: seguidores, popularidad y vistas de canal no se suman entre plataformas ni se presentan como reproducciones de música.
- Spotify y YouTube pueden requerir configuración propia. Spotify se conecta con PKCE y Client ID, sin Client Secret en el navegador; la clave de YouTube se mantiene en la sesión.
- Las imágenes remotas y consultas nuevas necesitan Internet; los textos y estadísticas ya guardados quedan disponibles localmente.

**Conclusión:** B104 supera las comprobaciones estáticas y visuales documentadas y queda preparada como pre-beta para prueba controlada en una copia de la instalación. La validación de red, OAuth, reproducción y datos reales corresponde a la prueba del usuario.

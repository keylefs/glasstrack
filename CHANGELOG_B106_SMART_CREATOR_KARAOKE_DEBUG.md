# B106 — Smart Creator Visual Identity + Karaoke Calibration Debug Fix

- Se retira el botón redundante «Buscar creador» junto al artista del reproductor; el nombre del artista es el acceso a su perfil y la búsqueda global permanece dentro de Smart Creator.
- Se sustituye el glifo genérico del control de estilo por un icono de paleta.
- Se amplía el almacén visual del creador para fotografía circular, cabecera horizontal independiente y galería con procedencia/atribución.
- Se añade extracción opcional de color desde la imagen del creador cuando CORS lo permite. El color extraído aparece como muestra «IMG» en el selector de paleta.
- Se recalculan las sugerencias automáticas según la imagen/género más recientes; se mantienen solo las elecciones manuales del usuario.
- Se reduce el desenfoque y la capa oscura de la cabecera para que se reconozca mejor la fotografía.
- Se elimina un bloqueo visual en Karaoke: los controles y la lista de Letras Normales ahora se ocultan realmente al abrir Calibrar Karaoke.
- Se separan las marcas y el progreso por línea al restablecer Karaoke.
- Se conservan las marcas manuales durante la migración y se respaldan las marcas antiguas que coinciden con la distribución automática heredada.
- Se protege el guardado de traducciones con una actualización parcial de campos para no restaurar tiempos antiguos de LRC/Karaoke.
- Se conserva IndexedDB y se añade `creatorImages` en versión 8, sin migración destructiva.
- Se actualiza Información del reproductor a B106 Pre-Beta y B105 como versión anterior.

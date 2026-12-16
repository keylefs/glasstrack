# Historial acumulado Glasstrack Pro

## B106 Pre-Beta — Smart Creator Visual Identity + Karaoke Debug Fix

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


---

# Complete Update · Registro de cambios

## B102.3 — Reparación de composición en Minimal Focus y Cover Ambient
- Se sustituyen las reglas de posicionamiento que superponían `.cinema-controls` sobre la carátula.
- Minimal Focus muestra carátula, metadatos, controles y volumen en filas independientes en PC.
- Cover Ambient dispone sus controles en una fila propia arriba o abajo de la portada, según la preferencia.
- En móvil y Modo Interfaz Celular, miniatura/metadatos quedan en cabecera y los controles/volumen en un dock inferior separado.
- Se conserva el desplazamiento exclusivo del panel de letras.
- Se actualiza Información del reproductor y los IDs de caché a `b1023-cinema-layout-repair-20261206`.
- Se probaron diez escenarios Chromium con HTML real de Modo Cine y CSS completo; no hubo superposiciones ni desplazamiento de la escena.

## B102.2 — Corrección definitiva de capas y controles de Modo Cine
- Minimal Focus deja de posicionar los controles de reproducción de forma absoluta sobre la carátula; controles y volumen ocupan filas independientes.
- Cover Ambient ordena título, controles, volumen y carátula en filas separadas; el selector Arriba/Abajo cambia el orden sin superposición.
- En móvil, cabecera de carátula/metadatos y dock inferior de controles/volumen quedan separados.
- Se actualiza el identificador de caché de CSS/JS a `b1022-cinema-controls-flow-20261206`.
- Se mantiene el scroll independiente de B102 y no se modifican audio, sincronización, biblioteca ni los otros seis temas.
- Pruebas Chromium con HTML real de Modo Cine: 10 escenarios PC/móvil/Modo Interfaz Celular sin superposición de controles con carátula o metadatos.


- Integración de Media Session: metadatos, playbackState, positionState, play/pause, anterior/siguiente y seek cuando el navegador los admite.
- Nuevo panel Ajustes → Integraciones y conexiones.
- Nuevo puente local WebSocket/HTTP `127.0.0.1:47831`, sin dependencias de terceros.
- Media Bridge: título, artista, álbum, artwork cuando cabe, duración, posición, velocidad, reproducción, aleatorio, repetición, volumen y mute.
- Lyrics Bridge: líneas LRC/TXT, índice actual, línea siguiente, traducciones y marcas de palabras Karaoke.
- Control Bridge: play/pause/toggle, next/previous, seek, volumen interno de Glasstrack, mute y shuffle.
- Widget local para navegador/OBS con líneas, traducción y palabras Karaoke resaltadas; cliente HTML de ejemplo.
- Conservación de índices originales de líneas para evitar desplazar traducciones y marcas Karaoke al compartir letras con líneas vacías/instrumentales.
- `repeat` booleano y `repeatMode` numérico documentados para clientes externos.
- Documentación de protocolo, instalación, Nusa y compatibilidad Windows 7/10/11.
- No se modifica IndexedDB, ni se importa audio al puente, ni se reescribe la biblioteca.

## Complete Update 1.1 — Modo Cine: ocho temas independientes
- Se conserva el Modo Cine original y se añaden ocho composiciones visuales seleccionables: Cinematic Classic, Neon Glow, Aurora, Minimal Focus, Karaoke Stage, Glass Wave, Monochrome y Cover Ambient.
- Cada tema guarda sus ajustes por separado y ofrece controles propios de composición, carátula, letras, fondo y controles.
- Cinematic Classic muestra carátulas anterior/actual/siguiente siguiendo el orden de reproducción disponible sin generar una secuencia aleatoria nueva para la vista previa.
- Aurora añade elección de carátula cuadrada/circular y visualizador envolvente opcional desactivado por defecto. Utiliza el analizador de audio existente y no pide acceso al micrófono.
- Se incorpora un botón Karaoke dentro de Modo Cine que resalta las palabras únicamente cuando ya existen tiempos guardados en el Estudio de Letras.
- La selección de texto queda disponible con mouse y táctil; doble clic selecciona el párrafo y la selección no activa el salto de reproducción.
- Todos los temas mantienen los mismos IDs y handlers de reproducción, pausa, anterior/siguiente, volumen, progreso, traducción y cierre.


## 1.1.1 — Complete Cinema Themes
- Ocho temas de Modo Cine con composiciones y preferencias independientes; Modo Cine original preservado.
- Pantallas de previsualización y personalización por tema.
- Karaoke de Modo Cine y selección/copiar letras usando marcas existentes.
- Aurora: carátula cuadrada/circular y visualizador envolvente configurable, apagado por defecto.
- Se conectaron los controles específicos de cada tema a variables y estilos reales; corrección de actualización en vivo de sliders.
- Ajuste de posición del botón Karaoke, capas de atenuación y carátulas vecinas ocultas.


## 1.1.2 — Aurora: acceso rápido y geometría del espectro
- Añadido acceso rápido al visualizador envolvente en `Ajustes > Tema y diseño > Personalizar reproductor`; apagado por defecto.
- Al activar el acceso rápido, se selecciona automáticamente Aurora en Modo Cine.
- El botón de ajustes avanzados navega desde el subapartado Tema y diseño al subapartado Modo Cine y Letras antes de enfocar la tarjeta Aurora.
- Corregida la normalización `circle`/`circular` para que el espectro automático siga correctamente una carátula circular.
- El espectro cuadrado dibuja el marco por fuera de la portada y respeta la separación configurada y el radio de sus esquinas.
- No se modifican marcas LRC/Karaoke, audio, volumen, biblioteca ni datos IndexedDB.


## B102 — Estabilidad de Modo Cine

- Auto-scroll confinado al panel de letras; eliminado `scrollIntoView()` en el seguimiento de líneas.
- Controles, portada e interfaz permanecen anclados durante el avance hasta el último párrafo.
- Refuerzo de límites de altura y desbordamiento en PC y Modo Interfaz Celular.
- Información del reproductor actualizada a B102.


## B103 Pre-Beta — Reproductor móvil automático y vista completa PC (6 de diciembre de 2026)
- Diseño móvil automático por ancho disponible/puntero táctil; biblioteca amplia y barra inferior compacta.
- Vista completa móvil con carátula, metadatos, controles, volumen y letras debajo del volumen.
- Accesos de EQ, Letras, Voz/Música y Cola en fila independiente; asa para plegar.
- Vista panorámica PC con dos paneles 50/50, fondo ambiental de carátula y biblioteca simplificada.
- Reglas heredadas de posición fija de acciones/letras corregidas para evitar superposición.
- Reproducción y almacenamiento existentes se reutilizan; no se crea una segunda instancia de audio.


## B103.1 Pre-Beta — Player UI Debug Fix (6 de diciembre de 2026)
- La biblioteca móvil recupera su cabecera y acciones; se retira el botón Modo Enfoque/ojito de esta vista.
- La barra compacta utiliza la carátula actual como fondo ambiental desenfocado en toda su superficie.
- El reproductor completo móvil centra la portada sin animación de entrada; el visualizador queda sobre la barra de progreso y las letras debajo del volumen.
- Se elimina el asa/zona invisible para minimizar; la X superior regresa a la biblioteca sin detener el audio.
- EQ, Letras, Voz/Música y Cola se muestran como paneles inferiores independientes, con cierre y desplazamiento interno.
- Vista dividida PC mantiene columnas 50/50 y controles más grandes; el reproductor normal PC conserva su distribución.
- Se sincroniza el balance L/R entre controles y se desactiva 8D al efectuar un ajuste manual.
- No se limpian IndexedDB/LocalStorage ni se reemplazan datos de biblioteca, perfiles o Bridge.

## B106.1 Rebuild — Tanda 3: Mobile Full Player Redesign (12 de diciembre de 2026)
- Reordena controles del reproductor completo móvil en una fila principal de transporte y una fila secundaria de acciones; conserva botones y listeners originales.
- Cambia el visualizador de la expansión móvil a barras horizontales simétricas con el mismo `AnalyserNode`; mantiene el visualizador de PC.
- Añade un fondo ambiental de carátula desenfocado y giratorio lentamente, manteniendo la carátula principal nítida.
- Añade acento cromático derivado de la carátula y contraste adaptativo para el control principal, con fallback al color global si la muestra no está disponible.
- Ajusta los tamaños para pantallas móviles de poca altura y respeta `prefers-reduced-motion`.
- No modifica biblioteca, paneles Tanda 2.1, reproductor normal/teatro PC, Mini Reproductor flotante, motor de audio ni datos guardados.

## B107 — Estabilidad de capas móviles (12 de diciembre de 2026)
- Añade ventanas flotantes para Ecualizador, Voz/Música, Letras y Cola en Vista completa móvil, con una bandeja lateral desplazable que no modifica la geometría del reproductor.
- Restaura correctamente paneles, Popover y estilos originales al cerrar Vista completa.
- Mejora el desplazamiento manual de letras; corrige la prioridad de Ajustes y Cuenta al abrir Modo Vehículo.
- Limpia la previsualización antigua durante la transición del Modo Vehículo.
- Compacta y centra los controles del Modo Cine exclusivamente en celular, sin modificar Karaoke ni las animaciones de las líneas.
- Añade pulsación prolongada para A/B y decoración de letras traducidas; conserva clic derecho en PC.
- Oculta el botón duplicado de Ordenar y mantiene funcional el control original de Biblioteca.
- Actualiza el nombre visible a Modo Estilo e Información del reproductor a B107.
- No altera el almacenamiento ni recursos personales. Ver `Docs/B107_VALIDACION.md` para pruebas y límites.

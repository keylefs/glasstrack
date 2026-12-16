# Glasstrack Pro B107 — Estabilidad de capas móviles

**Fecha:** 12 de diciembre de 2026  
**Base directa:** `Glasstrack_Pro_B106_1_TANDA_3_MOBILE_FULL_PLAYER_REDESIGN_20261212.zip`

## Objetivo

B107 corrige capas, ventanas y gestos de la interfaz celular, conservando el rediseño del reproductor completo de la Tanda 3. Los cambios de presentación se limitan al modo celular. No se reconstruye la biblioteca ni se migran o limpian sus datos.

## Cambios incluidos

1. **Herramientas flotantes de Vista completa móvil:** Ecualizador, Voz/Música, Letras y Cola reutilizan sus paneles y listeners originales dentro de una bandeja flotante horizontal. Una ventana se alinea en la esquina inferior; cuando hay más de una, quedan una junto a otra y la bandeja admite desplazamiento horizontal. La bandeja entra desde abajo y se cierra con animación. El reproductor no cambia de tamaño ni de posición.
2. **Cola de reproducción:** al entrar en la bandeja se retiran temporalmente el atributo Popover y los estilos de posicionamiento globales; al cerrar Vista completa se restauran sus atributos, estilos y ubicación originales.
3. **Desplazamiento manual de letras:** el gesto táctil, rueda o teclado detiene inmediatamente el auto-seguimiento durante 6.5 segundos, para que la lectura manual no sea arrastrada de vuelta por el avance musical. El desplazamiento programático no se confunde con una acción manual.
4. **Ajustes y Modo Vehículo:** la ventana de Ajustes queda por encima de las barras globales y estas dejan de interceptar los toques mientras el panel está activo. Los controles Cuenta de la capa principal no se dibujan sobre Modo Vehículo en celular.
5. **Transición de canción en Modo Vehículo:** se limpia la previsualización anterior y se fuerza un nuevo estado de entrada para la portada y los metadatos de la canción confirmada.
6. **Modo Cine móvil:** controles compactos en una cuadrícula centrada, botón principal simétrico y volumen separado. Las reglas se aplican solo a la interfaz celular; no se modifican el contenido, las animaciones ni la sincronización de las líneas de letras. Karaoke queda intacto.
7. **Gestos A/B y traducción:** mantener presionado un control A/B en celular cancela la repetición. En Modo Cine, mantener presionado el botón de estilo permite activar o quitar decoración en el texto traducido. En PC se conserva el clic derecho.
8. **Ordenar:** se oculta únicamente el botón duplicado de la barra rápida móvil. El botón original `#btn-library-sort-toggle` queda visible y funcional. Su ventana de filtros se mueve temporalmente al `body` en móvil para que no la recorte la navegación horizontal; después vuelve a su posición original.
9. **Nombre del ajuste:** el nombre visible pasa a «Modo Estilo» sin renombrar IDs, clases ni claves internas.
10. **Información del reproductor:** el encabezado y el registro de versión quedan actualizados a B107.

## Instalación segura

1. Cierra Glasstrack y realiza una copia de seguridad de tu carpeta actual.
2. Extrae `Glasstrack_Pro_B107_PATCH_3_ARCHIVOS_20261212.zip` en una carpeta temporal.
3. Reemplaza únicamente `index.html`, `styles.css` y `script.js` en una copia de prueba de la instalación.
4. Conserva las demás carpetas y recursos, especialmente `Bridge/`, imágenes, portadas, fondos y datos locales.
5. Abre Glasstrack en el mismo origen/ruta habitual de Chrome o Edge.

**No borres los datos del sitio, IndexedDB ni LocalStorage.**

## Protección y límites

B107 no modifica la versión de IndexedDB, no borra canciones, playlists, perfiles, carátulas, fondos ni archivos de `Bridge/`, y no incorpora una limpieza de LocalStorage. La aplicación completa no pudo abrirse en el navegador aislado del entorno porque Chromium devolvió `ERR_BLOCKED_BY_ADMINISTRATOR`; por eso la prueba con tu biblioteca real, el audio y la persistencia final corresponde hacerla en tu Chrome/Edge habitual. El detalle de las pruebas reducidas está en `Docs/B107_VALIDACION.md`.

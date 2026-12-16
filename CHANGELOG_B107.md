# CHANGELOG — Glasstrack Pro B107

**12 de diciembre de 2026**  
**Base:** B106.1 Tanda 3 — Mobile Full Player Redesign.

- Se añaden ventanas flotantes compactas para Ecualizador, Voz/Música, Letras y Cola en el reproductor completo móvil. Los paneles originales se trasladan y restauran; no se clonan sus botones ni listeners.
- La bandeja admite varias ventanas en una fila horizontal desplazable; una sola ventana se alinea en la esquina inferior. El reproductor expandido mantiene su geometría.
- La Cola deja temporalmente Popover API y posicionamiento global mientras está en la bandeja; se restablecen sus atributos y estilos al salir.
- El auto-seguimiento de letras cede inmediatamente ante interacción manual, permitiendo el desplazamiento táctil independiente del avance musical.
- Ajustes gana prioridad sobre las barras globales en celular. Cuenta deja de superponerse al Modo Vehículo móvil.
- La transición de Modo Vehículo limpia la portada de previsualización antigua antes de introducir la pista confirmada.
- Modo Cine móvil usa controles centrados y compactos; no se modifican los nodos de las líneas, la sincronización ni Karaoke.
- Se incorporan pulsaciones prolongadas para cancelar A/B y alternar la decoración de la traducción en Modo Cine. El clic derecho de PC continúa disponible.
- Se oculta el duplicado móvil de Ordenar y se conserva visible el control original; el popover de filtros se porta temporalmente al `body` para evitar recortes.
- «Modo Visual» cambia su nombre visible a «Modo Estilo». Se actualiza Información del reproductor a B107.
- No se modifica el esquema de IndexedDB ni se limpian LocalStorage, biblioteca, perfiles, fondos, carátulas o recursos Bridge.

## Validación

- `node --check script.js`: correcto.
- Parseo del bloque CSS B107: cero errores.
- HTML: 1330 IDs; sin IDs duplicados.
- Chromium en harness reducido: traslado/restauración de los cuatro paneles; posición en esquina para una ventana; fila lateral desplazable para múltiples; animación de cierre; restauración del Popover de Cola; capa de Ajustes; ocultación de Cuenta en Vehículo; control de Ordenar y popover; eventos de pulsación larga A/B y traducción.
- Prueba reducida de letras: scroll programático no se interpreta como gesto manual; interacción táctil detiene el auto-seguimiento.
- Prueba reducida del Modo Cine: cuadrícula compacta y botón principal centrado.
- Prueba de CSS de Modo Vehículo: regla de animación de entrada de carátula aplicada.
- No fue posible iniciar la aplicación completa en este entorno (`ERR_BLOCKED_BY_ADMINISTRATOR`). Falta aceptación final con la biblioteca y reproducción reales en Chrome/Edge del usuario.

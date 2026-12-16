# Glasstrack Pro B106.1 — Tanda 1 Bugfix: PC Theater Floating Tool Overlay

- Sustituida la fila inferior acoplada por ventanas de cristal flotantes sobre el área del reproductor en Vista completa PC.
- Abrir herramientas no modifica el grid ni las dimensiones del reproductor o biblioteca.
- EQ, Voz/Música, Letras y Cola conservan sus nodos originales y se muestran en orden de apertura.
- El portal es transparente/semitransparente y permite desplazamiento horizontal si se abren más herramientas de las que caben.
- La Cola abandona temporalmente Popover API al entrar y restaura `popover="manual"` al salir.
- Los botones Vista completa/Pantalla completa quedan en una capa estable; Letras, Calibrar Letras y Modo Estudio quedan por encima cuando están abiertos.
- Escape cierra la herramienta más reciente y respeta los diálogos de calibración/Estudio.
- La corrección solo afecta Vista completa PC; no modifica la interfaz móvil, el PC normal ni el Mini Reproductor flotante de PC.
- No se cambia IndexedDB, LocalStorage, biblioteca personal ni Bridge.

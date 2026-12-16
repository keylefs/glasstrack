# B106.1 Tanda 1 Bugfix — Informe de validación

**Fecha:** 11 de diciembre de 2026  
**Objetivo:** cambiar las ventanas acopladas de la primera Tanda 1 por paneles flotantes translúcidos sobre el reproductor, y corregir la jerarquía de los botones Vista completa/Pantalla completa frente a Letras y Estudio.

## 1. Comprobaciones estáticas

| Comprobación | Resultado |
|---|---|
| `node --check script.js` | Correcto |
| HTML parseado | 1.326 IDs únicos, sin duplicados |
| Portal `#gt-pc-theater-tool-dock` | 1 instancia |
| CSS analizado con tinycss2 | 4.543 reglas top-level; cero errores de parseo |
| Caché CSS/JS | Identificadores nuevos `b1061-tanda1-overlay-layer-bugfix-20261211-v2` |
| Archivos de aplicación modificados | Solo `index.html`, `styles.css`, `script.js` |
| `Bridge/` | Sin cambios respecto al paquete Tanda 1 anterior |
| IndexedDB/LocalStorage | Sin cambios de esquema ni operaciones de borrado |

## 2. Pruebas de DOM/CSS en Chromium

Método: fixture de navegador construido con el HTML real de Glasstrack, la hoja CSS completa y el administrador flotante exacto del `script.js`. Se simuló el movimiento que realiza el controlador original de Cola hacia `document.body` y las acciones DOM de los botones de cierre para comprobar la secuencia del gestor. No se ejecutó el motor de aplicación completo.

| Escenario | Resultado |
|---|---|
| Entrar en Vista completa PC | El portal se mueve a `BODY` y se posiciona sobre `#player-card` |
| Abrir EQ | Panel flotante de cristal; no crea fila ni modifica grid |
| Abrir Voz/Música, Letras y Cola | Los cuatro aparecen en la misma capa, ordenados por activación |
| Portal con cuatro paneles | Coincide en x/y/ancho/alto con el área de `#player-card`; desplazamiento horizontal disponible |
| Dimensión de `#app-layout` | 1404×904 antes y después de abrir cuatro paneles |
| Dimensión/posición de `#player-card` | 18,78,694×904 antes y después de abrir cuatro paneles |
| X de herramienta / Escape | Cierre dirigido a la herramienta más reciente en el fixture |
| Estudio de Letras abierto + Escape | Estudio permanece abierto; Escape no lo intercepta |
| Botones Vista/Pantalla completa | `z-index: 1402`; conservan capa funcional normal |
| Barra global | `z-index: 1400`, ya no utiliza el nivel extremo que superaba los diálogos |
| Calibrar Letras / Modo Estudio | `z-index: 3000`, por encima de la barra global |
| Salir de Vista completa | EQ, VM, Letras y Cola vuelven a sus padres originales; Cola recupera `popover="manual"` |
| Móvil 700×850 táctil | Portal no se activa ni reubica paneles |

## 3. Pruebas no certificadas

- El fixture `about:blank` impide inicializar IndexedDB en este entorno, por lo que no se ejecutó el arranque íntegro de `script.js` con almacenamiento real.
- No se certificó reproducción de audio, estado de biblioteca personal ni cada handler de aplicación en Chrome/Edge del usuario.
- La aceptación final debe realizarse en una copia de la instalación del usuario.

## 4. Protección de datos

- No se cambia la versión ni estructura de IndexedDB.
- No se borra LocalStorage.
- No se reescriben canciones, perfiles, carátulas o playlists.
- No se modifican archivos de `Bridge/`.

# Guía — Complete Cinema Themes 1.1.2

## Temas
1. Modo Cine original: diseño anterior, sin alteraciones.
2. Cinematic Classic: carrusel anterior/actual/siguiente, perspectiva y duración configurables.
3. Neon Glow: color neon, intensidad, borde, pulso y scanlines.
4. Aurora: carátula cuadrada o circular; visualizador envolvente en barras, onda o doble espectro.
5. Minimal Focus: letras protagonistas, anchura, escala activa, opacidad contextual, metadatos y posición de progreso.
6. Karaoke Stage: resaltado progresivo/pulso/subrayado, color, brillo, acento y guía.
7. Glass Wave: desenfoque, opacidad, borde, sombra y separación de paneles.
8. Monochrome: contraste, escala de grises, peso tipográfico, marco e inversión de resaltado.
9. Cover Ambient: fondo de portada, desenfoque, oscuridad, zoom, metadatos y panel de letras.

## Configuración independiente
Las preferencias se guardan en `glasstrack_cinema_theme_configs_v1`, indexadas por tema. La selección se guarda en `glasstrack_cinema_theme_selected_v1`. El Modo Cine original no recibe ni sobrescribe estas preferencias.

## Aurora y visualizador envolvente
- El visualizador está apagado por defecto.
- Utiliza el `AnalyserNode` existente de Glasstrack; no usa `getUserMedia`, no solicita permisos de micrófono y no crea otra ruta de audio.
- `Forma del visualizador = Adaptar a la carátula` sigue `Forma de la carátula`: normaliza `circle`/`circular` para portada redonda y dibuja el marco cuadrado con las esquinas que corresponden a la portada cuadrada.
- Diseño: barras, onda continua o doble espectro.
- Ajustes: intensidad, grosor, separación, color (carátula/acento/personalizado), brillo, velocidad, segmentos y distribución de frecuencias.
- La separación ajustable se mide desde el borde real de la carátula. El canvas se coloca sobre el perímetro de la portada, no cubre su imagen ni intercepta clics.
- Acceso rápido: `Ajustes > Tema y diseño > Personalizar reproductor`. Está apagado por defecto; activarlo selecciona Aurora. El botón de ajustes avanzados abre `Modo Cine y Letras` y enfoca la tarjeta Aurora.

## Karaoke y texto
El botón con micrófono es un control visual y no activa un micrófono físico. Consume las marcas por palabra existentes. Seleccionar texto con mouse/táctil no debe ejecutar el salto de palabra.

## Compatibilidad y seguridad de datos
No se cambian el formato de letras, tiempos LRC, tiempos de palabra, traducciones, biblioteca ni almacenamiento IndexedDB. Los ajustes del tema se guardan en `localStorage` con claves aisladas.

## Correcciones 1.1.2
- Se corrigió la conversión `circle` → `circular` para el renderer del espectro.
- La separación del marco cuadrado/circular se aplica como distancia real a la portada.
- Se adaptan las esquinas del marco cuadrado al radio de la carátula.
- El acceso rápido navega correctamente entre los dos subapartados de Ajustes.

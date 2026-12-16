# Glasstrack Pro B106.1 — Tanda 3

**Mobile Full Player Redesign**  
Fecha: 12 de diciembre de 2026  
Base directa: Tanda 2.1 — Mobile Primary Layer & Overlap Bug Fix.

## Cambios

- El reproductor completo móvil adopta una cuadrícula vertical renovada: carátula, título/artista, visualizador horizontal, progreso y tiempos, dos niveles de controles, volumen, letras y accesos inferiores.
- La fila principal agrupa Anterior, Reproducir/Pausar y Siguiente; la secundaria agrupa Aleatorio, Repetir, A-B, Favorito y Velocidad. Se reutilizan los controles existentes y sus listeners.
- El visualizador radial de la expansión móvil se convierte en una onda horizontal simétrica. Reutiliza el canvas y el `AnalyserNode` existentes, conserva la preferencia de activación y deja intacta la representación vertical de PC.
- Se aplica un fondo ambiental difuminado basado en la carátula, con rotación lenta de 46 segundos. La carátula principal sigue inmóvil y nítida.
- Se obtiene un acento cromático de la carátula para el botón principal, el deslizador y los detalles. El contraste del icono/texto del botón se ajusta a la luminosidad; en caso de imagen inaccesible se usa el color principal existente.
- Se corrige el tamaño de portada y visualizador en pantallas móviles de poca altura para evitar cruces entre portada, visualizador y progreso.
- Se respeta `prefers-reduced-motion` para desactivar el giro del fondo.
- Se actualizan los identificadores de caché de CSS y JavaScript.

## Fuera de alcance

No se cambia la interfaz normal de PC, la vista completa/teatro PC, el Mini Reproductor flotante, la Biblioteca, los paneles de Tanda 2.1, el motor de audio, los listeners de controles, playlists, IndexedDB, LocalStorage ni recursos personales.

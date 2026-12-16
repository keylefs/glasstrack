# Compatibilidad Nusa / Windows Media Session

## Estado de la investigación (5 de diciembre de 2026)

La página oficial de Nusa muestra la versión 1.3.2 y la presenta para Windows 10 (versión 1809 o posterior) y Windows 11, 64 bits. Nusa indica que su widget de música controla el reproductor que ya se está usando y muestra letras sincronizadas; la propia página identifica LRCLIB como fuente de sus letras. En su descripción pública no se documenta un API o sistema de complementos para que otra aplicación entregue un LRC personalizado, sustituya la fuente de letras o controle el deslizador de volumen de Nusa.

Fuentes oficiales consultadas:
- Nusa: https://rama2555.github.io/nusa/
- Versiones de Nusa: https://github.com/rama2555/nusa/releases
- Microsoft System Media Transport Controls: https://learn.microsoft.com/en-us/uwp/api/windows.media.systemmediatransportcontrols
- MDN Media Session API: https://developer.mozilla.org/en-US/docs/Web/API/Media_Session_API

## Qué sí implementa Glasstrack

1. `navigator.mediaSession` publica título, artista, álbum, carátula, estado, posición y velocidad, y registra las acciones multimedia que admita el navegador.
2. En navegadores y Windows compatibles, el usuario-agente puede exponer la sesión a los controles multimedia del sistema. Nusa dice que sigue los reproductores que aparecen en la superposición multimedia de Windows; por eso puede detectar la sesión de Chrome/Edge si la exponen correctamente.
3. Glasstrack Connect transmite sus metadatos, las líneas LRC/TXT locales, traducciones y tiempos de Karaoke a un widget local o a cualquier cliente que implemente `Docs/PROTOCOLO_API.md`.
4. El widget local incluido permite controlar el volumen interno de Glasstrack. No modifica el volumen maestro de Windows.

## Qué no se puede prometer con la API pública de Nusa

- La Media Session API no contiene un campo estándar para enviar letras sincronizadas. La sesión multimedia puede compartir metadatos, estado, posición y acciones; el Lyrics Bridge es un canal local propio de Glasstrack.
- No se encontró documentación pública de Nusa que permita inyectar letras de terceros o cambiar su fuente LRCLIB por las letras locales de Glasstrack.
- No se encontró documentación pública de Nusa que permita reasignar su propio deslizador de volumen al control interno de Glasstrack.

Por tanto, Nusa puede detectar la canción/controles cuando Windows y el navegador publican la sesión, pero podría seguir consultando LRCLIB para sus letras. Para mostrar exactamente las letras guardadas en Glasstrack y controlar el volumen de Glasstrack, usa `Bridge/widget.html`, OBS Browser Source o un cliente compatible con Glasstrack Connect. No se inyecta código dentro de Nusa ni se altera su proceso.

## Windows 7 / Windows 10 / Windows 11

- Nusa declara Windows 10 versión 1809 o posterior y Windows 11, 64 bits. Nusa no es compatible oficialmente con Windows 7.
- Microsoft documenta System Media Transport Controls como una API introducida en Windows 10; Windows 8.1 utilizaba la generación anterior de controles multimedia. La integración Nusa/SMTC de este paquete no debe darse por garantizada en Windows 7.
- El puente Python utiliza solo la biblioteca estándar. La documentación oficial de Python indica que Python 3.8 es la línea para Windows 7, pero Python 3.8 llegó al fin de vida el 7 de octubre de 2024 y ya no recibe actualizaciones de seguridad. En Windows 10/11 se recomienda una versión de Python actualmente mantenida.
- En Windows 7, el puente local podría ejecutarse con Python 3.8, pero esta es una compatibilidad limitada y sin soporte de seguridad actual; la app web y Media Session dependen además del navegador instalado.

## Privacidad y uso sin internet

- Las letras se toman de la biblioteca local de Glasstrack. El puente no consulta LRCLIB ni otro servicio de letras.
- El servidor escucha solo en `127.0.0.1`; no es un servidor de red local ni de internet.
- El widget y el puente pueden funcionar sin internet después de extraer el paquete y abrir la aplicación. La página principal conserva las dependencias CDN que ya tenía la base B101.1, de modo que algunas funciones existentes que dependen de esas bibliotecas pueden requerir que el navegador tenga esos recursos disponibles.

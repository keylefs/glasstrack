# B103.1 Pre-Beta — Player UI Debug Fix

Fecha: 6 de diciembre de 2026

## Biblioteca móvil
- Se elimina de la interfaz móvil el botón del ojo/Modo Enfoque; se conserva su código interno.
- Cabecera móvil conserva Menú, Vehículo, Pantalla completa, opciones de tres puntos y Cuenta.
- Añadir, Ordenar y Vista quedan en una fila de acciones; Canciones, Me Gusta, Ocultos y Playlists quedan agrupados como pestañas.
- Playlists vuelve a su posición original en PC mediante el ancla de escritorio.
- Búsqueda debajo de acciones/pestañas y lista a ancho completo con espacio reservado para barra compacta.

## Reproductor compacto y completo móvil
- Fondo ambiental de carátula difuminada para toda la barra compacta.
- La barra compacta abre el mismo reproductor al tocar el área fuera de sus controles.
- Vista completa sin animación de entrada de carátula; portada centrada.
- Fondo completo móvil toma la carátula actual y aplica desenfoque/oscurecimiento.
- Visualizador en un slot independiente encima del progreso.
- Letras debajo del volumen y desplazamiento interno.
- EQ, Letras, Voz/Música y Cola se mantienen como paneles inferiores exclusivos, con cierre propio.
- Se retira el asa inferior invisible; la X cierra la vista completa sin detener la reproducción.

## PC
- Vista dividida 50/50 mantiene reproductor y biblioteca en columnas iguales.
- Se mejoran tamaños de controles y herramientas solo dentro de la vista dividida.
- La biblioteca de la vista dividida utiliza la carátula actual como fondo ambiental difuminado.
- El reproductor PC normal conserva su diseño.

## Conservación
- No se elimina el sistema de cuentas ni sus datos.
- No se alteran canciones, biblioteca, perfiles, sincronizaciones, letras, fondos, IndexedDB, LocalStorage ni el Bridge.
- Se conserva el motor de audio único.

## Verificación
- JavaScript sin errores de sintaxis.
- HTML sin IDs duplicados.
- CSS sin errores de parseo.
- Matriz visual móvil/PC y tres capturas de previsualización incluidas.

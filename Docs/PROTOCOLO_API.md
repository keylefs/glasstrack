# Glasstrack Connect — Protocolo local v1

## Transporte

- WebSocket: `ws://127.0.0.1:47831/ws?token=TOKEN&role=client`
- Estado HTTP: `GET http://127.0.0.1:47831/api/health`
- Estado actual (requiere token): `GET http://127.0.0.1:47831/api/state?token=TOKEN`
- Comando HTTP: `POST http://127.0.0.1:47831/api/command`, JSON con `token`, `action` y opcionalmente `value`.
- Widget: `http://127.0.0.1:47831/widget.html`

El token exacto está en `Bridge/bridge_config.json`. No uses el token de ejemplo de otra instalación.

## Roles WebSocket

- `role=player`: lo usa Glasstrack. Envía mensajes `{"type":"state","data":{...}}` y recibe comandos.
- `role=client`: lo usan widgets y aplicaciones integradas. Recibe eventos `state` y envía `command`.

## Estado enviado por Glasstrack

```json
{
  "schema": "glasstrack-connect-state/1",
  "app": "Glasstrack Pro",
  "timestamp": 0,
  "track": {
    "id": "id-local-de-cancion",
    "title": "Título",
    "artist": "Artista",
    "album": "Álbum",
    "artwork": "data:image/...",
    "duration": 210
  },
  "playback": {
    "state": "playing",
    "position": 42.5,
    "duration": 210,
    "playbackRate": 1,
    "shuffle": false,
    "repeat": false,
    "repeatMode": 0,
    "volume": 0.75,
    "muted": false
  },
  "lyrics": {
    "available": true,
    "format": "LRC",
    "lines": [{"index":0,"time":0.0,"text":"Primera línea"}],
    "currentLineIndex": 0,
    "currentLine": "Primera línea",
    "nextLine": "Segunda línea",
    "translationLanguage": "es",
    "translations": ["Primera traducción"],
    "karaokeWords": {"0":[{"index":0,"time":0.1,"text":"Primera"}]},
    "currentWordIndex": 0,
    "timelinePosition": 42.5
  }
}
```

Los tiempos LRC y `karaokeWords[*].time` están en la línea temporal de letras de Glasstrack. `playback.position` está en segundos reales del elemento de audio. Usa `lyrics.timelinePosition` para comparar marcas; no apliques `lyricsCalibration` otra vez. `lines[].index` conserva el índice original de `lrcLines`, incluso cuando alguna línea está vacía/instrumental; úsalo para acceder a `translations[]` y `karaokeWords` sin desplazar marcas. `currentTranslation` contiene la traducción de la línea activa cuando existe. `repeat` es booleano; `repeatMode` es `0` desactivado, `1` repetir lista y `2` repetir canción.

`artwork` puede venir vacío cuando la carátula excede el tamaño de transporte permitido. Los widgets deben mostrar un placeholder.

## Comandos admitidos

| Acción | `value` | Efecto |
|---|---|---|
| `play` | — | Reproduce Glasstrack |
| `pause` | — | Pausa Glasstrack |
| `toggle` | — | Alterna reproducción/pausa |
| `next` | — | Siguiente pista |
| `previous` / `prev` | — | Pista anterior |
| `seek` | segundos | Busca la posición indicada |
| `setVolume` / `set_volume` | 0–1 | Cambia el volumen interno de Glasstrack |
| `mute` | booleano opcional | Silencia/activa el audio de Glasstrack |
| `shuffle` | booleano opcional | Alterna o establece modo aleatorio |

Ejemplo WebSocket:

```js
const ws = new WebSocket('ws://127.0.0.1:47831/ws?token=TOKEN&role=client');
ws.addEventListener('message', event => {
  const message = JSON.parse(event.data);
  if (message.type === 'state') console.log(message.data.track, message.data.lyrics.currentLine);
});
ws.addEventListener('open', () => ws.send(JSON.stringify({ type:'command', action:'setVolume', value:0.65 })));
```

## Comando HTTP

```http
POST /api/command HTTP/1.1
Host: 127.0.0.1:47831
Content-Type: application/json

{"token":"TOKEN","action":"setVolume","value":0.65}
```

El endpoint responde `202` si el reproductor está conectado y acepta el comando para entrega. Responde `409` si el reproductor todavía no está conectado.

## Contrato de volumen

`setVolume` cambia el control `#volume` de Glasstrack y dispara el mismo evento `input` que el control de la interfaz. Así, el mezclador externo y las interfaces de Cine/Karaoke conservan el comportamiento ya existente. No modifica el volumen maestro de Windows.

## Seguridad

- Bind exclusivo en `127.0.0.1`.
- Token obligatorio en WebSocket y comandos HTTP.
- No expongas el puerto con reenvío de puertos ni un proxy público.
- El puente no implementa autenticación multiusuario ni cifrado TLS: está diseñado solo para loopback local.

## Media Session del navegador

Media Session publica metadatos de la pista, estado, posición y acciones de control que admita el navegador. No transmite letras LRC/Karaoke ni el volumen del reproductor como un campo estándar. Para letras y volumen interno se usa Glasstrack Connect (`/ws`), no Media Session. La presencia y exposición al sistema dependen del navegador y de Windows.

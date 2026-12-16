(() => {
  'use strict';
  const TOKEN = 'gtc_BpiOUBb6_aMaiL61WXb2jx2nv1c4eQeHjt-ZcwbHqDA';
  const URL = `ws://127.0.0.1:47831/ws?token=${encodeURIComponent(TOKEN)}&role=client`;
  const $ = id => document.getElementById(id);
  const status = $('status');
  let ws = null, state = null, reconnect = 0, retry = 1500, seekDragging = false, pendingSeek = null, lastReceive = 0;
  let basePosition = 0, baseAt = 0;
  const fmt = value => { const s = Math.max(0, Math.floor(Number(value)||0)); return `${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`; };
  function send(action, value) { if (!ws || ws.readyState !== WebSocket.OPEN) return false; const requestId = `w-${Date.now()}-${Math.random().toString(16).slice(2,7)}`; ws.send(JSON.stringify({type:'command',action,value,requestId})); return true; }
  function connect() {
    clearTimeout(reconnect);
    try { ws = new WebSocket(URL); } catch (_) { retryConnect(); return; }
    status.textContent = 'Conectando…'; status.classList.remove('online');
    ws.addEventListener('open', () => { retry = 1500; status.textContent='Conectado'; status.classList.add('online'); });
    ws.addEventListener('message', event => { let msg; try { msg=JSON.parse(event.data); } catch(_) { return; } if(msg.type==='state' && msg.data) render(msg.data); });
    ws.addEventListener('close', () => { status.textContent='Desconectado'; status.classList.remove('online'); retryConnect(); });
    ws.addEventListener('error', () => { status.textContent='Sin puente'; status.classList.remove('online'); });
  }
  function retryConnect(){ clearTimeout(reconnect); reconnect=setTimeout(connect,retry); retry=Math.min(10000,Math.round(retry*1.5)); }
  function render(next) {
    state = next; lastReceive=Date.now(); basePosition=Number(state.playback?.position)||0; baseAt=performance.now();
    const track=state.track||{}; const lyrics=state.lyrics||{}; const playback=state.playback||{};
    $('title').textContent=track.title||'Sin canción'; $('artist').textContent=track.artist||'Artista desconocido'; $('album').textContent=track.album||'';
    if(track.artwork && $('cover').src!==track.artwork) $('cover').src=track.artwork; else if(!track.artwork) $('cover').removeAttribute('src');
    const idx=Number(lyrics.currentLineIndex); const lines=Array.isArray(lyrics.lines)?lyrics.lines:[];
    $('previous-line').textContent=idx>0 && lines[idx-1]?lines[idx-1].text:'';
    $('current-line').textContent=lyrics.currentLine||'No hay una línea sincronizada en este instante.';
    $('next-line').textContent=lyrics.nextLine||'';
    const translation=lyrics.currentTranslation || (Array.isArray(lyrics.translations) && idx>=0 ? lyrics.translations[idx] : '');
    $('translation-line').textContent=translation||''; $('translation-line').hidden=!translation;
    const wordRoot=$('karaoke-words'); wordRoot.replaceChildren();
    const wordList=lyrics.karaokeWords && idx>=0 ? (lyrics.karaokeWords[String(idx)]||[]) : [];
    if(Array.isArray(wordList) && wordList.length){
      wordRoot.hidden=false;
      wordList.forEach((word,i)=>{const span=document.createElement('span');span.textContent=word.text||word.word||'';if(i<=Number(lyrics.currentWordIndex))span.classList.add('active');wordRoot.appendChild(span);});
    } else wordRoot.hidden=true;
    const dur=Number(playback.duration)||Number(track.duration)||0;
    $('duration').textContent=fmt(dur); $('position').textContent=fmt(playback.position);
    if(!seekDragging) $('seek').value=String(dur>0?Math.round((Number(playback.position)||0)/dur*1000):0);
    $('play').textContent=playback.state==='playing'?'Ⅱ':'▶';
    const volume=Math.round((Number(playback.volume)||0)*100); $('volume').value=String(volume); $('volume-value').textContent=`${volume}%`;
    $('mode').textContent=`${playback.shuffle?'Aleatorio · ':''}${playback.playbackRate||1}× · ${lyrics.format||'Sin letras'}`;
  }
  function paintPosition(){ if(!state)return; const p=state.playback||{}; const duration=Number(p.duration)||0; let position=basePosition; if(p.state==='playing') position += Math.max(0,(performance.now()-baseAt)/1000)*(Number(p.playbackRate)||1); position=Math.min(duration||position,position); if(!seekDragging){$('position').textContent=fmt(position); if(duration>0)$('seek').value=String(Math.round(position/duration*1000));} requestAnimationFrame(paintPosition); }
  document.querySelectorAll('[data-action]').forEach(btn=>btn.addEventListener('click',()=>send(btn.dataset.action)));
  $('volume').addEventListener('input',()=>{$('volume-value').textContent=`${$('volume').value}%`;send('setVolume',Number($('volume').value)/100);});
  $('seek').addEventListener('pointerdown',()=>seekDragging=true); $('seek').addEventListener('pointerup',()=>{ const duration=Number(state?.playback?.duration)||0; if(duration>0)send('seek',duration*Number($('seek').value)/1000); seekDragging=false; }); $('seek').addEventListener('change',()=>{const duration=Number(state?.playback?.duration)||0;if(duration>0)send('seek',duration*Number($('seek').value)/1000);seekDragging=false;});
  connect(); requestAnimationFrame(paintPosition);
})();
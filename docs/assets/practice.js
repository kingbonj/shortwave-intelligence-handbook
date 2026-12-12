(() => {
  const form = document.querySelector('#practice-tuner');
  const player = document.querySelector('#practice-output');
  const status = form.querySelector('output');
  let recording, url, revision=0;
  async function samples() {
    const response=await fetch('assets/alder-beacon-iq.wav');
    if(!response.ok) throw Error('Missing practice file');
    const data=new DataView(await response.arrayBuffer());
    // The companion generator writes canonical PCM stereo with a 44-byte header.
    if(data.getUint32(24,true)!==48000 || data.getUint16(22,true)!==2 || data.getUint16(34,true)!==16
        || data.getUint32(36)!==0x64617461) throw Error('Unexpected IQ format');
    return new Int16Array(data.buffer,44,data.getUint32(40,true)/2);
  }
  function detect(iq,offset) {
    const taps=97, mid=(taps-1)/2, frames=Math.floor((iq.length/2-taps)/4);
    const real=[],imag=[];
    for(let k=0;k<taps;k++) {
      const x=k-mid;
      const h=(x?Math.sin(2*Math.PI*3000*x/48000)/(Math.PI*x):.125)*(.5-.5*Math.cos(2*Math.PI*k/(taps-1)));
      const angle=2*Math.PI*offset*x/48000;
      real.push(h*Math.cos(angle));imag.push(-h*Math.sin(angle));
    }
    const pcm=new Int16Array(frames);
    let previous=0, highpass=0;
    for(let n=0;n<frames;n++) {
      let i=0,q=0;
      for(let k=0;k<taps;k++) {
        const pos=n*8+k*2;
        i+=real[k]*iq[pos]-imag[k]*iq[pos+1];q+=real[k]*iq[pos+1]+imag[k]*iq[pos];
      }
      const env=Math.hypot(i,q);
      highpass=n ? .985*(highpass+env-previous) : 0;
      previous=env;pcm[n]=Math.max(-32768,Math.min(32767,Math.round(2*highpass)));
    }
    const header=new DataView(new ArrayBuffer(44));
    for(const [at,four] of [[0,'RIFF'],[8,'WAVE'],[12,'fmt '],[36,'data']])
      for(let j=0;j<4;j++) header.setUint8(at+j,four.charCodeAt(j));
    for(const [at,value] of [[4,36+pcm.byteLength],[16,16],[24,12000],[28,24000],[40,pcm.byteLength]])header.setUint32(at,value,true);
    for(const [at,value] of [[20,1],[22,1],[32,2],[34,16]])header.setUint16(at,value,true);
    return new Blob([header.buffer,pcm],{type:'audio/wav'});
  }
  form.hidden=false;
  form.addEventListener('submit',async event=>{
    event.preventDefault();
    const dial=form.elements.dial.valueAsNumber, request=++revision;
    status.textContent='Tuning the recording…';
    try {
      recording ||= samples();
      const iq=await recording;
      if(request!==revision)return;
      const blob=detect(iq,(dial-7367)*1000);
      player.pause(); if(url)URL.revokeObjectURL(url);
      player.src=url=URL.createObjectURL(blob);player.hidden=false;
      status.textContent=dial+' kHz · AM · 6 kHz filter';
      await player.play().catch(()=>{status.textContent+=' · Use the player to start.';});
    } catch {recording=null;status.textContent='Could not open the IQ file. Download the WAV or reopen the handbook online to cache it.';}
  });
})();

/* Local homepage animation controls; same SVG on every screen. */
(() => {
  'use strict';
  function init(){
    const art=document.querySelector('.final-art');
    if(!art||art.dataset.ready)return;
    const button=art.querySelector('.final-motion');
    if(!button)return;
    art.dataset.ready='1';
    const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
    let manual=false,visible=true;
    function sync(){
      art.dataset.paused=String(manual||!visible||document.hidden||reduced.matches);
      button.hidden=reduced.matches;
      button.textContent=manual?'Reprendre':'Pause';
      button.setAttribute('aria-pressed',String(manual));
    }
    button.addEventListener('click',()=>{manual=!manual;sync();});
    document.addEventListener('visibilitychange',sync);
    reduced.addEventListener?.('change',sync);
    if('IntersectionObserver' in window){
      const observer=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();});
      observer.observe(art);
      window.addEventListener('pagehide',e=>{if(!e.persisted)observer.disconnect();});
    }
    sync();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  if(typeof document$!=='undefined')document$.subscribe(init);
})();

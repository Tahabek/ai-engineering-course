/* Laboratoires Jour 2 : données fictives, calculs locaux, aucune collecte. */
(() => {
  "use strict";
  function init() {
    document.querySelectorAll("[data-j2]").forEach(lab => {
      if (lab.dataset.ready) return;
      lab.dataset.ready = "1";
      const q = s => lab.querySelector(s);
      if (lab.dataset.j2 === "temperature") {
        const input = q("[data-range]"), logits = [3,2,1.3,.2];
        const render = () => {
          const t = Number(input.value), e = logits.map(x => Math.exp((x-3)/t));
          const sum = e.reduce((a,b)=>a+b,0);
          q("[data-value]").textContent=t.toFixed(1);
          lab.querySelectorAll("[data-bar]").forEach((el,i)=>el.style.width=(100*e[i]/sum)+"%");
          lab.querySelectorAll("[data-percent]").forEach((el,i)=>el.textContent=(100*e[i]/sum).toFixed(1)+" %");
          q("[data-result]").textContent="Somme des probabilités : 100 %. Exemple fictif, pas une sortie de modèle.";
        };
        input.addEventListener("input",render); render();
      } else if (lab.dataset.j2 === "cosine") {
        const input = q("[data-range]");
        const render = () => {
          const angle=Number(input.value), rad=angle*Math.PI/180;
          const x=160+100*Math.cos(rad),y=140-100*Math.sin(rad);
          q("[data-value]").textContent=angle+"°";
          q("[data-vector]").setAttribute("d","M160 140L"+x+" "+y);
          q("[data-vector-label]").setAttribute("x",String(x));
          q("[data-vector-label]").setAttribute("y",String(y-7));
          q("[data-result]").textContent="cos("+angle+"°) = "+Math.cos(rad).toFixed(3);
        };
        input.addEventListener("input",render); render();
      } else if (lab.dataset.j2 === "chunks") {
        const size=q("[data-size]"), overlap=q("[data-overlap]"), view=q("[data-chunk-view]");
        const render=()=>{
          const s=Number(size.value); overlap.max=String(s-1);
          const o=Math.min(Number(overlap.value),s-1); overlap.value=String(o);
          q("[data-size-value]").textContent=String(s); q("[data-overlap-value]").textContent=String(o);
          view.replaceChildren(); let n=0;
          for(let start=0;start<12;start+=s-o){
            n++;const row=document.createElement("div");row.className="j2-chunk-row";
            const label=document.createElement("b");label.textContent="Chunk "+n;row.append(label);
            const end=Math.min(start+s,12);
            for(let i=0;i<12;i++){const c=document.createElement("span");c.textContent=String(i+1);if(i>=start&&i<end)c.className="active";if(i>=start&&i<Math.min(start+o,end)&&start>0)c.classList.add("overlap");row.append(c);}
            view.append(row);if(end===12)break;
          }
          q("[data-result]").textContent=n+" chunks · pas = "+(s-o)+" · unités fictives.";
        };
        size.addEventListener("input",render);overlap.addEventListener("input",render);render();
      }
    });
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
  if(typeof document$!=="undefined")document$.subscribe(init);
})();

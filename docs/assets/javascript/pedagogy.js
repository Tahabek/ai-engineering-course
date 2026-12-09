/* v0.4 — sans dépendance, sans collecte ni stockage de réponses */
(() => {
  'use strict';
  function init() {
    const article = document.querySelector('.md-content__inner');
    if (article && !article.querySelector('.ae-toolbar')) {
      const toolbar = document.createElement('div'); toolbar.className = 'ae-toolbar';
      const button = document.createElement('button'); button.type = 'button'; button.className = 'ae-projection-button';
      const sync = () => { const on = document.body.classList.contains('ae-projecting'); button.textContent = on ? 'Quitter le mode projection' : 'Mode projection'; button.setAttribute('aria-pressed', String(on)); };
      button.addEventListener('click', () => { document.body.classList.toggle('ae-projecting'); sync(); });
      toolbar.append(button); article.prepend(toolbar); sync();
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('ae-projecting')) { document.body.classList.remove('ae-projecting'); sync(); } });
    }
    document.querySelectorAll('form.ae-quiz').forEach(form => {
      if (form.dataset.ready) return; form.dataset.ready = '1';
      const feedback = form.querySelector('.ae-feedback');
      form.addEventListener('submit', event => {
        event.preventDefault(); const choice = form.querySelector('input[type=radio]:checked');
        if (!choice) { feedback.textContent = 'Choisissez une réponse.'; feedback.dataset.state = 'wrong'; return; }
        const correct = choice.dataset.correct === 'true'; feedback.dataset.state = correct ? 'correct' : 'wrong';
        feedback.textContent = (correct ? 'Bonne réponse ! ' : 'À revoir. ') + choice.dataset.explanation;
      });
      form.addEventListener('reset', () => { feedback.textContent = ''; delete feedback.dataset.state; });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  if (typeof document$ !== 'undefined') document$.subscribe(init);
})();

/* Part 00 — a tiny supervised group-mean model. No data leaves the browser. */
(() => {
  'use strict';
  function initAnatomy(){
    document.querySelectorAll('[data-anatomy-lab]').forEach(lab=>{
      if(lab.dataset.ready)return;
      lab.dataset.ready='1';
      const fields=Array.from(lab.querySelectorAll('[data-delay]'));
      const train=lab.querySelector('[data-train]'),predict=lab.querySelector('[data-predict]'),reset=lab.querySelector('[data-reset]'),incident=lab.querySelector('[data-incident]'),state=lab.querySelector('[data-model-state]'),explain=lab.querySelector('[data-explanation]'),result=lab.querySelector('[data-result]');
      const outputs={yes:lab.querySelector('[data-mean="yes"]'),no:lab.querySelector('[data-mean="no"]')};
      let model=null,dirty=false;
      const fmt=n=>n.toLocaleString('fr-FR',{maximumFractionDigits:2});
      const valid=()=>fields.every(f=>f.value!==''&&Number.isFinite(f.valueAsNumber)&&f.checkValidity());
      function sync(){train.disabled=!valid();predict.disabled=!model;reset.disabled=false;}
      fields.forEach(f=>f.addEventListener('input',()=>{
        if(model){dirty=true;state.textContent="Données modifiées : le modèle conserve son état précédent.";}
        explain.textContent=valid()?"Vous pouvez réentraîner le modèle.":"Saisissez des valeurs entières entre 0 et 180 minutes.";
        sync();
      }));
      train.addEventListener('click',()=>{
        if(!valid())return;
        const [a,b,c]=fields.map(f=>f.valueAsNumber);
        model={yes:(a+c)/2,no:b};dirty=false;
        outputs.yes.textContent=fmt(model.yes)+' min';outputs.no.textContent=fmt(model.no)+' min';
        state.textContent="Modèle entraîné sur trois observations.";
        result.textContent='—';explain.textContent="Les deux moyennes constituent l'état appris du modèle. Choisissez maintenant un nouveau train.";sync();
      });
      incident.addEventListener('change',()=>{result.textContent='—';});
      predict.addEventListener('click',()=>{
        if(!model)return;
        const yes=incident.value==='yes',value=model[incident.value];
        result.textContent=fmt(value);
        explain.textContent=(yes?"Le modèle utilise la moyenne historique du groupe avec incident.":"Le modèle utilise la moyenne historique du groupe sans incident.")+(dirty?" Les nouvelles données ne sont pas encore prises en compte : réentraînez pour les intégrer.":" Le retard réel du nouveau train reste inconnu.");
      });
      reset.addEventListener('click',()=>{
        fields.forEach((f,i)=>f.value=[25,2,18][i]);incident.value='yes';model=null;dirty=false;
        outputs.yes.textContent=outputs.no.textContent=result.textContent='—';
        state.textContent="En attente d'entraînement.";
        explain.textContent="Le modèle ne connaît pas encore le retard réel du nouveau train.";sync();
      });
      sync();
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',initAnatomy,{once:true});else initAnatomy();
  if(typeof document$!=='undefined')document$.subscribe(initAnatomy);
})();

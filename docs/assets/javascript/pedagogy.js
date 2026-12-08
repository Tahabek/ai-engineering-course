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

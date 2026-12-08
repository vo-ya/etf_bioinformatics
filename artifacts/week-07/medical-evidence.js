(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  let step = 1;
  const evidence = [...document.querySelectorAll('[data-evidence-step]')];
  function render() {
    evidence.forEach(part => { part.hidden = Number(part.dataset.evidenceStep) > step; });
    byId('back').disabled = step === 1;
    byId('next').disabled = step === 4;
    byId('stage').textContent = `Evidence ${step} of 4`;
    const old = byId('note-date').value === 'old';
    byId('symptom-date').textContent = old ? 'Six months earlier' : 'Today';
    byId('date-warning').textContent = old
      ? 'This note is old. It does not establish today’s symptoms.'
      : 'The symptoms are documented at the current visit.';
    byId('summary-symptoms').innerHTML = old
      ? '<strong>Current context:</strong> today’s symptoms are not supplied. Cough and fever were recorded six months earlier <a href="#N1">[N1]</a>. The laboratory result is current <a href="#L1">[L1]</a>.'
      : '<strong>Current context:</strong> cough and fever are documented today <a href="#N1">[N1]</a>. The white blood cell count is above the stated reference range <a href="#L1">[L1]</a>.';
    byId('summary-interpretation').textContent = old
      ? 'Interpretation: the image finding and current laboratory result require clinical correlation. Today’s symptom context is missing; the old note cannot establish current fever or cough.'
      : 'Interpretation: the combined evidence is compatible with pneumonia. The cause remains unconfirmed and alternative explanations require clinical review.';
  }
  byId('controls').hidden = false;
  byId('next').addEventListener('click', () => { step = Math.min(4, step + 1); render(); });
  byId('back').addEventListener('click', () => { step = Math.max(1, step - 1); render(); });
  byId('reset').addEventListener('click', () => { step = 1; byId('note-date').value = 'current'; render(); });
  byId('note-date').addEventListener('change', render);
  render();
})();

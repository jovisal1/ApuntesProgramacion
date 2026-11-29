(() => {
  'use strict';
  const ca = document.body.dataset.lang === 'ca';
  const traces = {
    estado: [
      [ca ? 'Dos creacions, dos objectes a zero.' : 'Dos creaciones, dos objetos a cero.', 'primero → A: velocidad = 0\nsegundo → B: velocidad = 0'],
      [ca ? 'primero rep un increment de 20.' : 'primero recibe un incremento de 20.', 'primero → A: velocidad = 20\nsegundo → B: velocidad = 0'],
      [ca ? 'La segona crida suma 10 als 20 anteriors.' : 'La segunda llamada suma 10 a los 20 anteriores.', 'primero → A: velocidad = 30\nsegundo → B: velocidad = 0'],
      [ca ? 'Les consultes no modifiquen els objectes.' : 'Las consultas no modifican los objetos.', 'primero.getVelocidad() → 30\nsegundo.getVelocidad() → 0']
    ],
    alias: [
      [ca ? 'Comencem amb A a zero; es copia la referència.' : 'Empezamos con A a cero; se copia la referencia.', 'primero → A: velocidad = 0\nalias → A'],
      [ca ? 'Accelerar amb alias modifica A.' : 'Acelerar con alias modifica A.', 'primero → A: velocidad = 20\nalias → A'],
      [ca ? 'new crea B; només es reassigna alias.' : 'new crea B; solo se reasigna alias.', 'primero → A: velocidad = 20\nalias → B: velocidad = 0'],
      [ca ? 'La crida final modifica B.' : 'La llamada final modifica B.', 'primero → A: velocidad = 20\nalias → B: velocidad = 5']
    ]
  };
  document.querySelectorAll('[data-poo-trace]').forEach(panel => {
    const key = panel.dataset.pooTrace;
    const steps = traces[key];
    const output = document.querySelector(`[data-poo-state="${key}"]`);
    const back = panel.querySelector('[data-back]');
    const forward = panel.querySelector('[data-forward]');
    let index = 0;
    const render = () => {
      output.textContent = steps[index][1];
      panel.querySelector('[data-step]').textContent = `${index + 1} / ${steps.length}. ${steps[index][0]}`;
      back.disabled = index === 0;
      forward.disabled = index === steps.length - 1;
    };
    back.addEventListener('click', () => { index = Math.max(0, index - 1); render(); });
    forward.addEventListener('click', () => { index = Math.min(steps.length - 1, index + 1); render(); });
    panel.querySelector('[data-reset]').addEventListener('click', () => { index = 0; render(); });
    render();
  });
})();

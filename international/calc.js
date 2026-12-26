const panel = document.querySelector('[data-currency]');
panel.hidden = false;
const fields = [...panel.querySelectorAll('input')];
const format = new Intl.NumberFormat(document.documentElement.lang, {
  style: 'currency', currency: panel.dataset.currency
});
panel.addEventListener('input', () => {
  const values = fields.map(field => Math.round(field.valueAsNumber * 100));
  panel.querySelector('output').textContent = fields.every(field => field.validity.valid)
    ? format.format((values[1] - values[0]) / 100) : '—';
});

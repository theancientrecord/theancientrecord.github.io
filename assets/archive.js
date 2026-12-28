(() => {
  const form = document.querySelector('#filter');
  if (!form) return;
  const search = form.elements.search, platform = form.elements.platform;
  const records = [...document.querySelectorAll('[data-record]')];
  const count = document.querySelector('#result-count'), empty = document.querySelector('#empty');
  const normalize = str => str.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
  const update = () => {
    const terms = normalize(search.value).split(/\s+/).filter(Boolean);
    let visible = 0;
    records.forEach(el => {
      const content = normalize(el.textContent + ' ' + el.dataset.search);
      const matches = (platform.value === 'all' || el.dataset.platform === platform.value) && terms.every(term => content.includes(term));
      el.hidden = !matches; if (matches) visible++;
    });
    count.textContent = visible + (visible === 1 ? ' record' : ' records');
    empty.hidden = visible !== 0;
  };
  form.addEventListener('submit', e => {e.preventDefault();update()});
  search.addEventListener('input', update);
  platform.addEventListener('change', update);
  document.querySelector('#clear').addEventListener('click', () => {form.reset();update();search.focus()});
  update();
})();

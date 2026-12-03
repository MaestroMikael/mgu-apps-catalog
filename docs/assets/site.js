const state = {q: '', cat: 'all'};
function apply(){
  const q = state.q.toLowerCase();
  document.querySelectorAll('[data-app]').forEach(el => {
    const okCat = state.cat === 'all' || el.dataset.cat === state.cat;
    const okQ = !q || el.dataset.search.includes(q);
    el.style.display = (okCat && okQ) ? '' : 'none';
  });
  const visible = [...document.querySelectorAll('[data-app]')].filter(el => el.style.display !== 'none').length;
  const out = document.getElementById('shown');
  if (out) out.textContent = visible;
}
document.addEventListener('DOMContentLoaded', () => {
  const search = document.getElementById('q');
  if (search) search.addEventListener('input', e => { state.q = e.target.value; apply(); });
  document.querySelectorAll('.chip').forEach(chip => chip.addEventListener('click', () => {
    document.querySelectorAll('.chip').forEach(c => c.classList.remove('on'));
    chip.classList.add('on');
    state.cat = chip.dataset.cat;
    apply();
  }));
  const copy = document.getElementById('copy');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.url); copy.textContent = 'скопировано'; }
    catch (e) { copy.textContent = 'не вышло — скопируйте вручную'; }
  });
});

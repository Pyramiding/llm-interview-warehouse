import {applyStoredTheme} from './hub.mjs?v=__SITE_VERSION__';

applyStoredTheme();
const controls = document.querySelector('search');
const form = controls.querySelector('form');
const query = form.elements.q;
const order = form.elements.sort;
const direction = form.elements.direction;
const projects = document.querySelector('#projects');
const status = document.querySelector('[role="status"]');
const entries = Array.from(projects.children, node => ({
  node,
  text: node.querySelector('.project').textContent.toLowerCase(),
}));
const params = new URLSearchParams(location.search);
direction.value = params.get('direction') || '';
order.value = params.get('sort') || 'stars';
if (!order.value) order.value = 'stars';
query.value = (params.get('q') || '').slice(0, 100);

let previousOrder = 'stars';
function update() {
  const key = order.value;
  const terms = query.value.trim().toLowerCase().split(/\s+/u);
  if (key !== previousOrder) {
    const sorted = entries.slice().sort((a, b) =>
      Number(b.node.dataset[key] ?? -1) - Number(a.node.dataset[key] ?? -1));
    for (const {node} of sorted) {
      if (projects.moveBefore) projects.moveBefore(node, null);
      else projects.append(node);
    }
    previousOrder = key;
  }
  let count = 0;
  for (const {node, text} of entries) {
    node.hidden = (direction.value && node.dataset.direction !== direction.value) ||
      !Object.hasOwn(node.dataset, key) || !terms.every(term => text.includes(term));
    if (!node.hidden) count++;
  }
  const label = order.selectedOptions[0].textContent;
  status.textContent = count ? count + ' 个项目 · ' + label : '没有匹配的上榜项目，试试换一个周期或重置。';
  const url = new URL(location.href);
  url.search = '';
  if (direction.value) url.searchParams.set('direction', direction.value);
  if (key !== 'stars') url.searchParams.set('sort', key);
  if (query.value.trim()) url.searchParams.set('q', query.value.trim());
  history.replaceState(null, '', url);
}

form.addEventListener('input', event => { if (!event.isComposing) update(); });
query.addEventListener('compositionend', update);
form.addEventListener('submit', event => { event.preventDefault(); update(); });
form.addEventListener('reset', () => requestAnimationFrame(update));
update();
controls.hidden = false;

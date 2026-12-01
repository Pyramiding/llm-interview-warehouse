import {applyStoredTheme, revealHubResult} from './hub.mjs?v=__SITE_VERSION__';

const $ = selector => document.querySelector(selector);
const data = JSON.parse($('#career-data').textContent);
const params = new URLSearchParams(location.search);
const form = $('#career-filter');
const status = $('#career-status');
const results = $('#career-results');
const repo = document.body.dataset.repo;
const modes = {full: '整套练习', campus: '校招版', experienced: '社招版'};
const campusStates = {open: '在公开网申窗口内', check: '网申待确认', closed: '已过所列截止日期'};
const labels = {
  mock: ['模拟面试与评分', 'mock-interviews', '按岗位方向选一轮模拟题。先口头作答，再展开追问与评分点。自评保存在本机浏览器。'],
  benchmarks: ['技术选型与实测', 'benchmarks', '三组本机 CPU 对照，统一输入与统计口径。样本均由脚本独立生成。'],
  campus: ['27 届校招与招聘趋势', 'campus-2027', '官方入口带核验日期。归档表统计仓库收录变化，招聘窗口以官网为准。'],
  portfolio: ['项目作品集与面试复盘', 'portfolio', '三个可重跑的合成项目，附交付材料、坏例、部署与成本复盘。'],
  competitions: ['算法竞赛清单', 'competitions', '按赛事平台、方向或年份找历届赛题。评测指标能核对时单列，参赛时间和数据条款以原始页面为准。'],
};
const requested = params.get('module');
const module = Object.hasOwn(labels, requested) ? requested : 'mock';

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function link(text, href) {
  const node = element('a', text);
  node.href = href;
  return node;
}

function items(values, kind = 'ul') {
  const group = element(kind);
  for (const value of values) {
    const row = element('li');
    row.append(value);
    group.append(row);
  }
  return group;
}

function card(title, ...content) {
  const section = element('article', undefined, 'technology-card career-card');
  section.append(element('h3', title), ...content);
  return section;
}

function details(title, ...content) {
  const section = element('details', undefined, 'prep-disclosure');
  section.append(element('summary', title), ...content);
  return section;
}

function definition(rows) {
  const dl = element('dl', undefined, 'technology-details');
  for (const [label, value] of rows) {
    const content = element('dd');
    content.append(value);
    const row = element('div');
    row.append(element('dt', label), content);
    dl.append(row);
  }
  return dl;
}

function command(text) {
  const pre = element('pre', undefined, 'career-command');
  pre.append(element('code', text));
  return pre;
}

function picker(name, label, options, fallback = '') {
  const row = element('div', undefined, 'filter-field');
  const caption = element('label', label);
  const select = element('select');
  select.id = 'career-' + name;
  select.name = name;
  caption.htmlFor = select.id;
  for (const [value, title] of options) select.add(new Option(title, value));
  const value = params.get(name);
  select.value = options.some(([key]) => key === value) ? value : fallback;
  row.append(caption, select);
  form.append(row);
  return select;
}

function recordNav(rows, current, label) {
  const nav = element('nav', undefined, 'career-records');
  nav.setAttribute('aria-label', label);
  for (const row of rows) {
    const item = link(row.title, '?' + new URLSearchParams({module, record: row.id}));
    item.className = 'topic-link';
    if (row.id === current.id) item.setAttribute('aria-current', 'page');
    nav.append(item);
  }
  return nav;
}

function dataTable(caption, columns, rows, id) {
  const wrapper = element('div', undefined, 'technology-table-wrap');
  wrapper.tabIndex = 0;
  wrapper.setAttribute('role', 'region');
  wrapper.setAttribute('aria-labelledby', id);
  const table = element('table', undefined, 'technology-table');
  table.createCaption().textContent = caption;
  table.caption.id = id;
  const head = table.createTHead().insertRow();
  for (const column of columns) {
    const cell = element('th', column);
    cell.scope = 'col';
    head.append(cell);
  }
  const body = table.createTBody();
  for (const values of rows) {
    const row = body.insertRow();
    const first = element('th');
    first.scope = 'row';
    first.append(values[0]);
    row.append(first);
    for (const value of values.slice(1)) row.insertCell().append(value);
  }
  wrapper.append(table);
  return wrapper;
}

function scoreStore(key) {
  try {
    const stored = JSON.parse(localStorage.getItem(key) || '[]');
    return new Set(Array.isArray(stored) ? stored : []);
  } catch {
    return new Set();
  }
}

function renderMock() {
  const selection = new FormData(form);
  const round = data.mocks.find(row => row.direction === selection.get('direction')) || data.mocks[0];
  const mode = selection.get('mode') || 'full';
  const questions = round.questions.map((question, index) => ({question, index})).filter(({index}) =>
    (mode !== 'campus' || index < 2) && (mode !== 'experienced' || index > 0));
  const storageKey = 'llm-interview-warehouse:mock:v1:' + round.id + ':' + mode;
  const stored = scoreStore(storageKey);
  const controls = [];
  const cards = [];
  for (const {question, index} of questions) {
    const checkboxGroup = element('fieldset', undefined, 'career-rubric');
    checkboxGroup.append(element('legend', '本题评分点'));
    question.criteria.forEach((criterion, position) => {
      const key = index + '-' + position;
      const row = element('div', undefined, 'career-check');
      const checkbox = element('input');
      checkbox.type = 'checkbox';
      checkbox.id = 'criterion-' + key;
      checkbox.checked = stored.has(key);
      const label = element('label', criterion);
      label.htmlFor = checkbox.id;
      controls.push({checkbox, key, criterion, title: question.title});
      row.append(checkbox, label);
      checkboxGroup.append(row);
    });
    const disclosure = details('展开追问与评分点', element('h4', '追问'), items(question.followups, 'ol'), checkboxGroup);
    cards.push(card(question.title, element('p', question.prompt), disclosure));
  }
  const output = element('output', undefined, 'career-score');
  output.id = 'career-score';
  const missed = element('div');
  const clear = element('button', '清空本轮自评', 'secondary-button');
  clear.type = 'button';
  function refreshScore(persist) {
    const answered = controls.filter(row => row.checkbox.checked);
    output.textContent = '自评 ' + answered.length + ' / ' + controls.length + ' 分';
    const pending = controls.filter(row => !row.checkbox.checked)
      .map(row => row.title + ' · ' + row.criterion);
    missed.replaceChildren(pending.length ? items(pending) : element('p', '本轮评分点已全部勾选。'));
    if (persist) {
      try { localStorage.setItem(storageKey, JSON.stringify(answered.map(row => row.key))); } catch { /* Session scoring remains usable. */ }
    }
  }
  for (const {checkbox} of controls) checkbox.addEventListener('change', () => refreshScore(true));
  clear.addEventListener('click', () => {
    for (const {checkbox} of controls) checkbox.checked = false;
    refreshScore(true);
  });
  const grading = card('本轮自评', output, element('p', '每个可核对的要点 1 分。校招版练基础和项目，社招版练项目和系统设计。'),
    details('查看未勾选要点', missed), clear);
  const minutes = mode === 'full' ? round.minutes : Math.round(round.minutes * 2 / 3);
  status.textContent = data.directions[round.direction] + ' · ' + modes[mode] + ' · ' + questions.length + ' 题 · 建议 ' + minutes + ' 分钟';
  results.replaceChildren(...cards, grading);
  refreshScore(false);
}

function renderBenchmarks() {
  const current = data.benchmarks.find(row => row.id === params.get('record')) || data.benchmarks[0];
  status.textContent = data.benchmarks.length + ' 项 CPU 实测';
  const table = dataTable(current.title + ' · 实测结果', current.columns, current.rows, 'career-benchmark-table');
  const sourceLinks = current.refs.map(ref => link(ref.title, ref.url));
  sourceLinks.push(link('查看基准脚本', repo + '/blob/main/tools/benchmarks/career.py'));
  results.replaceChildren(recordNav(data.benchmarks, current, '实测对照'), card(current.title,
    element('p', current.question),
    definition([['环境', current.environment], ['样本', current.data], ['对照方法', current.method]]),
    table,
    definition([['观察结果', current.finding], ['适用边界', current.limits], ['重跑命令', command(current.command)]]),
    items(sourceLinks)));
}

function breakdown(values) {
  const counts = new Map();
  for (const value of values) counts.set(value, (counts.get(value) || 0) + 1);
  return [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'zh-CN'))
    .map(([label, count]) => label + ' ' + count + ' 条').join(' · ');
}

function renderCampus() {
  const selection = new FormData(form);
  const company = selection.get('company');
  const state = selection.get('state');
  const rows = data.campus.entries.filter(row => (!company || row.company === company) && (!state || row.status === state));
  const historyRows = data.history.map(row => [
    link(row.date, repo + '/blob/' + row.commit + '/data/jobs.json'), String(row.total),
    String(row.status.apply_link), String(row.status.needs_check), String(row.status.closed),
    row.added === null ? '首期' : '+' + row.added + ' / −' + row.removed,
  ]);
  const recent = data.history.at(-1).date;
  const jobs = data.campus.jobs;
  const distribution = details('查看归档的公司、方向和城市分布',
    definition([
      ['公司', breakdown(jobs.map(job => job.company_key))],
      ['方向', breakdown(jobs.map(job => data.directions[job.direction]))],
      ['城市', breakdown(jobs.flatMap(job => job.cities.length ? job.cities : ['城市未说明']))],
      ['口径', '均为校招记录。同一岗位有多个城市时，在每个城市各计一次。'],
    ]));
  const archived = details('查看归档中的 ' + jobs.length + ' 条官网 JD', items(jobs.map(job =>
    link(job.company + ' · ' + job.title + ' · 核验 ' + job.accessed,
      './?' + new URLSearchParams({view: 'jobs', record: job.id}) + '#library'))));
  const history = card('站内收录变化',
    element('p', '同口径筛选两个已发布快照。仅统计官网详情曾打开、招聘类型为校招、标题明确写 2027 届的岗位。新增和移出按岗位 URL 计算。'),
    dataTable('历史归档 · 北京时间', ['归档日期', '收录岗位', '标有投递入口', '待确认', '已结束', '新增 / 移出'],
      historyRows, 'career-campus-table'),
    element('p', '最近可比较的 JD 快照为 ' + recent + '。官网入口的本轮核验时间另见下方。'),
    distribution, archived);
  const notes = element('section', undefined, 'career-campus');
  notes.append(element('h3', '官方招聘入口'));
  if (!rows.length) notes.append(element('p', '当前筛选没有匹配的官方入口。', 'technology-empty'));
  for (const item of rows) {
    const meta = element('p', undefined, 'technology-meta');
    meta.append(element('span', item.company), element('span', item.stage), element('span', campusStates[item.status]));
    const evidence = [['公开页面信息', item.observed]];
    if (item.due) evidence.push(['所列截止时间', item.due]);
    const portal = element('article', undefined, 'technology-card career-card');
    portal.append(element('h4', item.title), meta, element('p', item.summary),
      definition(evidence), link(item.source.title, item.source.url));
    notes.append(portal);
  }
  status.textContent = data.campus.checked + ' 核验 · ' + rows.length + ' 个匹配入口 / 共 ' + data.campus.entries.length + ' 个';
  results.replaceChildren(history, notes);
}

function renderPortfolio() {
  const project = data.projects.find(row => row.id === params.get('record')) || data.projects[0];
  const findings = [element('p', project.observed),
    link('查看项目脚本', repo + '/blob/main/' + project.script)];
  if (project.id === 'product-search') findings.push(' · ', link('查看完整检索实测', '?module=benchmarks&record=lexical-retrieval'));
  const layout = element('div', undefined, 'career-portfolio');
  layout.append(
    card(project.title, element('p', project.area, 'technology-meta'), element('p', project.brief),
      definition([['数据', project.data], ['架构', project.architecture], ['基线', project.baseline]])),
    card('验收与坏例', element('h4', '验收清单'), items(project.acceptance, 'ol'),
      element('h4', '常见坏例'), items(project.failures)),
    card('实测与重跑', ...findings, command(project.command)),
    card('部署与成本', definition([['部署与回退', project.deployment], ['成本估算', project.cost]])),
    card('作品材料与面试复盘', element('h4', '交付材料'), items(project.material),
      details('查看面试追问', items(project.review, 'ol')),
      items(project.links.map(item => link(item.title, repo + '/blob/main/' + item.path)))));
  status.textContent = data.projects.length + ' 个项目 · 独立合成样例';
  results.replaceChildren(recordNav(data.projects, project, '项目目录'), layout);
}

function normalizeContest(text) {
  return text.normalize('NFKC').toLowerCase();
}

function setupContests() {
  const {entries, series, directions} = data.competitions;
  const lookup = element('div', undefined, 'filter-field');
  const label = element('label', '搜赛题');
  label.htmlFor = 'career-q';
  const input = element('input');
  input.type = 'search';
  input.id = label.htmlFor;
  input.name = 'q';
  input.placeholder = '如 KDD、RAG、点击率';
  input.maxLength = 120;
  input.value = params.get('q') || '';
  lookup.append(label, input);
  form.append(lookup);
  const seriesKeys = new Set(entries.flatMap(row => [row.series, ...(row.also_series || [])]));
  const used = new Set(entries.map(row => row.direction));
  const years = [...new Set(entries.map(row => row.year))].map(year => [String(year), String(year)]);
  picker('series', '赛事平台', [['', '全部平台'], ...Object.entries(series).filter(([key]) => seriesKeys.has(key))]);
  picker('direction', '技术方向', [['', '全部方向'], ...Object.entries(directions).filter(([key]) => used.has(key))]);
  picker('year', '年份', [['', '全部年份'], ...years]);
}

function renderContests(requestedPage = 1) {
  const {entries, series, directions} = data.competitions;
  const selected = new URLSearchParams(new FormData(form));
  const event = selected.get('series');
  const direction = selected.get('direction');
  const year = selected.get('year');
  const words = normalizeContest(selected.get('q') || '').trim().split(/\s+/).filter(Boolean);
  const matches = entries.filter(row => {
    const groups = [row.series, ...(row.also_series || [])];
    if (event && !groups.includes(event)) return false;
    if (direction && row.direction !== direction) return false;
    if (year && String(row.year) !== year) return false;
    const searchable = normalizeContest([row.title, row.task, row.metric, directions[row.direction],
      ...groups.map(group => series[group])].join(' '));
    return words.every(word => searchable.includes(word));
  });

  const pageSize = 15;
  const pages = Math.max(1, Math.ceil(matches.length / pageSize));
  const current = Math.min(requestedPage, pages);
  const offset = (current - 1) * pageSize;
  status.textContent = matches.length === entries.length
    ? '共 ' + entries.length + ' 条赛事或赛题'
    : matches.length + ' 条匹配 / 全部 ' + entries.length + ' 条';
  if (!matches.length) {
    results.replaceChildren(element('p', '没有符合条件的赛题。试试换关键词或放宽筛选。', 'technology-empty'));
    return;
  }

  const table = dataTable('第 ' + (offset + 1) + '–' + Math.min(offset + pageSize, matches.length) + ' 条',
    ['赛事或赛题（原始链接）', '年份', '系列', '方向', '任务', '评测'],
    matches.slice(offset, offset + pageSize).map(row => [
      link(row.title, row.source.url),
      String(row.year), [row.series, ...(row.also_series || [])].map(key => series[key]).join(' · '),
      directions[row.direction], row.task, row.metric || '见赛题页',
    ]), 'career-contest-table');
  table.classList.add('contest-results');
  results.replaceChildren(table);
  if (pages === 1) return;

  const navigation = element('nav', undefined, 'technology-pagination contest-pages');
  navigation.setAttribute('aria-label', '竞赛分页');
  const pageLink = (title, page) => {
    const next = new URLSearchParams({module, page: String(page)});
    for (const [key, value] of selected) if (value.trim()) next.set(key, value.trim());
    return link(title, '?' + next + '#career-heading');
  };
  if (current > 1) navigation.append(pageLink('上一页', current - 1));
  navigation.append(element('span', '第 ' + current + ' / ' + pages + ' 页'));
  if (current < pages) navigation.append(pageLink('下一页', current + 1));
  results.append(navigation);
}

if (module === 'mock') {
  picker('direction', '岗位方向', Object.entries(data.directions), 'infra');
  picker('mode', '练习版本', Object.entries(modes), 'full');
}
if (module === 'campus') {
  const companies = [...new Set(data.campus.entries.map(row => row.company))].sort((a, b) => a.localeCompare(b, 'zh-CN'));
  picker('company', '公司', [['', '所有公司'], ...companies.map(company => [company, company])]);
  picker('state', '网申状态', [['', '所有状态'], ...Object.entries(campusStates)]);
}
if (module === 'competitions') setupContests();
const render = {
  mock: renderMock, benchmarks: renderBenchmarks, campus: renderCampus,
  portfolio: renderPortfolio, competitions: renderContests,
}[module];
if (form.childElementCount) form.closest('search').hidden = false;
function applyFilters() {
  const next = new URLSearchParams({module});
  for (const [key, value] of new FormData(form)) if (value.trim()) next.set(key, value.trim());
  history.replaceState(null, '', '?' + next + location.hash);
  render();
}
form.addEventListener('submit', event => {
  event.preventDefault();
  if (module === 'competitions') applyFilters();
});
form.addEventListener('change', applyFilters);
if (module === 'competitions') form.addEventListener('input', event => {
  if (event.target.name === 'q') applyFilters();
});
const totals = {
  mock: data.mocks.length + ' 套题',
  benchmarks: data.benchmarks.length + ' 项 CPU 实测',
  campus: data.campus.entries.length + ' 个官方入口',
  portfolio: data.projects.length + ' 个项目',
  competitions: data.competitions.entries.length + ' 条赛事或赛题',
};
for (const nav of document.querySelectorAll('.career-modules a')) {
  nav.querySelector('.technology-count').textContent = totals[nav.dataset.module];
  if (nav.dataset.module === module) nav.setAttribute('aria-current', 'page');
}
const [title, filename, description] = labels[module];
document.title = title + ' · 大模型面经仓库';
$('#career-heading').textContent = title;
$('#career-description').textContent = description;
$('#career-github').href = repo + '/blob/main/docs/career/' + filename + '.md';
applyStoredTheme();
render(Math.max(1, Number.parseInt(params.get('page'), 10) || 1));
const detailRecords = module === 'benchmarks' ? data.benchmarks : module === 'portfolio' ? data.projects : [];
if (detailRecords.some(row => row.id === params.get('record'))) revealHubResult(results);

import {applyStoredTheme, revealHubResult} from './hub.mjs?v=__SITE_VERSION__';

const data = JSON.parse(document.querySelector('#preparation-data').textContent);
const form = document.querySelector('#preparation-filter');
const content = document.querySelector('#preparation-content');
const status = document.querySelector('#preparation-status');
const controls = {direction: form.direction, stage: form.stage, company: form.company, job: form.job};
const repo = document.body.dataset.repo;
const query = new URLSearchParams(location.search);
const jobsById = new Map(data.jobs.map(job => [job.id, job]));
const number = new Intl.NumberFormat('zh-CN');

function node(tag, text, className) {
  const item = document.createElement(tag);
  if (text !== undefined) item.textContent = text;
  if (className) item.className = className;
  return item;
}

function link(text, href) {
  const item = node('a', text);
  item.href = href;
  return item;
}

function href(path, params, hash = '') {
  return path + '?' + new URLSearchParams(params) + hash;
}

function techLink(title, module, record) {
  return link(title, href('./technology.html', {module, record}));
}

function list(items, tag = 'ul') {
  const group = node(tag);
  for (const value of items) {
    const row = node('li');
    row.append(value);
    group.append(row);
  }
  return group;
}

function card(title, ...children) {
  const section = node('section', undefined, 'technology-card prep-card');
  section.append(node('h3', title), ...children);
  return section;
}

function stageFor(job) {
  if (job.type === '社招') return 'experienced';
  if (job.type === '校招' || job.type === '实习') return 'campus';
  return '';
}

function options(control, items, value, placeholder = '') {
  control.replaceChildren();
  if (placeholder) control.add(new Option(placeholder, ''));
  for (const [key, name] of items) control.add(new Option(name, key));
  if (items.some(([key]) => key === value)) control.value = value;
}

function updateSelections(company = controls.company.value, jobId = controls.job.value) {
  const direction = controls.direction.value;
  const stage = controls.stage.value;
  const jobs = data.jobs.filter(job => job.direction === direction
    && (stageFor(job) === stage || (!stageFor(job) && job.id === jobId)));

  const companies = [...new Set(jobs.map(job => job.company))].map(key => [key, data.companies[key]]);
  companies.sort((a, b) => a[1].localeCompare(b[1], 'zh-CN'));
  options(controls.company, companies, company, '所有公司');
  const matches = jobs.filter(job => !controls.company.value || controls.company.value === job.company);
  const sorted = [...matches].sort((a, b) => Number(b.status === 'apply_link') - Number(a.status === 'apply_link'));
  options(controls.job, sorted.map(job => [job.id, data.companies[job.company] + ' · ' + job.title]),
    jobId, '先看方向路线');
  return matches;
}

function skillCard(job, matches, scopeFilters) {
  const counts = new Map();
  for (const candidate of matches) {
    for (const skill of candidate.skills) counts.set(skill, (counts.get(skill) || 0) + 1);
  }
  const ranked = [...counts].sort((a, b) => b[1] - a[1] || data.skills[a[0]].localeCompare(data.skills[b[0]], 'zh-CN'));
  const skills = job ? job.skills : ranked.slice(0, 8).map(([key]) => key);
  const explanation = job ? '从所选 JD 的公开文本提取技能提及。点击技能可以查看相关岗位示例。'
    : '按当前方向、阶段和公司匹配到的 JD 统计，列出提及次数较多的技能。';
  const section = card(job ? '这条 JD 提到的技能' : '同类 JD 常见技能', node('p', explanation));
  if (job) {
    const jobLink = link('查看所选 JD', href('./', {view: 'jobs', record: job.id}, '#library'));
    jobLink.className = 'topic-link';
    section.append(jobLink);
  }
  if (!skills.length) {
    section.append(node('p', job ? '该 JD 的公开文本暂无可匹配技能。' : '当前筛选没有可统计的技能。'));
    return section;
  }
  const graph = {module: 'skills', direction: scopeFilters.direction};
  if (scopeFilters.company) graph.company = scopeFilters.company;
  if (job && stageFor(job)) graph.job_type = job.type;
  const items = skills.map(key => {
    const skill = data.skills[key];
    const label = job ? skill : skill + ' · ' + number.format(counts.get(key)) + ' 条 JD';
    return link(label, href('./technology.html', {...graph, q: skill}));
  });
  const group = list(items);
  group.className = 'technology-links';
  section.append(group);
  return section;
}

function interviewCard(route, company) {
  const sameCompany = row => Boolean(company && row.companies.includes(company));
  const ordered = [...route.interviews].sort((a, b) => Number(b.primary) - Number(a.primary)
    || Number(sameCompany(b)) - Number(sameCompany(a)) || b.overlap - a.overlap || b.date.localeCompare(a.date));
  const section = card('同方向面经',
    node('p', company ? '优先匹配核心技术主题，相关记录中尽量展示同公司的公开面经。' : '按技术主题匹配已读取正文的公开面经。'));
  const open = ordered.slice(0, 4).map(row => {
    const label = row.title + (sameCompany(row) ? '（同公司）' : '');
    return link(label, href('./', {view: 'interviews', record: row.id}, '#library'));
  });
  if (open.length) section.append(list(open));
  else section.append(node('p', '这个方向暂无可直接关联的公开面经。'));
  return section;
}

function drillCard(drill) {
  const detail = node('details', undefined, 'prep-disclosure');
  detail.append(node('summary', '查看追问与自评要点'));
  detail.append(node('h4', '追问'), list(drill.followups, 'ol'), node('h4', '自评要点'), list(drill.rubric));
  return card('模拟面试', node('p', drill.prompt), detail);
}

function render(matches) {
  const selected = Object.fromEntries(new FormData(form));
  const route = data.routes[selected.direction];
  const job = jobsById.get(selected.job);
  const directionLabel = data.directions[selected.direction];
  const stageLabel = data.stages[selected.stage];
  const heading = node('div', undefined, 'technology-heading prep-heading');
  heading.append(node('h2', directionLabel + ' · ' + stageLabel), node('p', route.goal));
  if (job) heading.append(node('p', '所选 JD · ' + data.companies[job.company] + ' · ' + job.title, 'prep-job-caption'));
  const mock = link('按方向练模拟面试',
    href('./career.html', {module: 'mock', direction: selected.direction, mode: selected.stage}, '#career-heading'));
  mock.className = 'topic-link prep-mock-link';
  heading.append(mock);
  const grid = node('div', undefined, 'prep-grid');
  grid.append(
    card('准备清单', list(route[selected.stage], 'ol')),
    skillCard(job, matches, selected),
    interviewCard(route, selected.company),
    card('技术案例', list(route.cases.map(row => techLink(row.title, 'cases', row.id)))),
    card('动手实验', list(route.labs.map(row => {
      const rowContent = node('span');
      rowContent.append(techLink(row.title, 'labs', row.id));
      const state = data.run_status[row.id];
      if (state) {
        const log = techLink(data.run_labels[state], 'repro', row.id);
        log.className = 'prep-run-link';
        rowContent.append(' · ', log);
      }
      return rowContent;
    }))),
    card('专题练习', list(route.practice.map(topic => link(topic.name, repo + '/blob/main/' + topic.path)))),
    drillCard(route.drill),
  );
  content.replaceChildren(heading, grid);
  status.textContent = directionLabel + ' · ' + stageLabel + ' · ' + number.format(matches.length)
    + ' 条相关 JD' + (job ? ' · 已选具体岗位' : '');
}

const requestedJob = jobsById.get(query.get('job'));
const requestedDirection = requestedJob?.direction || query.get('direction');
const requestedStage = (requestedJob && stageFor(requestedJob)) || query.get('stage');
options(controls.direction, Object.entries(data.directions),
  Object.hasOwn(data.routes, requestedDirection) ? requestedDirection : 'infra');
options(controls.stage, Object.entries(data.stages), requestedStage);
form.addEventListener('submit', event => event.preventDefault());
form.addEventListener('change', () => {
  const matches = updateSelections();
  const selected = [...new FormData(form)].filter(([, value]) => value);
  history.replaceState(null, '', '?' + new URLSearchParams(selected) + location.hash);
  render(matches);
});
applyStoredTheme();
form.closest('search').hidden = false;
render(updateSelections(requestedJob?.company || query.get('company'), requestedJob?.id));
if (requestedJob && controls.job.value === requestedJob.id) revealHubResult(content);

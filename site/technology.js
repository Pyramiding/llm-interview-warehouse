import {applyStoredTheme, revealHubResult} from './hub.mjs?v=__SITE_VERSION__';

const $ = selector => document.querySelector(selector);
const data = JSON.parse($('#technology-data').textContent);
const params = new URLSearchParams(location.search);
const requested = params.get('module');
const module = Object.hasOwn(data.modules, requested) ? requested : 'teams';
const teamMap = new Map(data.teams.map(team => [team.id, team]));
const companyEntries = [...new Set(data.teams.map(team => team.company))].map(company => [company, company]);
const repo = document.body.dataset.repo;
const form = $('.technology-filter');
const results = $('#technology-results');
const heading = $('#technology-heading');
const status = $('#technology-status');
const pagination = $('#technology-pagination');
const number = new Intl.NumberFormat('zh-CN');
const percent = new Intl.NumberFormat('zh-CN', {style: 'percent', maximumFractionDigits: 1});
const pageSize = module === 'teams' ? 15 : 8;
const recordSection = module === 'repro' ? 'labs' : module;
let recordId = params.get('record') || '';
const page = Math.max(1, Number.parseInt(params.get('page'), 10) || 1);

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function anchor(label, href) {
  const link = element('a', label);
  link.href = href;
  return link;
}

function libraryLink(label, view, filters) {
  return anchor(label, './?' + new URLSearchParams({view, ...filters}) + '#library');
}

function moduleLink(moduleId, record) {
  return '?' + new URLSearchParams({module: moduleId, record});
}

function configureField(key, entries, placeholder) {
  const select = form.elements.namedItem(key);
  select.replaceChildren(new Option(placeholder, ''));
  for (const [value, label] of entries.sort((a, b) => a[1].localeCompare(b[1], 'zh-CN'))) {
    select.add(new Option(label, value));
  }
  const value = params.get(key);
  if (entries.some(([option]) => option === value)) select.value = value;
  select.parentElement.hidden = false;
}

function filters() {
  const entries = [...new FormData(form)].filter(([key, value]) =>
    value.trim() && !form.elements.namedItem(key).parentElement.hidden);
  return new URLSearchParams(entries.map(([key, value]) => [key, value.trim()]));
}

function query(filters, pageNumber = 1) {
  const url = new URLSearchParams({module});
  for (const [key, value] of filters) url.set(key, value);
  if (recordId) url.set('record', recordId);
  if (pageNumber > 1) url.set('page', String(pageNumber));
  return '?' + url;
}

function normalize(text) {
  return text.normalize('NFKC').toLocaleLowerCase('zh-CN');
}

function matches(tokens, text) {
  const haystack = normalize(text);
  return tokens.every(token => haystack.includes(token));
}

function linksList(links, label = '') {
  const list = element('ul', undefined, label ? 'technology-sources' : 'technology-links');
  if (label) list.setAttribute('aria-label', label);
  for (const link of links) {
    const item = element('li');
    item.append(link);
    list.append(item);
  }
  return list;
}

function sourceList(refs) {
  return linksList(refs.map(ref => anchor(ref.title, ref.url)), '资料出处');
}

function detailList(entries) {
  const list = element('dl', undefined, 'technology-details');
  for (const [label, description] of entries) {
    const item = element('div');
    const descriptionNode = element('dd');
    descriptionNode.append(description);
    item.append(element('dt', label), descriptionNode);
    list.append(item);
  }
  return list;
}

function runsFor(id) {
  return data.runs[id] || [];
}

function runState(id) {
  return runsFor(id)[0]?.status || 'unverified';
}

function renderRuns(id) {
  const group = element('div', undefined, 'repro-history');
  for (const [index, run] of runsFor(id).entries()) {
    const detail = element('details', undefined, 'prep-disclosure');
    detail.open = index === 0;
    const summary = element('summary');
    const date = element('time', run.date);
    date.dateTime = run.date;
    summary.append(date, ' · ' + data.run_labels[run.status]);
    const command = element('pre', undefined, 'repro-command');
    command.append(element('code', run.command));
    detail.append(summary, detailList([
      ['环境', run.environment], ['实际结果', run.result], ['验证范围与踩坑', run.scope], ['运行命令', command],
    ]));
    group.append(detail);
  }
  if (!group.childElementCount) group.append(element('p', '暂无公开实跑记录。可以查看原实验步骤，运行后提交验证结果。'));
  return group;
}

function card(row) {
  const team = module === 'teams' ? row : teamMap.get(row.team);
  const article = element('article', undefined, 'technology-card');
  article.dataset.record = row.id;
  const kind = data.kinds[team.kind];
  const direction = data.directions[team.direction];
  const meta = element('p', undefined, 'technology-meta');
  meta.append(element('span', team.company), element('span', direction));
  if (module === 'teams') meta.append(element('span', kind));
  if (module === 'repro') {
    const state = runState(row.id);
    const badge = element('span', data.run_labels[state], 'repro-state');
    badge.dataset.state = state;
    meta.append(badge);
  }
  const title = row.name || row.title;
  const heading = element('h3');
  if (recordId === row.id) heading.textContent = title;
  else heading.append(anchor(title, moduleLink(module, row.id) + '#technology-result-meta'));
  article.append(meta, heading, element('p', row.summary));
  if (module === 'cases') {
    article.append(detailList([['方案', row.design], ['评价', row.measurement], ['落地约束', row.constraint]]));
  }
  if (module === 'labs') {
    const steps = element('ol');
    for (const step of row.steps) steps.append(element('li', step));
    article.append(detailList([
      ['运行环境', row.environment], ['复现步骤', steps], ['验收', row.check], ['技术取舍', row.tradeoff],
    ]));
  }
  if (module === 'repro') article.append(renderRuns(row.id));
  article.append(sourceList(row.refs));
  const links = [];
  if (module === 'teams') {
    for (const {label, view, ...filter} of data.company_links[team.company] || []) {
      links.push(libraryLink(label, view, filter));
    }
    for (const related of ['cases', 'labs']) {
      for (const result of data[related].filter(item => item.team === team.id)) {
        links.push(anchor(result.title, moduleLink(related, result.id)));
      }
    }
  } else {
    links.push(anchor(team.name, moduleLink('teams', team.id)));
  }
  if (module === 'labs') links.push(anchor('复现记录 · ' + data.run_labels[runState(row.id)], moduleLink('repro', row.id)));
  if (module === 'repro') links.push(anchor('查看原实验步骤', moduleLink('labs', row.id)));
  if (links.length) article.append(linksList(links));
  return article;
}

function emptyState() {
  const empty = element('p', '没有符合条件的条目。可以清除筛选或换个关键词。', 'technology-empty');
  results.replaceChildren(empty);
}

function showRecords(selected, tokens, currentPage) {
  const company = selected.get('company');
  const direction = selected.get('direction');
  const kind = selected.get('kind');
  const runStatus = selected.get('run_status');
  const rows = data[recordSection].filter(row => {
    const team = module === 'teams' ? row : teamMap.get(row.team);
    return (!recordId || row.id === recordId)
      && (!company || team.company === company)
      && (!direction || team.direction === direction)
      && (!kind || team.kind === kind)
      && (!runStatus || runState(row.id) === runStatus)
      && matches(tokens, [
        team.company, team.name, data.directions[team.direction], row.title, row.summary,
        row.design, row.environment, ...row.refs.map(ref => ref.title),
        ...(module === 'repro' ? runsFor(row.id).flatMap(run => [run.environment, run.result, run.scope]) : []),
      ].join(' '));
  });
  if (module === 'repro') {
    const mostRecent = row => runsFor(row.id)[0]?.date || '';
    rows.sort((a, b) => mostRecent(b).localeCompare(mostRecent(a)));
  }
  const totalPages = Math.max(1, Math.ceil(rows.length / pageSize));
  const actualPage = Math.min(currentPage, totalPages);
  const start = (actualPage - 1) * pageSize;
  status.textContent = rows.length
    ? '共 ' + number.format(rows.length) + ' 条 · 显示第 ' + number.format(start + 1) + '–'
      + number.format(Math.min(start + pageSize, rows.length)) + ' 条'
    : '共 0 条';
  results.classList.toggle('technology-grid', module === 'teams' && rows.length > 0);
  if (rows.length) results.replaceChildren(...rows.slice(start, start + pageSize).map(card));
  else emptyState();
  pagination.replaceChildren();
  pagination.hidden = totalPages === 1;
  if (totalPages === 1) return;
  if (actualPage > 1) {
    pagination.append(anchor('上一页', query(selected, actualPage - 1) + '#technology-heading'));
  }
  pagination.append(element('span', '第 ' + actualPage + ' / ' + totalPages + ' 页'));
  if (actualPage < totalPages) {
    pagination.append(anchor('下一页', query(selected, actualPage + 1) + '#technology-heading'));
  }
}

function showSkills(selected, tokens) {
  const company = selected.get('company');
  const direction = selected.get('direction');
  const type = selected.get('job_type');
  const jobStatus = selected.get('job_status');
  const jobs = data.jobs.filter(job =>
    (!company || job.company === company)
    && (!direction || job.direction === direction)
    && (!type || job.type === type)
    && (!jobStatus || job.status === jobStatus));
  const bySkill = new Map(data.skills.map(skill => [skill.id, []]));
  for (const job of jobs) {
    for (const skill of job.skills) bySkill.get(skill).push(job);
  }
  const rows = data.skills
    .filter(skill => matches(tokens, skill.label) && bySkill.get(skill.id).length)
    .sort((a, b) => bySkill.get(b.id).length - bySkill.get(a.id).length || a.label.localeCompare(b.label, 'zh-CN'));
  status.textContent = number.format(jobs.length) + ' 条 JD 样本 · ' + rows.length + ' 组技能有提及';
  if (!rows.length) {
    emptyState();
    return;
  }
  const table = element('table', undefined, 'technology-table');
  table.append(element('caption', '技能提及统计与岗位示例'));
  const header = table.createTHead().insertRow();
  for (const title of ['技能', '提及条数 / 占比', 'JD 示例', '练习']) {
    const cell = element('th', title);
    cell.scope = 'col';
    header.append(cell);
  }
  const tbody = table.createTBody();
  for (const skill of rows) {
    const mentions = bySkill.get(skill.id);
    const fraction = mentions.length / jobs.length;
    const row = tbody.insertRow();
    row.dataset.skill = skill.id;
    const labelCell = element('th', skill.label);
    labelCell.scope = 'row';
    row.append(labelCell);
    const stats = row.insertCell();
    stats.append(element('span', number.format(mentions.length) + ' / ' + percent.format(fraction)));
    const meter = element('meter', undefined, 'technology-meter');
    meter.max = 1;
    meter.value = fraction;
    meter.setAttribute('aria-hidden', 'true');
    stats.append(meter);
    // Keep the repository’s ordering within each group and put apply links first.
    const examples = mentions.filter(job => job.status === 'apply_link')
      .concat(mentions.filter(job => job.status !== 'apply_link')).slice(0, 3);
    row.insertCell().append(linksList(examples.map(job =>
      libraryLink(data.job_companies[job.company] + ' · ' + job.title, 'jobs', {record: job.id}))));
    row.insertCell().append(anchor('相关专题', repo + '/blob/main/' + skill.practice));
  }
  const wrapper = element('div', undefined, 'technology-table-wrap');
  wrapper.tabIndex = 0;
  wrapper.setAttribute('role', 'region');
  wrapper.setAttribute('aria-label', '技能提及统计与岗位示例');
  wrapper.append(table);
  results.replaceChildren(wrapper);
}

function render(currentPage = 1) {
  const selected = filters();
  const showList = $('#technology-show-list');
  showList.hidden = !recordId || module === 'skills';
  showList.href = '?' + new URLSearchParams({module}) + '#technology-heading';
  const tokens = normalize(selected.get('q') || '').split(/\s+/).filter(Boolean);
  if (module === 'skills') showSkills(selected, tokens);
  else showRecords(selected, tokens, currentPage);
}

function applyFilters() {
  recordId = '';
  history.replaceState(null, '', query(filters()) + location.hash);
  render();
}

function initialize() {
  const descriptions = {
    teams: '按公司、方向和条目类型查找。每条注明公开团队、研究实验室或公开项目，附论文、技术博客或代码。',
    cases: '从公开论文和工程文章看方案、评价方式和落地约束。文中数值沿用来源的实验口径。',
    skills: '统计本站 JD 的技能提及，每条对同一组技能计一次。包括历史及待确认记录，可按投递状态缩小样本。最近一批核验于 ' + data.jd_checked + '。',
    labs: '按官方文档整理环境、步骤和验收指标。可以按硬件条件挑选 CPU、单卡或多卡实验。',
    repro: '按最近一次记录查看实验状态。实跑通过和部分验证均附环境、命令、观测结果与验证范围。',
  };
  const counts = {
    teams: [data.teams.length, '条 · ' + companyEntries.length + ' 家公司与机构'],
    cases: [data.cases.length, '个案例'],
    skills: [data.skills.length, '组技能 · ' + number.format(data.jobs.length) + ' 条 JD'],
    labs: [data.labs.length, '个实验'],
    repro: [Object.keys(data.runs).length, '个实验有记录 · 共 ' + data.labs.length + ' 个'],
  };
  for (const link of document.querySelectorAll('.technology-modules a[data-module]')) {
    const key = link.dataset.module;
    if (key === module) link.setAttribute('aria-current', 'page');
    const [count, label] = counts[key];
    const text = link.querySelector('.technology-count');
    text.append(element('b', number.format(count)), ' ' + label);
  }
  heading.textContent = data.modules[module];
  if (module !== 'teams') document.title = data.modules[module] + ' · 大模型面经仓库';
  $('#technology-description').textContent = descriptions[module];
  const docs = {teams: 'team-map', cases: 'industrial-cases', skills: 'jd-skills', labs: 'open-source-labs', repro: 'reproduction'};
  $('#technology-github').href = repo + '/blob/main/docs/technology/' + docs[module] + '.md';

  const isSkills = module === 'skills';
  const scope = new Set(isSkills || module === 'teams' ? [] : data[recordSection].map(row => row.team));
  const visibleTeams = scope.size ? data.teams.filter(team => scope.has(team.id)) : data.teams;
  const companies = isSkills ? Object.entries(data.job_companies)
    : companyEntries.filter(([company]) => visibleTeams.some(team => team.company === company));
  const directions = isSkills ? Object.entries(data.job_directions)
    : Object.entries(data.directions).filter(([direction]) => visibleTeams.some(team => team.direction === direction));
  configureField('company', companies, '所有公司');
  configureField('direction', directions, '所有方向');
  if (module === 'teams') configureField('kind', Object.entries(data.kinds), '所有类型');
  if (module === 'repro') {
    configureField('run_status', Object.entries(data.run_labels), '所有复现状态');
    $('#technology-contribute').hidden = false;
  }
  if (isSkills) {
    configureField('job_type', [...new Set(data.jobs.map(job => job.type))].map(type => [type, type]), '所有招聘类型');
    configureField('job_status', Object.entries(data.job_statuses), '所有投递状态');
  }
  const input = form.elements.namedItem('q');
  input.value = params.get('q') || '';
  input.placeholder = isSkills ? '如 PyTorch、推荐系统' : '如 通义千问、推理';
  $('#technology-reset').addEventListener('click', () => {
    form.reset();
    applyFilters();
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    applyFilters();
  });
  form.addEventListener('input', applyFilters);
  form.closest('search').hidden = false;
  render(page);
}

applyStoredTheme();
initialize();
const firstCard = results.querySelector('[data-record]');
if (recordId && firstCard?.dataset.record === recordId) revealHubResult($('#technology-result-meta'));

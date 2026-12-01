import {test, expect} from '@playwright/test';

test.beforeEach(async ({context, baseURL}) => {
  await context.route('**/*', route => {
    return new URL(route.request().url()).origin === baseURL ? route.continue() : route.abort();
  });
});

async function careerData(page) {
  const response = await page.request.get('/data/career.json');
  expect(response.ok()).toBe(true);
  return response.json();
}

async function expectQuery(page, keys) {
  await expect.poll(() => {
    const query = new URL(page.url()).searchParams;
    return Object.fromEntries(Object.keys(keys).map(key => [key, query.get(key)]));
  }).toEqual(keys);
}

test('mock round filters by job direction and stage and resets only its local rubric', async ({page}) => {
  const data = await careerData(page);
  const mock = data.mocks.find(round => round.direction === 'search');
  expect(mock?.questions).toHaveLength(3);
  await page.goto('/career.html?module=mock');
  const scope = page.locator('#career-results');
  const direction = page.getByLabel('岗位方向', {exact: true});
  const stage = page.getByLabel('练习版本', {exact: true});
  await direction.selectOption('search');
  await stage.selectOption('full');
  const expected = mock.questions[0];
  await expect(scope).toContainText(expected.prompt);
  const disclosure = scope.getByText('展开追问与评分点', {exact: true}).first();
  const rubric = scope.locator('fieldset').first().getByRole('checkbox').first();
  const score = scope.locator('output');
  await expect(score).toHaveText('自评 0 / 9 分');
  await disclosure.click();
  await expect(rubric).not.toBeChecked();
  await rubric.check();
  await expect(score).toHaveText('自评 1 / 9 分');
  await page.reload();
  await expect(score).toHaveText('自评 1 / 9 分');
  await disclosure.click();
  await expect(rubric).toBeChecked();

  await stage.selectOption('campus');
  await expectQuery(page, {module: 'mock', direction: 'search', mode: 'campus'});
  await page.reload();
  await expect(direction).toHaveValue('search');
  await expect(stage).toHaveValue('campus');
  await expect(score).toHaveText('自评 0 / 6 分');
  await expect(scope.getByText(mock.questions[2].prompt, {exact: true})).toHaveCount(0);
  await stage.selectOption('full');
  await expect(score).toHaveText('自评 1 / 9 分');
  await disclosure.click();
  await page.getByRole('button', {name: '清空本轮自评', exact: true}).click();
  await expect(rubric).not.toBeChecked();
  await expect(score).toHaveText('自评 0 / 9 分');
  await expect(direction).toHaveValue('search');
});

test('measured retrieval report has a shareable page with original rows and rerun command', async ({page}) => {
  const {benchmarks} = await careerData(page);
  const benchmark = benchmarks.find(row => row.id === 'lexical-retrieval');
  expect(benchmark?.rows).toHaveLength(9);
  await page.goto('/career.html?module=benchmarks');
  const selection = page.locator('a[href*="record=lexical-retrieval"]').first();
  await expect(selection).toBeVisible();
  await selection.click();
  await expectQuery(page, {module: 'benchmarks', record: benchmark.id});

  const report = page.locator('#career-results');
  await expect(report.getByRole('heading', {name: benchmark.title, exact: true})).toBeVisible();
  const table = report.getByRole('table').first();
  for (const heading of benchmark.columns) {
    await expect(table.getByRole('columnheader', {name: heading, exact: true})).toBeVisible();
  }
  const reportRows = await table.getByRole('row').evaluateAll(rows =>
    rows.slice(1).map(row => Array.from(row.cells, cell => cell.textContent.trim())));
  expect(reportRows).toEqual(benchmark.rows);
  await expect(report).toContainText(benchmark.command);
  await expect(report).toContainText(benchmark.environment);
  await expect(report.locator('a[href="' + benchmark.refs[0].url + '"]')).toBeVisible();
});

test('campus timeline exposes historical observations and applies employer and application filters', async ({page}) => {
  const data = await careerData(page);
  const entries = data.campus.entries;
  expect(entries.length).toBeGreaterThan(1);
  expect(data.history.length).toBeGreaterThan(1);
  const target = entries.find(row => row.status === 'open') || entries[0];
  const elsewhere = entries.find(row => row.company !== target.company);
  expect(elsewhere).toBeTruthy();

  await page.goto('/career.html?module=campus');
  const scope = page.locator('#career-results');
  const timeline = scope.getByRole('table', {name: '历史归档 · 北京时间'});
  for (const snapshot of data.history) {
    const date = timeline.getByRole('link', {name: snapshot.date, exact: true});
    await expect(date).toHaveAttribute('href', new RegExp('/' + snapshot.commit + '/data/jobs[.]json$'));
    await expect(timeline.getByRole('row').filter({has: page.getByRole('link', {name: snapshot.date, exact: true})})).toContainText(String(snapshot.total));
  }

  const company = page.getByLabel('公司', {exact: true});
  const status = page.getByLabel('网申状态', {exact: true});
  const entry = scope.getByRole('article').filter({has: page.getByRole('heading', {name: target.title, exact: true})});
  await expect(entry).toBeVisible();
  await company.selectOption(target.company);
  await status.selectOption(target.status);
  await expectQuery(page, {module: 'campus', company: target.company, state: target.status});
  await expect(scope.getByRole('heading', {name: elsewhere.title, exact: true})).toHaveCount(0);
  await expect(entry.locator('a[href="' + target.source.url + '"]')).toBeVisible();
  await expect(entry).toContainText(target.observed);
  await page.reload();
  await expect(company).toHaveValue(target.company);
  await expect(status).toHaveValue(target.status);
  await expect(timeline.getByRole('row')).toHaveCount(data.history.length + 1);
});

test('portfolio card opens a stable project with runnable work and interview review', async ({page}) => {
  const {projects} = await careerData(page);
  const project = projects.find(row => row.id === 'cited-support');
  expect(project?.review.length).toBeGreaterThan(0);
  await page.goto('/career.html?module=portfolio');
  const entry = page.locator('a[href*="record=cited-support"]').first();
  await expect(entry).toBeVisible();
  await entry.click();
  await expectQuery(page, {module: 'portfolio', record: project.id});

  const results = page.locator('#career-results');
  await expect(results.getByRole('heading', {name: project.title, exact: true})).toBeVisible();
  for (const value of [project.observed, project.cost, project.deployment, project.command]) {
    await expect(results).toContainText(value);
  }
  await results.getByText('查看面试追问', {exact: true}).click();
  await expect(results.getByText(project.review[0], {exact: true})).toBeVisible();
  await expect(results.locator('a[href$="/tools/portfolio/career_demos.py"]')).toBeVisible();
  await page.reload();
  await expect(results.getByRole('heading', {name: project.title, exact: true})).toBeVisible();
});

test('homepage links to the career modules with published counts', async ({page}) => {
  const data = await careerData(page);
  await page.goto('/');
  const hub = page.getByRole('link', {name: '面试实战与选型', exact: true});
  await hub.click();
  await expect(page).toHaveURL(/career[.]html$/);
  const navigation = page.getByRole('navigation', {name: '面试实战模块'});
  const names = [
    ['mock', '模拟面试与评分', data.mocks.length + ' 套题'],
    ['benchmarks', '技术选型与实测', data.benchmarks.length + ' 项 CPU 实测'],
    ['campus', '27 届校招与招聘趋势', data.campus.entries.length + ' 个官方入口'],
    ['portfolio', '项目作品集与面试复盘', data.projects.length + ' 个项目'],
    ['competitions', '算法竞赛清单', data.competitions.entries.length + ' 条赛事或赛题'],
  ];
  await expect(navigation.getByRole('link')).toHaveCount(names.length);
  for (const [module, name, count] of names) {
    const tab = navigation.getByRole('link', {name: new RegExp(name)});
    await expect(tab).toContainText(count);
    await tab.click();
    await expectQuery(page, {module});
    await expect(tab).toHaveAttribute('aria-current', 'page');
    await expect(page.getByRole('heading', {name, exact: true})).toBeVisible();
  }
});

test('contest index shares combined filters and links to the original challenges', async ({page}) => {
  const {competitions} = await careerData(page);
  expect(competitions.entries.length).toBeGreaterThanOrEqual(50);
  await page.goto('/');
  await page.getByRole('link', {name: '算法竞赛', exact: true}).click();
  await expect(page).toHaveURL(/career[.]html[?]module=competitions$/);
  const results = page.locator('#career-results');
  const next = page.getByRole('link', {name: '下一页', exact: true});
  await expect(next).toBeVisible();
  await next.click();
  const secondPage = competitions.entries[15];
  await expect(results.getByRole('link', {name: secondPage.title, exact: true}))
    .toHaveAttribute('href', secondPage.source.url);

  await page.getByLabel('赛事平台').selectOption('recsys');
  await page.getByLabel('技术方向').selectOption('recsys');
  await page.getByLabel('年份').selectOption('2018');
  await page.getByRole('searchbox', {name: '搜赛题'}).fill('歌单');
  const spotify = competitions.entries.find(row => row.id === 'recsys-2018-playlist');
  await expect(results.getByRole('link', {name: spotify.title, exact: true})).toHaveAttribute('href', spotify.source.url);
  await expect(results.getByRole('row')).toHaveCount(2);
  await expectQuery(page, {module: 'competitions', series: 'recsys', direction: 'recsys', year: '2018', q: '歌单'});
  await page.reload();
  await expect(page.getByRole('searchbox', {name: '搜赛题'})).toHaveValue('歌单');
  await expect(results.getByRole('row')).toHaveCount(2);
  await page.getByRole('searchbox', {name: '搜赛题'}).fill('no matching contest 190001');
  await expect(results).toContainText('没有符合条件的赛题');
});

test('a cross-listed contest appears under both series with one catalogue entry', async ({page}) => {
  const {competitions} = await careerData(page);
  const row = competitions.entries.find(item => item.series === 'tencent-ads' && item.also_series?.includes('kdd'));
  expect(row).toBeTruthy();
  const q = new URLSearchParams({module: 'competitions', q: row.title});
  for (const series of ['kdd', 'tencent-ads']) {
    q.set('series', series);
    await page.goto('/career.html?' + q);
    const result = page.locator('#career-results').getByRole('link', {name: row.title, exact: true});
    await expect(result).toHaveCount(1);
    await expect(result).toHaveAttribute('href', row.source.url);
  }
});

test.describe('career text fallback', () => {
  test.use({javaScriptEnabled: false});

  test('provides the GitHub module index when scripts are unavailable', async ({page}) => {
    await page.goto('/career.html');
    await expect(page.getByRole('link', {name: '查看文字索引', exact: true}))
      .toHaveAttribute('href', /\/tree\/main\/docs\/career$/);
    await expect(page.getByRole('search')).toBeHidden();
  });
});

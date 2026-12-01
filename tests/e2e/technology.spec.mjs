import {test, expect} from '@playwright/test';

// Keep sources and access analytics outside the test's network boundary.
test.beforeEach(async ({context, baseURL}) => {
  await context.route('**/*', route => {
    return new URL(route.request().url()).origin === baseURL ? route.continue() : route.abort();
  });
});

const formatNumber = new Intl.NumberFormat('zh-CN');
const formatPercent = new Intl.NumberFormat('zh-CN', {style: 'percent', maximumFractionDigits: 1});

function filters(page) {
  const field = name => page.getByLabel(name, {exact: true});
  return {
    query: field('关键词'), company: field('公司'), direction: field('方向'), kind: field('条目类型'),
    jobType: field('招聘类型'), jobStatus: field('投递状态'),
  };
}

function record(page, id) {
  return page.locator('#technology-results').locator(`[data-record="${id}"]`);
}

async function expectQuery(page, expected) {
  await expect.poll(() => Object.fromEntries(new URL(page.url()).searchParams)).toEqual(expected);
}

test('team map opens from the homepage, combines filters, and restores a shared URL', async ({page}) => {
  await page.goto('/');
  await page.getByRole('link', {name: '团队与技术 ↗', exact: true}).click();
  await expect(page.getByRole('heading', {name: '公司与团队技术地图'})).toBeVisible();
  const fields = filters(page);
  await fields.company.selectOption('腾讯');
  await fields.direction.selectOption('search');
  await fields.kind.selectOption('project');
  await fields.query.fill('wemm-embedding');
  const card = record(page, 'tencent-wemm');
  const expected = {module: 'teams', q: 'wemm-embedding', company: '腾讯', direction: 'search', kind: 'project'};
  await expectQuery(page, expected);
  await expect(card.getByRole('heading', {name: 'WeMM-Embedding 多模态检索'})).toBeVisible();
  await expect(card.locator('a[href="https://github.com/Tencent/WeMM-Embedding"]')).toBeVisible();

  await page.reload();
  await expect(fields.query).toHaveValue(expected.q);
  await expect(fields.company).toHaveValue(expected.company);
  await expect(fields.direction).toHaveValue(expected.direction);
  await expect(fields.kind).toHaveValue(expected.kind);
  await expect(card).toBeVisible();
  await fields.query.fill('no-technology-results-123456');
  await expect(page.locator('#technology-status')).toHaveText('共 0 条');
  await expect(page.getByText('没有符合条件的条目。可以清除筛选或换个关键词。')).toBeVisible();
  await page.getByRole('button', {name: '清除筛选'}).click();
  await expectQuery(page, {module: 'teams'});
  await expect(fields.kind).toHaveValue('');
  await expect(page.locator('#technology-results article').first()).toBeVisible();
});

test('industrial case links to primary evidence and opens its corresponding team', async ({page}) => {
  await page.goto('/technology.html?module=teams');
  const switcher = page.getByRole('navigation', {name: '团队与技术模块'});
  const link = switcher.getByRole('link', {name: /工业技术案例库/});
  await link.click();
  await expect(link).toHaveAttribute('aria-current', 'page');
  await expect(page.getByRole('heading', {name: '工业技术案例库'})).toBeVisible();
  const fields = filters(page);
  await fields.company.selectOption('腾讯');
  await fields.direction.selectOption('recsys');
  await fields.query.fill('PLE');
  const card = record(page, 'tencent-ple-task-conflict');
  await expect(card).toBeVisible();
  await expect(card.locator('dl')).toContainText('落地约束');
  await expect(card.locator('dl')).toContainText('2.23%');
  await expect(card.locator('dl')).toContainText('1.84%');
  await expect(card.locator('a[href="https://doi.org/10.1145/3383313.3412236"]')).toBeVisible();
  await card.locator('a[href*="record=tencent-pcg-ple"]').click();
  await expectQuery(page, {module: 'teams', record: 'tencent-pcg-ple'});
  await expect(record(page, 'tencent-pcg-ple')).toBeVisible();
  await page.goBack();
  await expect(fields.query).toHaveValue('PLE');
  await expect(card).toBeVisible();
});

test('JD skill counts and percentages reflect the filtered job sample', async ({page}) => {
  const selection = {company: '腾讯', direction: 'infra', job_type: '社招', job_status: 'apply_link'};
  const response = await page.request.get('/data/technology.json');
  expect(response.ok()).toBe(true);
  const catalog = await response.json();
  const jobs = catalog.jobs.filter(job => job.company === selection.company && job.direction === selection.direction
    && job.type === selection.job_type && job.status === selection.job_status);
  const pythonJobs = jobs.filter(job => job.skills.includes('python'));
  expect(pythonJobs.length).toBeGreaterThan(0);
  expect(jobs.length).toBeLessThan(catalog.jobs.length);

  await page.goto('/technology.html?module=skills');
  await expect(page.getByRole('heading', {name: 'JD 技能图谱'})).toBeVisible();
  const fields = filters(page);
  await fields.company.selectOption(selection.company);
  await fields.direction.selectOption(selection.direction);
  await fields.jobType.selectOption(selection.job_type);
  await fields.jobStatus.selectOption(selection.job_status);
  await fields.query.fill('Python');
  await expectQuery(page, {module: 'skills', ...selection, q: 'Python'});
  await expect(page.locator('#technology-status')).toHaveText(`${formatNumber.format(jobs.length)} 条 JD 样本 · 1 组技能有提及`);
  const python = page.getByRole('row').filter({has: page.getByRole('rowheader', {name: 'Python', exact: true})});
  const fraction = pythonJobs.length / jobs.length;
  await expect(python.getByRole('cell', {name: `${formatNumber.format(pythonJobs.length)} / ${formatPercent.format(fraction)}`})).toBeVisible();
  const jobLinks = python.locator('a[href*="view=jobs"]');
  await expect(jobLinks).toHaveCount(Math.min(pythonJobs.length, 3));
  for (const href of await jobLinks.evaluateAll(links => links.map(link => link.href))) {
    const params = new URL(href).searchParams;
    expect(pythonJobs.some(job => job.id === params.get('record'))).toBe(true);
  }
  await expect(python.getByRole('link', {name: '相关专题'})).toHaveAttribute('href', /\/docs\/topics\/01-transformer-and-math\.md$/);
});

test('open-source lab retains environment, ordered steps, acceptance criteria, and source links', async ({page}) => {
  await page.goto('/technology.html?module=labs');
  await expect(page.getByRole('heading', {name: '开源实战与复现'})).toBeVisible();
  const fields = filters(page);
  await fields.company.selectOption('哔哩哔哩');
  await fields.direction.selectOption('speech');
  await fields.query.fill('IndexTTS2');
  const lab = record(page, 'repro-indextts2-demo');
  await expect(lab.getByRole('heading', {name: '运行 IndexTTS2 官方语音合成示例'})).toBeVisible();
  await expect(lab.getByText('运行环境', {exact: true})).toBeVisible();
  await expect(lab.locator('ol > li')).toHaveCount(3);
  await expect(lab.locator('ol > li').last()).toContainText('uv run webui.py --version 2 --model_dir ./checkpoints_2');
  await expect(lab.getByText('技术取舍', {exact: true})).toBeVisible();
  await expect(lab.getByText(/导出两份可正常解码的 WAV/)).toBeVisible();
  await expect(lab.locator('a[href="https://huggingface.co/IndexTeam/IndexTTS-2"]')).toBeVisible();
  await expect(fields.kind).toBeHidden();
  await expect(fields.jobType).toBeHidden();
});

test.describe('technology text fallback', () => {
  test.use({javaScriptEnabled: false});

  test('offers the GitHub technology directory when scripts are unavailable', async ({page}) => {
    await page.goto('/technology.html?module=teams');
    await expect(page.getByRole('link', {name: '打开技术资料目录'})).toHaveAttribute('href', /\/tree\/main\/docs\/technology$/);
    await expect(page.getByLabel('关键词', {exact: true})).toBeHidden();
  });
});

import {test, expect} from '@playwright/test';

test.beforeEach(async ({context, baseURL}) => {
  await context.route('**/*', route => {
    return new URL(route.request().url()).origin === baseURL ? route.continue() : route.abort();
  });
});

async function publishedData(page, name) {
  const response = await page.request.get('/data/' + name + '.json');
  expect(response.ok()).toBe(true);
  return response.json();
}

function field(page, name) {
  return page.getByLabel(name, {exact: true});
}

test('candidate route switches checklists, exposes practice and survives reload', async ({page}) => {
  const data = await publishedData(page, 'preparation');
  const route = data.routes.search;

  await page.goto('/?view=jobs');
  await page.getByRole('link', {name: '岗位备战路线', exact: true}).click();
  await expect(page.getByRole('heading', {name: '岗位备战路线', exact: true})).toBeVisible();
  const content = page.locator('#preparation-content');
  const direction = field(page, '岗位方向');
  const stage = field(page, '备战阶段');
  await direction.selectOption('search');
  await stage.selectOption('campus');
  await expect(content.getByText(route.campus[0], {exact: true})).toBeVisible();
  await expect(content.getByText(route.experienced[0], {exact: true})).toHaveCount(0);

  const item = route.labs.find(row => data.run_status[row.id] === 'passed');
  expect(item).toBeTruthy();
  const lab = content.getByRole('link', {name: item.title, exact: true});
  const labQuery = new URL(await lab.getAttribute('href'), page.url()).searchParams;
  expect(Object.fromEntries(labQuery)).toEqual({module: 'labs', record: item.id});
  const itemRun = data.run_status[item.id];
  expect(itemRun).toBe('passed');
  await expect(content.locator('a[href*="module=repro"][href$="record=' + item.id + '"]'))
    .toHaveText(data.run_labels[itemRun]);

  await content.getByText('查看追问与自评要点', {exact: true}).click();
  await expect(content.getByText(route.drill.followups[0], {exact: true})).toBeVisible();
  await expect(content.getByText(route.drill.rubric[0], {exact: true})).toBeVisible();
  await stage.selectOption('experienced');
  await expect(content.getByText(route.experienced[0], {exact: true})).toBeVisible();
  await expect(content.getByText(route.campus[0], {exact: true})).toHaveCount(0);

  expect(Object.fromEntries(new URL(page.url()).searchParams)).toEqual({direction: 'search', stage: 'experienced'});
  await page.reload();
  await expect(direction).toHaveValue('search');
  await expect(stage).toHaveValue('experienced');
  await expect(content.getByText(route.experienced[0], {exact: true})).toBeVisible();
});

test('JD detail opens a preparation route for that company, direction and stage', async ({page}) => {
  const data = await publishedData(page, 'preparation');
  const job = data.jobs.find(row => row.id === 'JOB001');
  expect(job?.type).toBe('社招');
  const content = page.locator('#preparation-content');

  await page.goto('/?view=jobs&record=JOB001');
  const detail = page.getByRole('dialog');
  await expect(detail).toBeVisible();
  await detail.getByRole('link', {name: '按这条 JD 准备', exact: true}).click();

  await expect(page).toHaveURL(/preparation\.html\?job=JOB001$/);
  await expect(field(page, '岗位方向')).toHaveValue(job.direction);
  await expect(field(page, '备战阶段')).toHaveValue('experienced');
  await expect(field(page, '公司')).toHaveValue(job.company);
  await expect(field(page, '选择一条 JD')).toHaveValue(job.id);
  await expect(content).toContainText(job.title);
  const skill = job.skills.find(key => key.startsWith('grpo'));
  expect(skill).toBeTruthy();
  const graphLink = content.getByRole('link', {name: data.skills[skill], exact: true});
  const graph = new URL(await graphLink.getAttribute('href'), page.url());
  expect(Object.fromEntries(graph.searchParams)).toEqual({
    module: 'skills', direction: job.direction, company: job.company, job_type: job.type, q: data.skills[skill],
  });
  await content.getByRole('link', {name: '查看所选 JD', exact: true}).click();
  await expect(detail.getByRole('heading', {name: job.title, exact: true})).toBeVisible();
});

test('reproduction history is reachable from a lab and filters out recorded labs', async ({page}) => {
  const data = await publishedData(page, 'technology');
  const id = 'lab-build-fts-bm25-snippets';
  const run = data.runs[id][0];
  const results = page.locator('#technology-results');

  await page.goto('/technology.html?module=labs&record=' + id);
  const lab = results.locator('[data-record="' + id + '"]');
  await lab.getByRole('link', {name: /^复现记录/}).click();
  await expect(page).toHaveURL(new RegExp('module=repro&record=' + id));
  const history = results.locator('[data-record="' + id + '"]');
  for (const value of [run.date, run.environment, run.command, run.result]) {
    await expect(history).toContainText(value);
  }
  await expect(history.locator('a[href*="module=labs"][href$="record=' + id + '"]')).toBeVisible();

  await page.goto('/technology.html?module=repro');
  await field(page, '复现状态').selectOption('unverified');
  await expect(results.locator('[data-record]').first()).toBeVisible();
  await expect(history).toHaveCount(0);
  const ids = await results.locator('[data-record]').evaluateAll(cards => cards.map(card => card.dataset.record));
  expect(ids.every(id => !Object.hasOwn(data.runs, id))).toBe(true);
});

test.describe('preparation text fallback', () => {
  test.use({javaScriptEnabled: false});

  test('opens a GitHub route index when scripts are unavailable', async ({page}) => {
    await page.goto('/preparation.html');
    await expect(page.getByRole('link', {name: '查看备战路线', exact: true}))
      .toHaveAttribute('href', /\/blob\/main\/docs\/preparation\/role-preparation\.md$/);
    await expect(field(page, '岗位方向')).toBeHidden();
  });
});

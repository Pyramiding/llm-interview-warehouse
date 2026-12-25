import {test, expect} from '@playwright/test';
import {readFileSync} from 'node:fs';

const trending = JSON.parse(readFileSync(new URL('../../data/github-trending.json', import.meta.url), 'utf8'));

// Exercise the built site through real browser events. Never contact third-party
// sources or the production analytics service from CI.
test.beforeEach(async ({context, baseURL}) => {
  await context.route('**/*', route => {
    const url = new URL(route.request().url());
    return url.origin === baseURL ? route.continue() : route.abort();
  });
});

async function ready(page, path = '/') {
  await page.goto(path);
  await expect(page.locator('#results')).toHaveAttribute('aria-busy', 'false');
  await expect(page.locator('.record-card').first()).toBeVisible();
}

async function filters(page) {
  if (await page.locator('#filter-toggle').isVisible()) {
    await page.locator('#filter-toggle').click();
  }
}

async function withoutEmbeddedData(page, ids) {
  await page.route('**/', async route => {
    const response = await route.fetch();
    let html = await response.text();
    for (const id of ids) {
      html = html.replace(new RegExp(`<script id="${id}"[\\s\\S]*?</script>`), '');
    }
    await route.fulfill({response, body: html});
  });
}

test('combined filters, URL reload, empty results and reset', async ({page}) => {
  await ready(page);
  await filters(page);
  await page.locator('#company-filter').selectOption('阿里');
  await page.getByRole('button', {name: 'LLM Infra', exact: true}).click();
  await page.getByRole('searchbox', {name: '搜索资料'}).fill('CUDA');
  await expect(page).toHaveURL(/q=CUDA/);
  await expect(page.locator('[data-record="INT502"]')).toBeVisible();
  await expect(page.locator('[data-record="INT501"]')).toBeVisible();
  await expect(page.locator('[data-record="INT503"]')).toHaveCount(0);
  const ids = await page.locator('.record-card').evaluateAll(cards => cards.map(card => card.dataset.record));
  await page.reload();
  await expect(page.locator('#search-input')).toHaveValue('CUDA');
  await expect(page.locator('.record-card')).toHaveCount(ids.length);
  expect(await page.locator('.record-card').evaluateAll(cards => cards.map(card => card.dataset.record))).toEqual(ids);
  await page.locator('#search-input').fill('no-record-matches-this-123456');
  await expect(page.getByRole('heading', {name: '没有找到匹配的资料'})).toBeVisible();
  await page.getByRole('button', {name: '查看全部面经', exact: true}).click();
  await expect(page.locator('#search-input')).toHaveValue('');
  await expect(page.locator('.record-card')).toHaveCount(12);
  await expect(page).toHaveURL(/\/$/);
});

test('pagination and browser Back/Forward restore the visible page', async ({page}) => {
  await ready(page);
  const firstIds = await page.locator('.record-card').evaluateAll(cards => cards.map(card => card.dataset.record));
  await page.getByRole('button', {name: '下一页', exact: true}).click();
  await expect(page).toHaveURL(/page=2/);
  await expect(page.getByRole('button', {name: '第2页', exact: true})).toHaveAttribute('aria-current', 'page');
  const secondIds = await page.locator('.record-card').evaluateAll(cards => cards.map(card => card.dataset.record));
  expect(secondIds.some(id => firstIds.includes(id))).toBe(false);
  await page.goBack();
  await expect(page.locator('.record-card').first()).toHaveAttribute('data-record', firstIds[0]);
  await page.goForward();
  await expect(page.locator('.record-card').first()).toHaveAttribute('data-record', secondIds[0]);
});

test('details, shareable deep links, dismissal and history stay consistent', async ({page, context}) => {
  await ready(page, '/?q=INT502');
  await page.locator('.record-title').click();
  const dialog = page.getByRole('dialog');
  await expect(dialog).toBeVisible();
  await expect(page).toHaveURL(/record=INT502/);
  await expect(dialog.getByRole('heading', {name: '问题摘录', exact: true})).toBeVisible();
  await expect(dialog.getByRole('link', {name: '阅读原帖'})).toHaveAttribute('href', /^https:\/\//);
  const shared = await context.newPage();
  await ready(shared, page.url());
  await expect(shared.getByRole('dialog')).toBeVisible();
  await shared.getByRole('button', {name: '关闭详情', exact: true}).click();
  await expect(shared.getByRole('dialog')).not.toBeVisible();
  await expect(shared).not.toHaveURL(/record=/);
  await shared.reload();
  await expect(shared.getByRole('dialog')).not.toBeVisible();
  await shared.close();
  await page.goBack();
  await expect(dialog).not.toBeVisible();
  await page.goForward();
  await expect(dialog).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(dialog).not.toBeVisible();
  await expect(page).not.toHaveURL(/record=/);
  await page.locator('.record-title').click();
  await expect(dialog).toBeVisible();
  await dialog.locator('[data-topic]').first().click();
  await expect(dialog).not.toBeVisible();
  await expect(page.getByRole('tab', {name: /专题题解/})).toHaveAttribute('aria-selected', 'true');
  await expect(page).not.toHaveURL(/record=/);
  await expect(page.locator('.record-card').first()).toBeVisible();
});

test('bookmarks persist across reloads and synchronize between tabs', async ({page, context}) => {
  await ready(page, '/?q=INT502');
  const other = await context.newPage();
  await ready(other, '/?q=INT502');
  await page.locator('[data-save="INT502"]').click();
  await expect(page.locator('#saved-count')).toHaveText('1');
  await expect(other.locator('[data-save="INT502"]')).toHaveAttribute('aria-pressed', 'true');
  await page.reload();
  await expect(page.locator('[data-save="INT502"]')).toHaveAttribute('aria-pressed', 'true');
  await page.locator('#saved-toggle').click();
  await expect(page.locator('.record-card')).toHaveCount(1);
  await page.locator('.record-title').click();
  await page.locator('#detail-bookmark').click();
  await expect(page.locator('#detail-bookmark')).toHaveAttribute('aria-pressed', 'false');
  await page.locator('#close-detail').click();
  await expect(page.getByRole('heading', {name: '这里还没有匹配的收藏'})).toBeVisible();
  await expect(other.locator('[data-save="INT502"]')).toHaveAttribute('aria-pressed', 'false');
  await other.close();
});

test('question search renders the answer and resources remain distinct', async ({page}) => {
  await ready(page);
  await page.getByRole('tab', {name: /专题题解/}).click();
  await page.locator('#search-input').fill('RRF');
  await expect(page).toHaveURL(/q=RRF/);
  await page.locator('[data-record="R05"] .record-title').click();
  await expect(page.locator('#detail-content .markdown')).toContainText('作答要点');
  await expect(page.locator('#detail-content .markdown')).toContainText('RRF');
  await page.locator('#close-detail').click();
  await page.getByRole('tab', {name: /参考资料/}).click();
  await expect(page.getByRole('tab', {name: /参考资料/})).toHaveAttribute('aria-selected', 'true');
  await page.locator('#search-input').fill('');
  await expect(page).not.toHaveURL(/q=/);
  await expect(page.locator('.record-card').first()).toBeVisible();
  await page.locator('.record-title').first().click();
  await expect(page.locator('#detail-kicker')).toContainText('参考资料');
  await expect(page.getByRole('dialog').getByRole('link', {name: '打开资料'})).toBeVisible();
});

test('recruiting filters and a shareable JD survive reload', async ({page}) => {
  await ready(page, '/?view=jobs');
  await expect(page.getByRole('tab', {name: /找岗位/})).toHaveAttribute('aria-selected', 'true');
  await expect(page.getByRole('heading', {name: '大模型与算法岗位', exact: true})).toBeVisible();
  await page.getByRole('button', {name: '只看官网可投'}).click();
  await expect(page).toHaveURL(/job_status=apply_link/);
  await expect(page.getByRole('button', {name: '只看官网可投'})).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('.job-card .job-status:not([data-status="apply_link"])')).toHaveCount(0);
  await page.getByRole('button', {name: '只看官网可投'}).click();
  await expect(page).not.toHaveURL(/job_status=/);
  await page.getByLabel('排序方式').selectOption('published');
  await expect(page).toHaveURL(/sort=published/);
  await page.getByText('查看招聘渠道', {exact: true}).click();
  await expect(page.locator('#job-channels').getByRole('link', {name: '微信公众号'})).toBeVisible();
  await page.getByText('查看招聘渠道', {exact: true}).click();
  await filters(page);
  await page.getByLabel('公司', {exact: true}).selectOption('上海人工智能实验室');
  await page.getByLabel('平台', {exact: true}).selectOption('招聘官网');
  await page.getByLabel('岗位方向').selectOption('posttraining');
  await page.getByLabel('城市', {exact: true}).selectOption('上海');
  await page.getByLabel('招聘类型').selectOption('社招');
  await page.getByLabel('投递状态').selectOption('apply_link');
  await expect(page.locator('.record-card')).toHaveCount(2);
  await page.locator('[data-record="JOB001"] .record-title').click();
  const jd = page.getByRole('dialog');
  await expect(jd.getByRole('heading', {name: '主要职责'})).toBeVisible();
  await expect(jd.getByRole('heading', {name: '任职要求'})).toBeVisible();
  await expect(jd.getByRole('link', {name: '查看招聘原页'})).toHaveAttribute('href', /7687960297156315435/);
  await expect(page).toHaveURL(/record=JOB001/);
  await page.reload();
  await expect(jd.getByRole('heading', {name: '大模型强化学习青年研究员'})).toBeVisible();
  await jd.getByRole('button', {name: '关闭详情'}).click();
  await expect(page.locator('.record-card')).toHaveCount(2);
  await page.locator('#tab-interviews').click();
  await expect(page.locator('#job-filters')).toBeHidden();
  await expect(page.getByRole('heading', {name: '面经原帖', exact: true})).toBeVisible();
  await expect(page).toHaveURL(/\/$/);
});

test('layoffs share recruiting companies and preserve event links', async ({page}) => {
  await ready(page, '/?view=jobs');
  await filters(page);
  const company = page.getByLabel('公司', {exact: true});
  const companies = await company.locator('option').evaluateAll(options => options.map(option => option.value));
  const tab = page.getByRole('tab', {name: /裁员动态/});
  await tab.click();
  await expect(tab).toHaveAttribute('aria-selected', 'true');
  await expect(page.getByRole('heading', {name: '裁员动态', exact: true})).toBeVisible();
  expect(await company.locator('option').evaluateAll(options => options.map(option => option.value))).toEqual(companies);

  await company.selectOption('Amazon');
  await page.getByLabel('公开状态').selectOption('confirmed');
  await page.getByLabel('平台', {exact: true}).selectOption('Reddit');
  await expect(page).toHaveURL(/layoff_status=confirmed/);
  await expect(page).toHaveURL(/platform=Reddit/);
  // Open the result in the same browser turn as typing so the search is pending.
  await page.getByRole('searchbox', {name: '搜索资料'}).evaluate(input => {
    input.value = 'LAY017';
    input.dispatchEvent(new Event('input', {bubbles: true}));
    document.querySelector('[data-record="LAY017"] .record-title').click();
  });
  await page.waitForTimeout(250);
  await expect(page).toHaveURL(/q=LAY017/);
  await expect(page).toHaveURL(/record=LAY017/);
  await page.reload();
  const reader = page.getByRole('dialog');
  await expect(reader.getByRole('heading', {name: '事件摘要'})).toBeVisible();
  await expect(reader.getByRole('link', {name: '查看原始来源'})).toHaveAttribute('href', /aboutamazon\.com/);
  await expect(reader.getByRole('heading', {name: '平台原帖'})).toBeVisible();
  await expect(reader.getByRole('link', {name: /^Reddit · /})).toHaveAttribute('href', /reddit\.com\/r\//);
  const jobsLink = reader.getByRole('link', {name: '查看同公司岗位'});
  await jobsLink.click();
  await expect(page).toHaveURL(/view=jobs&company=Amazon/);
  await expect(page.getByRole('heading', {name: '大模型与算法岗位'})).toBeVisible();

  await tab.click();
  await page.getByRole('searchbox', {name: '搜索资料'}).fill('');
  await filters(page);
  await company.selectOption('公司未明确');
  await expect(page.getByRole('heading', {name: '该公司暂无收录'})).toBeVisible();
});

test('catalog search finds archived JDs and links to company interviews', async ({page}) => {
  await ready(page);
  await page.keyboard.press('ControlOrMeta+k');
  await page.getByRole('combobox', {name: '资料搜索', exact: true}).fill('JOB023');
  await page.getByRole('option', {name: /JOB023/}).click();
  const jd = page.getByRole('dialog');
  await expect(page).toHaveURL(/view=jobs&record=JOB023/);
  await expect(jd).toContainText('已结束');
  await jd.getByRole('button', {name: '查看字节跳动面经'}).click();
  await expect(jd).toBeHidden();
  await expect(page.locator('#tab-interviews')).toHaveAttribute('aria-selected', 'true');
  await expect(page.locator('#company-filter')).toHaveValue('字节');
});

test('trending keeps each reporting period separate and restores a filtered URL', async ({page}) => {
  await ready(page);
  await page.getByRole('link', {name: /GitHub 热榜/}).click();
  const rows = page.locator('#projects li:visible');
  await expect(rows).toHaveCount(trending.projects.length);
  const order = page.getByLabel('排序与周期');
  for (const period of ['daily', 'weekly', 'monthly']) {
    await order.selectOption(period);
    const expected = trending.projects.filter(p => p.placements[period])
      .sort((a, b) => b.placements[period].added - a.placements[period].added || b.stars - a.stars);
    await expect(rows).toHaveCount(expected.length);
    const actual = await rows.evaluateAll(items => items.map(item => item.querySelector('h2 a').href));
    expect(actual).toEqual(expected.map(p => 'https://github.com/' + p.repo));
  }
  await page.locator('label[for="tr-infra"]').click();
  const first = await rows.first().locator('h2 a').getAttribute('href');
  await page.getByLabel('搜索项目').fill(first.split('github.com/')[1]);
  await expect(rows).toHaveCount(1);
  await page.reload();
  await expect(rows).toHaveCount(1);
  await expect(rows.first().locator('h2 a')).toHaveAttribute('href', first);
  await expect(page.locator('#tr-infra')).toBeChecked();
  await expect(order).toHaveValue('monthly');
  await page.getByRole('button', {name: '重置'}).click();
  await expect(rows).toHaveCount(trending.projects.length);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
});

test('discussion board filters, bookmarks and restores a shared thread', async ({page}) => {
  await ready(page);
  await page.getByRole('link', {name: '逛话题'}).click();
  await expect(page.getByRole('tab', {name: /话题区/})).toHaveAttribute('aria-selected', 'true');
  await expect(page.getByRole('heading', {name: '算法圈话题'})).toBeVisible();
  await page.getByLabel('话题分类').selectOption('infra');
  await page.getByLabel('平台', {exact: true}).selectOption('V2EX');
  await page.getByRole('searchbox', {name: '搜索资料'}).fill('DSpine');
  const discussion = page.locator('.discussion-card');
  await expect(discussion).toHaveCount(1);
  await expect(discussion.getByRole('link', {name: '看原帖'})).toHaveAttribute('href', 'https://www.v2ex.com/t/1255433');
  await discussion.getByRole('button', {name: /^收藏/}).click();
  await page.getByRole('button', {name: /^只看我的收藏/}).click();
  await discussion.getByRole('button', {name: '讨论焦点'}).click();
  const reader = page.getByRole('dialog');
  await expect(reader.getByRole('heading', {name: '讨论焦点'})).toBeVisible();
  await expect(page).toHaveURL(/record=DISC005/);
  await page.reload();
  await expect(reader.getByRole('link', {name: '阅读原帖'})).toHaveAttribute('href', /v2ex\.com\/t\/1255433/);
  await expect(page.getByLabel('话题分类')).toHaveValue('infra');
  await expect(page.getByLabel('平台', {exact: true})).toHaveValue('V2EX');
  await reader.getByRole('button', {name: '关闭详情'}).click();
  await page.getByRole('button', {name: '打开资料搜索', exact: true}).click();
  await page.getByRole('combobox', {name: '资料搜索', exact: true}).fill('DISC002');
  await page.getByRole('option', {name: /DISC002/}).click();
  await expect(reader.getByRole('heading', {name: /Gemini 4 Neon 写代码/})).toBeVisible();
});

test('X frontiers link filters posts and keeps the question and author reply distinct', async ({page}) => {
  await ready(page, '/?view=discussions#library');
  const shortcuts = page.getByRole('navigation', {name: '话题快捷入口'});
  await shortcuts.getByRole('link', {name: 'X 前沿', exact: true}).click();
  await expect(page.getByLabel('话题分类')).toHaveValue('frontier');
  await page.getByRole('searchbox', {name: '搜索资料'}).fill('MCP');
  const card = page.locator('[data-record="DISC300"]');
  await expect(card.getByRole('link', {name: '看原帖'})).toHaveAttribute('href', 'https://x.com/yan5xu/status/2134976432480944478');
  await card.getByRole('button', {name: '讨论焦点'}).click();
  const reader = page.getByRole('dialog');
  await expect(reader.getByRole('link', {name: 'Jeff 的追问'})).toHaveAttribute('href', 'https://x.com/midshipman/status/2135471334255722924');
  await expect(reader.getByRole('link', {name: 'yan5xu 本人回复'})).toHaveAttribute('href', 'https://x.com/yan5xu/status/2135560888568730081');
  await expect(reader.getByText('已读公开摘录', {exact: true})).toBeVisible();
});

test('spotlight keeps the discussion, personal reply and independent evidence separate', async ({page}) => {
  const query = new URLSearchParams({view: 'discussions', discussion_category: 'spotlight', platform: '知乎', q: 'Alpöge'});
  await ready(page, '/?' + query + '#library');
  const card = page.locator('[data-record="DISC211"]');
  await expect(card.getByRole('link', {name: '看原帖'})).toHaveAttribute('href', 'https://www.zhihu.com/question/2116999105213884119');
  await card.getByRole('button', {name: '讨论焦点'}).click();
  const reader = page.getByRole('dialog');
  await expect(reader.getByRole('heading', {name: '核实情况'})).toBeVisible();
  await expect(reader.getByRole('link', {name: 'Alpöge 直接回复'})).toHaveAttribute('href', 'https://x.com/__alpoge__/status/2132615618272886987');
  await expect(reader.getByRole('list').getByRole('link', {name: /Sutherland/})).toHaveAttribute('href', 'https://github.com/AndrewVSutherland/alpoge-anon-claude');
  await expect(reader.getByText('12 月 18 日上榜', {exact: false})).toBeVisible();
});

test('people directory opens with the keyboard and keeps topic and profile links on reload', async ({page}) => {
  await ready(page);
  await page.getByRole('tab', {name: /^面经/}).focus();
  await page.keyboard.press('End');
  await expect(page.getByRole('tab', {name: /人物目录/})).toHaveAttribute('aria-selected', 'true');
  await expect(page).toHaveTitle(/^人物目录/);
  const shortcuts = page.getByRole('navigation', {name: '人物快捷入口'});
  await shortcuts.getByRole('link', {name: '计算机与 AI 基础'}).click();
  await expect(page.getByRole('heading', {name: /Alan Turing/})).toBeVisible();
  await shortcuts.getByRole('link', {name: '大模型人物', exact: true}).click();
  await expect(page).toHaveURL(/people_area=llm/);
  await expect(page.getByRole('heading', {name: /Alan Turing/})).toHaveCount(0);

  await filters(page);
  await page.getByRole('combobox', {name: '研究方向'}).selectOption('inference-systems');
  await page.getByRole('searchbox', {name: '搜索人物'}).fill('PagedAttention');
  const card = page.locator('.person-card');
  await expect(card).toHaveCount(1);
  await expect(card.getByRole('link', {name: /个人主页.*Woosuk Kwon/})).toHaveAttribute('href', 'https://woosuk.me/');
  await card.getByRole('button', {name: /代表作/}).click();
  await expect(page.getByRole('dialog').getByRole('link', {name: 'vLLM 原始论文'})).toHaveAttribute('href', 'https://arxiv.org/abs/2309.06180');
  await page.reload();
  await expect(page.getByRole('dialog').getByRole('heading', {name: /Woosuk Kwon/})).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
});

test('people directory filters by team and opens verified author and paper links', async ({page}) => {
  await ready(page, '/?view=people&people_area=llm&people_team=deepseek#library');
  const team = page.getByRole('combobox', {name: '按公司或实验室'});
  await expect(team).toHaveValue('deepseek');
  await expect(page.getByRole('heading', {name: /Daya Guo/})).toBeVisible();
  await expect(page.getByRole('heading', {name: /Shuai Bai/})).toHaveCount(0);
  await expect(page.getByRole('link', {name: 'GitHub 团队索引'})).toHaveAttribute('href', /\/docs\/people-by-team\.md$/);

  await team.selectOption('qwen');
  await expect(page).toHaveURL(/people_team=qwen/);
  await filters(page);
  await page.getByRole('searchbox', {name: '搜索人物'}).fill('白帅');
  const card = page.locator('.person-card');
  await expect(card).toHaveCount(1);
  await expect(card.getByRole('link', {name: /个人主页.*Shuai Bai/})).toHaveAttribute('href', 'https://shuaibai623.github.io/');
  await expect(card.getByRole('link', {name: /Google Scholar.*Shuai Bai/})).toHaveAttribute('href', 'https://scholar.google.com/citations?user=ylhI1JsAAAAJ');
  await card.getByRole('button', {name: /代表作/}).click();
  const detail = page.getByRole('dialog');
  await expect(detail.getByRole('link', {name: 'Qwen3-VL 技术报告'})).toHaveAttribute('href', 'https://arxiv.org/abs/2511.21631');
  await expect(detail.getByRole('link', {name: '阿里巴巴 / 通义千问', exact: true})).toHaveAttribute('href', /people_team=qwen/);
  await page.reload();
  await expect(team).toHaveValue('qwen');
  await expect(detail.getByRole('heading', {name: /Shuai Bai/})).toBeVisible();
});

test('people directory combines the sourced birth-year section with team filtering', async ({page}) => {
  await ready(page, '/?view=people&people_team=hunyuan&people_focus=nineties#library');
  const focus = page.getByRole('combobox', {name: '人物专题'});
  await expect(focus).toHaveValue('nineties');
  await expect(page.getByRole('heading', {name: /Shunyu Yao/})).toBeVisible();
  await expect(page.getByRole('heading', {name: /Xingwu Sun/})).toHaveCount(0);
  await page.getByRole('heading', {name: /Shunyu Yao/}).getByRole('button').click();
  const detail = page.getByRole('dialog');
  await expect(detail.getByText(/1998 年/)).toBeVisible();
  await expect(detail.getByRole('link', {name: '出生年份出处'})).toHaveAttribute('href', /^https:\/\//);
  await detail.getByRole('button', {name: '关闭详情'}).click();
  await focus.selectOption('leaders');
  await expect(page).toHaveURL(/people_focus=leaders/);
  await page.reload();
  await expect(focus).toHaveValue('leaders');
  await expect(page.getByRole('combobox', {name: '按公司或实验室'})).toHaveValue('hunyuan');
});

test('people research directions include primary and related profiles', async ({page}) => {
  await ready(page, '/?view=people&people_area=recommender-systems&q=PinSage#library');
  await expect(page.getByRole('heading', {name: 'Jure Leskovec'})).toBeVisible();
  await expect(page.getByRole('heading', {name: 'Rex Ying'})).toBeVisible();
  await filters(page);
  const area = page.getByRole('combobox', {name: '研究方向'});
  await expect(area).toHaveValue('recommender-systems');
  await area.selectOption('computer-vision');
  await page.getByRole('searchbox', {name: '搜索人物'}).fill('Kaiming He');
  await expect(page.getByRole('heading', {name: /Kaiming He/})).toBeVisible();
  await expect(page.getByRole('heading', {name: 'Rex Ying'})).toHaveCount(0);
  await page.reload();
  await expect(page.getByRole('heading', {name: /Kaiming He/})).toBeVisible();
});

test('domestic industry filters use the research area of the selected company', async ({page}) => {
  await ready(page, '/?view=people#library');
  await page.getByRole('link', {name: '国内公司 · 传统 AI', exact: true}).click();
  const focus = page.getByRole('combobox', {name: '人物专题'});
  await expect(focus).toHaveValue('domestic-industry');
  await filters(page);
  const area = page.getByRole('combobox', {name: '研究方向'});
  await area.selectOption('information-retrieval');
  const team = page.getByRole('combobox', {name: '按公司或实验室'});
  await team.selectOption('baidu-search');
  const search = page.getByRole('searchbox', {name: '搜索人物'});
  await search.fill('殷大伟');
  const profile = page.getByRole('heading', {name: /Dawei Yin/});
  await expect(profile).toBeVisible();
  await team.selectOption('jd');
  await expect(page.getByRole('heading', {name: '没有找到匹配的资料'})).toBeVisible();
  await area.selectOption('recommender-systems');
  await expect(profile).toBeVisible();
  await page.reload();
  await expect(focus).toHaveValue('domestic-industry');
  await expect(team).toHaveValue('jd');
  await expect(profile).toBeVisible();
});

test('domestic academic profiles can be filtered by university', async ({page}) => {
  await ready(page, '/?view=people#library');
  await page.getByRole('link', {name: '国内高校与科研院所', exact: true}).click();
  await expect(page.getByRole('combobox', {name: '人物专题'})).toHaveValue('domestic-academia');
  await page.getByRole('combobox', {name: '按公司或实验室'}).selectOption('hit-scir');
  await page.getByRole('searchbox', {name: '搜索人物'}).fill('刘挺');
  await expect(page.getByRole('heading', {name: /Ting Liu/})).toBeVisible();
  await expect(page.getByRole('link', {name: /刘挺/}).first()).toHaveAttribute('href', /^https:\/\//);
});

test('domestic enterprise publication profiles keep the company and primary sources', async ({page}) => {
  await ready(page, '/?view=people&people_focus=domestic-publications&people_team=alibaba-company#library');
  await expect(page.getByRole('combobox', {name: '人物专题'})).toHaveValue('domestic-publications');
  const team = page.getByRole('combobox', {name: '按公司或实验室'});
  await expect(team).toHaveValue('alibaba-company');
  const first = page.locator('.person-card').first();
  await expect(first.getByRole('link', {name: /学术作者页/})).toHaveAttribute('href', /^https:\/\/openalex\.org\/A\d+$/);
  await first.getByRole('button', {name: /代表作/}).click();
  const detail = page.getByRole('dialog');
  await expect(detail.getByText(/论文署名机构为 阿里巴巴/)).toBeVisible();
  await expect(detail.getByRole('link', {name: '团队或任职出处'})).toHaveAttribute('href', /^https:\/\/openalex\.org\/W\d+$/);
  await page.reload();
  await expect(detail).toBeVisible();
  await expect(team).toHaveValue('alibaba-company');
});

test('domestic academic publication profiles appear under the university and academic focus', async ({page}) => {
  await ready(page, '/?view=people&people_focus=domestic-academia&people_team=tsinghua-university#library');
  const focus = page.getByRole('combobox', {name: '人物专题'});
  await expect(focus).toHaveValue('domestic-academia');
  await expect(page.getByRole('combobox', {name: '按公司或实验室'})).toHaveValue('tsinghua-university');
  await page.locator('.person-card').first().getByRole('button', {name: /代表作/}).click();
  const detail = page.getByRole('dialog');
  await expect(detail.getByText(/论文署名机构为 清华大学/)).toBeVisible();
  await expect(detail.getByRole('link', {name: '团队或任职出处'})).toHaveAttribute('href', /^https:\/\/openalex\.org\/W\d+$/);
  await detail.getByRole('button', {name: '关闭详情'}).click();
  await focus.selectOption('domestic-publications');
  await expect(page.getByRole('heading', {name: '没有找到匹配的资料'})).toBeVisible();
});

test('overseas publication profiles open under their company and university filters', async ({page}) => {
  const focus = page.getByRole('combobox', {name: '人物专题'});
  const team = page.getByRole('combobox', {name: '按公司或实验室'});
  const detail = page.getByRole('dialog');
  for (const [section, institution, label] of [
    ['international-publications', 'google', 'Google'],
    ['international-academia', 'stanford-university', '斯坦福大学'],
  ]) {
    await ready(page, '/?view=people&people_focus=' + section + '&people_team=' + institution + '#library');
    await expect(focus).toHaveValue(section);
    await expect(team).toHaveValue(institution);
    await page.locator('.person-card').first().getByRole('button', {name: /代表作/}).click();
    await expect(detail.getByText(new RegExp('机构为 ' + label))).toBeVisible();
    await expect(detail.locator('a.secondary-button').first()).toHaveAttribute('href', /^https:\/\//);
  }
});

test('domestic leadership profiles can be found by a representative work and expose sources', async ({page}) => {
  await ready(page, '/?view=people#library');
  await page.getByRole('link', {name: '国内领军人物', exact: true}).click();
  await expect(page.getByRole('combobox', {name: '人物专题'})).toHaveValue('domestic-leaders');
  await page.getByRole('searchbox', {name: '搜索人物'}).fill('Deep Learning Face Representation by Joint Identification');
  await page.getByRole('heading', {name: /汤晓鸥/}).getByRole('button').click();
  const profile = page.getByRole('dialog');
  await expect(profile.getByRole('heading', {name: '研究方向'})).toBeVisible();
  await expect(profile.getByRole('heading', {name: '主要代表作'})).toBeVisible();
  await expect(profile.getByRole('link', {name: 'Deep Learning Face Representation by Joint Identification-Verification'}))
    .toHaveAttribute('href', 'https://arxiv.org/abs/1406.4773');
  await expect(profile.getByRole('heading', {name: '履历亮点'})).toBeVisible();
  await expect(profile.getByRole('link', {name: /履历出处/}).first()).toHaveAttribute('href', /ie\.cuhk\.edu\.hk\/in-memory/);
  await page.reload();
  await expect(profile.getByRole('heading', {name: /汤晓鸥/})).toBeVisible();
});

test('the domestic company directory finds Sun Tianxiang by Chinese name and retains sourced roles', async ({page}) => {
  await ready(page, '/?view=people&people_team=baidu-company&people_focus=domestic-internet&q=%E5%AD%99%E5%A4%A9%E7%A5%A5#library');
  await expect(page.getByRole('combobox', {name: '人物专题'})).toHaveValue('domestic-internet');
  await expect(page.locator('.person-card')).toHaveCount(1);
  await page.getByRole('heading', {name: /孙天祥/}).getByRole('button').click();
  const profile = page.getByRole('dialog');
  await expect(profile.getByRole('heading', {name: '公司经历与来源'})).toBeVisible();
  await expect(profile.getByRole('link', {name: '公司经历出处'}))
    .toHaveAttribute('href', 'https://m.thepaper.cn/newsDetail_forward_33495914');
  await expect(profile.getByRole('link', {name: '复旦大学对 MOSS 和读博经历的访谈'}))
    .toHaveAttribute('href', /^https:\/\/news\.fudan\.edu\.cn\//);
  await expect(profile.getByRole('link', {name: /Google Scholar/}))
    .toHaveAttribute('href', 'https://scholar.google.com/citations?user=puHFkM0AAAAJ');
  await expect(profile.getByRole('link', {name: '百度 / Baidu', exact: true})).toBeVisible();
  await expect(profile.getByRole('link', {name: /字节跳动/})).toHaveCount(0);
  await expect(page).toHaveURL(/record=PPL4306/);
});

test('embedded data works when all data-file requests fail', async ({page}) => {
  let dataRequests = 0;
  await page.route('**/data/*.json*', route => { dataRequests++; return route.abort(); });
  await ready(page);
  await page.getByRole('tab', {name: /专题题解/}).click();
  await expect(page.locator('.record-card')).toHaveCount(12);
  await page.locator('.record-title').first().click();
  await expect(page.locator('#detail-content .markdown')).toBeVisible();
  expect(dataRequests).toBe(0);
});

test('missing embedded catalog shows an actionable error then recovers on retry', async ({page}) => {
  await withoutEmbeddedData(page, ['initial-catalog']);
  let attempts = 0;
  await page.route('**/data/catalog.json*', route => {
    attempts++;
    return attempts <= 3 ? route.fulfill({status: 503, body: 'Unavailable'}) : route.continue();
  });
  await page.goto('/');
  await expect(page.getByRole('heading', {name: '资料暂时没加载出来'})).toBeVisible();
  expect(attempts).toBe(3);
  await page.getByRole('button', {name: '重新载入', exact: true}).click();
  await expect(page.locator('.record-card')).toHaveCount(12);
  await expect(page.locator('#results')).toHaveAttribute('aria-busy', 'false');
  expect(attempts).toBe(4);
});

test('a delayed question request cannot replace a newer resource navigation', async ({page}) => {
  await withoutEmbeddedData(page, ['initial-questions']);
  let release;
  const held = new Promise(resolve => { release = resolve; });
  await page.route('**/data/questions.json*', async route => { await held; await route.continue(); });
  await ready(page);
  const requested = page.waitForRequest('**/data/questions.json*');
  await page.getByRole('tab', {name: /专题题解/}).click();
  await requested;
  await page.getByRole('tab', {name: /参考资料/}).click();
  await expect(page.locator('#results')).toHaveAttribute('aria-labelledby', 'tab-resources');
  const response = page.waitForResponse('**/data/questions.json*');
  release();
  await response;
  await expect(page.locator('#results-status')).toContainText('份参考资料');
  await expect(page.locator('.record-card').first().locator('.read-source')).toHaveText('打开资料');
  await expect(page).toHaveURL(/view=resources/);
});

test('changing a filter preserves search input before its debounce fires', async ({page}) => {
  await ready(page);
  await filters(page);
  await page.locator('#search-input').evaluate(input => {
    input.value = 'CUDA';
    input.dispatchEvent(new Event('input', {bubbles: true}));
    const company = document.querySelector('#company-filter');
    company.value = '阿里';
    company.dispatchEvent(new Event('change', {bubbles: true}));
  });
  await page.waitForTimeout(250); // Verify the cancelled timer cannot undo the combined state.
  await expect(page.locator('#search-input')).toHaveValue('CUDA');
  await expect(page).toHaveURL(/q=CUDA/);
  await expect(page.locator('#company-filter')).toHaveValue('阿里');
  await expect(page.locator('[data-record="INT502"]')).toBeVisible();
  await expect(page.locator('[data-record="INT503"]')).toHaveCount(0);
});

test('reset cancels an in-flight search debounce instead of reviving it', async ({page}) => {
  await ready(page);
  await filters(page);
  await page.locator('#search-input').fill('CUDA');
  // Dispatch reset in the same browser turn as input, before the 150 ms debounce.
  // This reproduces fast users and programmatic assistive input deterministically.
  await page.locator('#search-input').evaluate(input => {
    input.value = 'stale-search-that-must-not-return';
    input.dispatchEvent(new Event('input', {bubbles: true}));
    document.querySelector('#reset-filters').click();
  });
  await page.waitForTimeout(250); // Must cross the pending debounce deadline.
  await expect(page.locator('#search-input')).toHaveValue('');
  await expect(page).not.toHaveURL(/q=/);
  await expect(page.locator('.record-card')).toHaveCount(12);
});

test('theme and mobile filter controls work without horizontal overflow', async ({page, isMobile}) => {
  await ready(page);
  await page.locator('#theme-toggle').click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
  if (isMobile) {
    await expect(page.locator('#company-filter')).not.toBeVisible();
    await page.locator('#filter-toggle').click();
    await expect(page.locator('#filter-toggle')).toHaveAttribute('aria-expanded', 'true');
    await expect(page.locator('#company-filter')).toBeVisible();
    await page.locator('#filter-toggle').click();
    await expect(page.locator('#company-filter')).not.toBeVisible();
  }
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
  await expect(page.locator('#analytics-state')).toHaveText('本地预览不计入访问统计');
});

test('company shortcuts and direction cards lead to the correct collection', async ({page}) => {
  await ready(page);
  await page.locator('#quick-companies').click();
  await page.locator('#company-quick [data-company="阿里"]').click();
  await expect(page.locator('#company-filter')).toHaveValue('阿里');
  await expect(page.locator('#company-quick [data-company="阿里"]')).toHaveAttribute('aria-pressed', 'true');
  const ids = await page.locator('.record-card').evaluateAll(cards => cards.map(card => card.dataset.record));
  await page.locator('.record-title').first().click();
  await expect(page.locator('#reader-prev')).toBeDisabled();
  await expect(page.locator('#reader-position')).toHaveText(/^1 \/ \d+$/);
  await page.locator('#reader-next').click();
  await expect(page.locator('#detail-dialog')).toHaveAttribute('data-record', ids[1]);
  await expect(page).toHaveURL(new RegExp('record=' + ids[1]));
  await page.locator('#reader-prev').click();
  await expect(page.locator('#detail-dialog')).toHaveAttribute('data-record', ids[0]);
  await page.locator('#close-detail').click();
  await page.locator('[data-explore="rag"]').click();
  await expect(page).toHaveURL(/collection=rag/);
  await expect(page.locator('#company-filter')).toHaveValue('');
  await expect(page.locator('.record-card').first()).toBeVisible();
});

test('keyboard catalog search crosses content types and opens a shareable answer', async ({page}) => {
  await ready(page);
  await page.keyboard.press('ControlOrMeta+k');
  const command = page.getByRole('dialog', {name: '资料搜索', exact: true});
  await expect(command).toBeVisible();
  await expect(command.getByRole('button', {name: '关闭资料搜索', exact: true})).toBeVisible();
  const search = page.getByRole('combobox', {name: '资料搜索', exact: true});
  await search.fill('R05');
  await expect(page.locator('.command-hit').first()).toHaveAttribute('data-command-record', 'R05');
  await search.press('Enter');
  await expect(page.locator('#command-dialog')).not.toBeVisible();
  await expect(page.locator('#detail-dialog')).toHaveAttribute('data-record', 'R05');
  await expect(page.locator('#detail-content .markdown')).toContainText('RRF');
  await expect(page).toHaveURL(/view=questions/);
  await expect(page).toHaveURL(/record=R05/);
  await page.locator('#close-detail').click();
  await page.locator('#command-open').click();
  await search.fill('INT502');
  await search.press('ArrowDown');
  await search.press('Enter');
  await expect(page.locator('#detail-dialog')).toHaveAttribute('data-record', 'INT502');
  await expect(page.locator('#detail-kicker')).toContainText('面经');
});

test('compact reading preferences persist and empty catalog search can be dismissed', async ({page}) => {
  await ready(page);
  await page.locator('#layout-compact').click();
  await page.reload();
  await expect(page.locator('#results')).toHaveAttribute('data-layout', 'compact');
  await expect(page.locator('#layout-compact')).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('.record-card')).toHaveCount(12);
  await page.locator('#command-open').click();
  const search = page.getByRole('combobox', {name: '资料搜索', exact: true});
  await search.fill('no-record-matches-this-123456');
  await expect(page.locator('.command-empty')).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1)).toBe(true);
  await search.press('Escape');
  await expect(page.locator('#command-dialog')).not.toBeVisible();
  await expect(page.locator('.record-card')).toHaveCount(12);
});

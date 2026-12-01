import {test, expect} from '@playwright/test';

test.beforeEach(async ({context, baseURL}) => {
  await context.route('**/*', route => {
    return new URL(route.request().url()).origin === baseURL ? route.continue() : route.abort();
  });
});

for (const width of [320, 600, 768, 900, 1024]) {
  test(`homepage header and catalog tabs fit at ${width}px`, async ({page}) => {
    await page.setViewportSize({width, height: 820});
    await page.goto('/');
    await expect(page.locator('#results')).toHaveAttribute('aria-busy', 'false');

    const sizes = await page.evaluate(() => {
      const selectors = ['.site-header', '.header-inner', '.library-tabs', '.tab-buttons'];
      const viewport = document.documentElement.clientWidth;
      const documentOverflow = document.documentElement.scrollWidth - viewport;
      const containers = Object.fromEntries(selectors.map(selector => {
        const element = document.querySelector(selector);
        const {left, right} = element.getBoundingClientRect();
        return [selector, Math.max(-left, right - viewport, element.scrollWidth - element.clientWidth)];
      }));
      return {document: documentOverflow, ...containers};
    });
    for (const [area, overflow] of Object.entries(sizes)) {
      expect(overflow, `${area} overflows by ${overflow}px`).toBeLessThanOrEqual(1);
    }
  });
}

const destinations = [
  ['资料库', '/'],
  ['团队与技术', '/technology.html'],
  ['岗位备战', '/preparation.html'],
  ['面试实战', '/career.html'],
];

test('each hub exposes the same navigation and names its current page', async ({page}) => {
  for (const [active, path] of destinations.slice(1)) {
    await page.goto(path);
    const nav = page.getByRole('navigation', {name: '站点导航', exact: true});
    await expect(nav).toBeVisible();
    await expect(nav.getByRole('link')).toHaveText(destinations.map(([name]) => name));
    for (const [name, destination] of destinations) {
      const link = nav.getByRole('link', {name, exact: true});
      await expect(link).toBeVisible();
      expect(new URL(await link.getAttribute('href'), page.url()).pathname).toBe(destination);
    }
    await expect(nav.getByRole('link', {name: active, exact: true})).toHaveAttribute('aria-current', 'page');
    await expect(nav.locator('[aria-current="page"]')).toHaveCount(1);
  }
});

async function expectScrolledTo(locator) {
  await expect(locator).toBeVisible();
  await expect.poll(() => locator.evaluate(element => {
    const {top} = element.getBoundingClientRect();
    const headerBottom = document.querySelector('.site-header').getBoundingClientRect().bottom;
    return window.scrollY > 0 && top >= headerBottom - 1 && top < window.innerHeight / 2;
  })).toBe(true);
}

test('direct links bring the chosen case and job route into view', async ({page}) => {
  await page.setViewportSize({...page.viewportSize(), height: 560});
  await page.goto('/technology.html?module=cases&record=case-vllm-paged-attention');
  const caseHeading = page.locator('#technology-results [data-record="case-vllm-paged-attention"] h3');
  await expectScrolledTo(caseHeading);

  await page.goto('/preparation.html?job=JOB001');
  await expect(page.getByLabel('选择一条 JD', {exact: true})).toHaveValue('JOB001');
  await expectScrolledTo(page.locator('#preparation-content .prep-heading h2'));
});

test('the preparation route starts a mock interview for its selected direction and stage', async ({page}) => {
  await page.goto('/preparation.html?direction=search&stage=experienced');
  const mock = page.getByRole('link', {name: '按方向练模拟面试', exact: true});
  await expect(mock).toBeVisible();
  await expect(mock).toHaveAttribute('href', /[?&]mode=experienced(?:[&#]|$)/);
  await page.getByLabel('备战阶段', {exact: true}).selectOption('campus');
  const target = new URL(await mock.getAttribute('href'), page.url());
  expect(target.pathname).toBe('/career.html');
  expect(Object.fromEntries(target.searchParams)).toEqual({module: 'mock', direction: 'search', mode: 'campus'});

  await mock.click();
  await expect(page.getByLabel('岗位方向', {exact: true})).toHaveValue('search');
  await expect(page.getByLabel('练习版本', {exact: true})).toHaveValue('campus');
});

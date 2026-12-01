const THEME_KEY = 'llm-interview-warehouse:theme';

export function applyStoredTheme() {
  try {
    if (localStorage.getItem(THEME_KEY) === 'light') {
      document.documentElement.dataset.theme = 'light';
      document.querySelector('meta[name="theme-color"]').content = '#f2f5ff';
    }
  } catch { /* The default theme also works without local storage. */ }
}

export function revealHubResult(target) {
  // Fragments and history restoration are handled by the browser.
  if (!target || location.hash || performance.getEntriesByType('navigation')[0]?.type === 'back_forward') return;
  target.scrollIntoView({block: 'start', behavior: 'instant'});
}

const root = document.documentElement;
const KEY = 'genix-theme';
const buttons = document.querySelectorAll('[data-theme-toggle]');

function apply(theme) {
  root.dataset.theme = theme;
  document.querySelector('meta[name="theme-color"]').content = theme === 'light' ? '#F6F6F9' : '#0B0D14';
  buttons.forEach((b) => b.setAttribute('aria-pressed', String(theme === 'dark')));
}

const saved = () => {
  try { return localStorage.getItem(KEY); } catch { return null; }
};

apply(root.dataset.theme);

buttons.forEach((button) =>
  button.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    apply(next);
    try { localStorage.setItem(KEY, next); } catch {}
  }),
);

// Follow the system until the visitor picks a theme.
matchMedia('(prefers-color-scheme: light)').addEventListener('change', (e) => {
  if (!saved()) apply(e.matches ? 'light' : 'dark');
});

// Keep other open tabs in step.
addEventListener('storage', (e) => {
  if (e.key === KEY && e.newValue) apply(e.newValue);
});

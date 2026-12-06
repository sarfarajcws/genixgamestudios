const button = document.querySelector('[data-menu-button]');
const menu = document.querySelector('[data-menu]');
const header = button?.closest('header');

if (button && menu) {
  const setOpen = (open) => {
    menu.hidden = !open;
    button.setAttribute('aria-expanded', String(open));
    button.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    button.querySelector('[data-menu-open]').hidden = open;
    button.querySelector('[data-menu-close]').hidden = !open;
  };

  button.addEventListener('click', () => setOpen(menu.hidden));
  menu.addEventListener('click', (e) => e.target.closest('a') && setOpen(false));
  document.addEventListener('click', (e) => !menu.hidden && !header.contains(e.target) && setOpen(false));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !menu.hidden) {
      setOpen(false);
      button.focus();
    }
  });
  // Close when keyboard focus leaves the header, or when the layout becomes desktop.
  header.addEventListener('focusout', (e) => e.relatedTarget && !header.contains(e.relatedTarget) && setOpen(false));
  matchMedia('(min-width: 1024px)').addEventListener('change', (e) => e.matches && setOpen(false));
}

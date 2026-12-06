const dialog = document.querySelector('[data-lightbox]');
const shots = [...document.querySelectorAll('[data-gallery] [data-shot]')];

if (dialog && shots.length && typeof dialog.showModal === 'function') {
  const large = dialog.querySelector('[data-large]');
  const position = dialog.querySelector('[data-position]');
  let index = 0;

  const show = (i) => {
    index = (i + shots.length) % shots.length;
    delete large.dataset.failed;
    large.src = shots[index].href;
    large.alt = shots[index].querySelector('img').alt;
    position.textContent = `${index + 1} / ${shots.length}`;
  };

  shots.forEach((shot, i) =>
    shot.addEventListener('click', (e) => {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      show(i);
      dialog.showModal();
    }),
  );

  dialog.querySelector('[data-close]').addEventListener('click', () => dialog.close());
  dialog.querySelectorAll('[data-step]').forEach((b) => b.addEventListener('click', () => show(index + Number(b.dataset.step))));
  dialog.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });
  dialog.addEventListener('click', (e) => e.target === dialog && dialog.close());
}

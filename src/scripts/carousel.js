document.querySelectorAll('[data-carousel]').forEach((carousel) => {
  const track = carousel.querySelector('[data-track]');
  const prev = carousel.querySelector('[data-prev]');
  const next = carousel.querySelector('[data-next]');
  const dots = [...carousel.querySelectorAll('[data-dot]')];
  const count = track.children.length;
  let index = 0;

  const update = (i) => {
    index = i;
    dots.forEach((dot, n) => dot.setAttribute('aria-current', String(n === i)));
    if (prev) prev.disabled = i === 0;
    if (next) next.disabled = i === count - 1;
  };

  const go = (i) => {
    const target = Math.max(0, Math.min(count - 1, i));
    update(target);
    track.scrollTo({ left: target * track.clientWidth });
    // Motion is smooth unless the visitor asked for less of it (see CSS).
  };

  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) track.style.scrollBehavior = 'smooth';

  prev?.addEventListener('click', () => go(index - 1));
  next?.addEventListener('click', () => go(index + 1));
  dots.forEach((dot, i) => dot.addEventListener('click', () => go(i)));
  track.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    e.preventDefault();
    go(index + (e.key === 'ArrowRight' ? 1 : -1));
  });

  // Keep dots in step with swiping.
  let timer;
  track.addEventListener('scroll', () => {
    clearTimeout(timer);
    timer = setTimeout(() => update(Math.round(track.scrollLeft / track.clientWidth)), 90);
  }, { passive: true });
  addEventListener('resize', () => track.scrollTo({ left: index * track.clientWidth, behavior: 'instant' }));
});

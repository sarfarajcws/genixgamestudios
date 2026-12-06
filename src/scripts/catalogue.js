const form = document.querySelector('[data-filters]');

if (form) {
  const search = form.elements.namedItem('q');
  const status = form.elements.namedItem('status');
  const genreButtons = [...form.querySelectorAll('[data-genre]')];
  const cards = [...document.querySelectorAll('[data-game]')];
  const count = document.querySelector('[data-count]');
  const empty = document.querySelector('[data-empty]');
  let genre = '';

  const selectGenre = (value) => {
    genre = genreButtons.some((b) => b.dataset.genre === value) ? value : '';
    genreButtons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.genre === genre)));
  };

  const filter = () => {
    const query = search.value.trim().toLowerCase();
    let shown = 0;
    cards.forEach((card) => {
      const match =
        (!query || card.dataset.title.includes(query)) &&
        (!genre || card.dataset.genreValue === genre) &&
        (!status.value || card.dataset.status === status.value);
      card.hidden = !match;
      if (match) shown += 1;
    });
    count.textContent = `${shown} ${shown === 1 ? 'game' : 'games'}`;
    empty.hidden = shown > 0;

    // Filters live in the address bar so a filtered view can be shared.
    const params = new URLSearchParams();
    if (query) params.set('q', search.value.trim());
    if (genre) params.set('genre', genre);
    if (status.value) params.set('status', status.value);
    history.replaceState(null, '', params.size ? `?${params}` : location.pathname);
  };

  const initial = new URLSearchParams(location.search);
  search.value = initial.get('q') || '';
  status.value = initial.get('status') || '';
  if (status.selectedIndex < 0) status.value = '';
  selectGenre(initial.get('genre') || '');
  if (cards.length) filter();

  form.addEventListener('submit', (e) => e.preventDefault());
  search.addEventListener('input', filter);
  status.addEventListener('change', filter);
  genreButtons.forEach((b) => b.addEventListener('click', () => { selectGenre(b.dataset.genre); filter(); }));
  document.querySelector('[data-clear]')?.addEventListener('click', () => {
    search.value = '';
    status.value = '';
    selectGenre('');
    filter();
    search.focus();
  });
}

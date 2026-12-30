(() => {
  const input = document.querySelector('#topic-search');
  if (!input) return;
  const cards = [...document.querySelectorAll('[data-topic]')];
  const status = document.querySelector('#search-status');
  const update = () => {
    const query = input.value.toLowerCase().trim();
    let count = 0;
    cards.forEach(card => {
      const match = query.split(/\s+/).every(word => card.textContent.toLowerCase().includes(word));
      card.hidden = !match;
      if (match) count++;
    });
    status.textContent = query ? (count ? `${count} matching ${count === 1 ? 'guide' : 'guides'}` : 'No matching topics. Try another keyword or contact support.') : '';
  };
  input.addEventListener('input', update);
  update();
})();

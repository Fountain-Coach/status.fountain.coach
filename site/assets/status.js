(() => {
  const root = document.documentElement;
  const theme = document.querySelector('.semantic-controls .theme-toggle');
  const toggle = document.querySelector('.semantic-controls .nav-toggle');
  const rail = document.querySelector('.site-rail');
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  const choices = ['system', 'light', 'dark'];
  let choice = 'system';
  try { const saved = localStorage.getItem('fountain-status-theme'); if (choices.includes(saved)) choice = saved; } catch (_) {}
  function applyTheme() {
    if (choice === 'system') delete root.dataset.theme; else root.dataset.theme = choice;
    const active = choice === 'system' ? (system.matches ? 'dark' : 'light') : choice;
    if (theme) { theme.textContent = 'Theme: ' + choice; theme.setAttribute('aria-label', 'Colour theme: ' + choice + '. Activate to change.'); }
    document.querySelectorAll('[data-theme-image-dark][data-theme-image-light]').forEach(image => {
      image.src = active === 'dark' ? image.dataset.themeImageDark : image.dataset.themeImageLight;
    });
  }
  if (theme) theme.addEventListener('click', () => {
    choice = choices[(choices.indexOf(choice) + 1) % choices.length];
    try { localStorage.setItem('fountain-status-theme', choice); } catch (_) {}
    applyTheme();
  });
  system.addEventListener?.('change', applyTheme);
  applyTheme();
  if (toggle && rail) {
    root.classList.add('status-js');
    toggle.addEventListener('click', () => { const open = rail.classList.toggle('open'); toggle.setAttribute('aria-expanded', String(open)); });
  }
})();

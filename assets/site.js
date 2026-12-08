(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile menu
  const btn = document.querySelector('.menu-btn'), menu = document.getElementById('menu');
  if (btn) btn.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });

  // Live units counter (home page)
  const el = document.getElementById('count');
  if (el) {
    const perSec = 160e6 / (365 * 24 * 3600), t0 = performance.now(), fmt = new Intl.NumberFormat('en-US');
    const tick = () => { el.textContent = fmt.format(Math.floor((performance.now() - t0) / 1000 * perSec)); };
    tick(); setInterval(tick, 200);
  }

  // Showreel autoplay (muted)
  const reel = document.getElementById('reel');
  if (reel && !reduce) reel.play().catch(() => {});

  // Film player
  const dlg = document.getElementById('player');
  if (dlg) {
    const v = dlg.querySelector('video'), t = dlg.querySelector('h3');
    const close = () => { v.pause(); v.removeAttribute('src'); v.load(); if (dlg.open) dlg.close(); };
    document.querySelectorAll('[data-film]').forEach(b => b.addEventListener('click', () => {
      if (reel) reel.pause();
      t.textContent = b.dataset.title;
      v.poster = b.dataset.poster; v.src = b.dataset.film;
      dlg.showModal(); v.play().catch(() => {});
    }));
    dlg.querySelector('.close').addEventListener('click', close);
    dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
    dlg.addEventListener('close', () => v.pause());
  }

  // Image viewer
  const lb = document.getElementById('lightbox');
  if (lb) {
    const img = lb.querySelector('img'), cap = lb.querySelector('h3');
    document.querySelectorAll('[data-full]').forEach(b => b.addEventListener('click', () => {
      img.src = b.dataset.full; img.alt = b.dataset.cap; cap.textContent = b.dataset.cap;
      lb.showModal();
    }));
    lb.querySelector('.close').addEventListener('click', () => lb.close());
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
  }

  // Copy email
  const copy = document.getElementById('copy');
  if (copy) copy.addEventListener('click', () => {
    const txt = document.getElementById('email').textContent.trim();
    navigator.clipboard.writeText(txt).then(() => {
      copy.textContent = 'Email copied';
      setTimeout(() => { copy.textContent = 'Copy email'; }, 1800);
    }, () => { location.href = 'mailto:' + txt; });
  });
})();

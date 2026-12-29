// Pull-apart scenes: each robot is 24 frames, chosen by how far its section has scrolled.
{
  const FRAMES = 24;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const scenes = [...document.querySelectorAll('canvas[data-pull]')].map(canvas => ({
    canvas, ctx: canvas.getContext('2d'), run: canvas.closest('.run'),
    frames: [], at: 0, shown: null, near: false
  }));

  const load = s => {
    if (s.frames.length) return;
    for (let i = 0; i < FRAMES; i++) {
      const img = new Image();
      img.onload = () => { img.ready = true; s.shown = null; wake(); };
      img.src = `assets/pull/${s.canvas.dataset.pull}/${String(i).padStart(2, '0')}.webp`;
      s.frames.push(img);
    }
  };

  // Whole at first, then apart, with a pause at each end so both states can be seen.
  const target = s => {
    const box = s.run.getBoundingClientRect();
    const p = -box.top / (box.height - innerHeight);
    return Math.min(1, Math.max(0, (p - 0.08) / 0.74)) * (FRAMES - 1);
  };

  let queued = false;
  const wake = () => { if (!queued) { queued = true; requestAnimationFrame(tick); } };
  const tick = () => {
    queued = false;
    for (const s of scenes) {
      if (!s.near) continue;
      const goal = target(s), gap = goal - s.at;
      if (calm || Math.abs(gap) < 0.05) s.at = goal;
      else { s.at += gap * 0.2; wake(); }
      const want = Math.round(s.at);
      // Use the closest frame that has arrived, so a slow connection still shows something.
      let img = null;
      for (let d = 0; d < FRAMES && !img; d++)
        img = [s.frames[want - d], s.frames[want + d]].find(f => f && f.ready) || null;
      if (!img || img === s.shown) continue;
      s.ctx.clearRect(0, 0, s.canvas.width, s.canvas.height);
      s.ctx.drawImage(img, 0, 0, s.canvas.width, s.canvas.height);
      s.shown = img;
    }
  };

  const watcher = new IntersectionObserver(entries => {
    for (const e of entries) {
      const s = scenes.find(x => x.run === e.target);
      s.near = e.isIntersecting;
      if (s.near) load(s);
    }
    wake();
  }, { rootMargin: '120% 0px' });
  scenes.forEach(s => watcher.observe(s.run));
  addEventListener('scroll', wake, { passive: true });
  addEventListener('resize', wake);

  // Bench cards: swap the studio picture for the animation and back.
  for (const button of document.querySelectorAll('.bench button')) {
    button.addEventListener('click', () => {
      const img = button.closest('li').querySelector('img');
      const on = button.getAttribute('aria-pressed') !== 'true';
      img.src = on ? img.dataset.move : img.dataset.still;
      button.setAttribute('aria-pressed', on);
      button.textContent = on ? 'Back to the picture' : button.dataset.on;
      button.removeAttribute('aria-label');
    });
  }
}

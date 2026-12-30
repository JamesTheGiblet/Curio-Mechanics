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
      img.classList.toggle('moving', on);
      img.src = on ? img.dataset.move : img.dataset.still;
      button.setAttribute('aria-pressed', on);
      button.textContent = on ? 'Back to the picture' : button.dataset.on;
      button.removeAttribute('aria-label');
    });
  }
}

// Roaming robots: copters in the hero, runners between sections, and a crowd that hops.
{
  const root = document.documentElement;
  const hero = document.querySelector('.hero');
  const sky = hero.querySelector('.sky');
  const button = document.getElementById('motion');
  const still = name => `assets/roam/${name}-still.webp`;
  const moving = name => `assets/roam/${name}.webp`;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const pointer = { x: -9999, y: -9999 };
  let playing = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  let last = 0, clock = 0, frame = 0, nextHop = 2;

  // Each copter follows its own slow loop: centre, reach, speed and starting point.
  const paths = {
    vesper: { cx: .60, rx: .33, cy: .30, ry: .20, a: .31, b: .47, p: .6 },
    tumble: { cx: .50, rx: .40, cy: .33, ry: .17, a: .23, b: .39, p: 2.4 },
    zephyr: { cx: .55, rx: .42, cy: .26, ry: .18, a: .37, b: .29, p: 4.1 },
    wriggle: { cx: .52, rx: .41, cy: .36, ry: .16, a: .43, b: .53, p: 5.3 }
  };
  const flyers = [...sky.children].map(img => ({
    img, path: paths[img.dataset.roam], dx: 0, dy: 0, face: 1, x: null, y: null
  }));

  // stride: body lengths covered in one second of the walk or ride cycle, so feet and wheels don't skid.
  const habits = {
    scuttle: { stride: .72, rest: [.4, 1.5], dash: [1.2, 3.5], turn: .35 },
    mochi: { stride: 1.5, rest: [.8, 2.2], dash: [1.5, 4], turn: .3 },
    loco: { stride: .5, rest: [.5, 1.2], dash: [7, 14], turn: 0, oneWay: true },
    rumble: { stride: 2.1, rest: [.6, 1.4], dash: [2.5, 6], turn: .15 }
  };
  const between = ([a, b]) => a + Math.random() * (b - a);
  const runners = [...document.querySelectorAll('.track')].map(track => ({
    track, img: track.firstElementChild, name: track.dataset.run, habit: habits[track.dataset.run],
    x: innerWidth * .12, dir: 1, moving: false, timer: .3, panic: 0
  }));
  // The train only goes forwards, which is to the left. It leaves one side and comes back on the other.
  for (const r of runners) if (r.habit.oneWay) { r.x = innerWidth * .45; r.dir = -1; }

  const visible = new Set();
  const seen = new IntersectionObserver(entries => {
    for (const e of entries) e.isIntersecting ? visible.add(e.target) : visible.delete(e.target);
    start();
  });
  seen.observe(hero);
  runners.forEach(r => seen.observe(r.track));

  const heading = hero.querySelector('h1');
  const fly = (f, dt) => {
    const W = hero.clientWidth, H = Math.min(hero.clientHeight * (W < 860 ? .9 : 1), W * (W < 860 ? 1.1 : .7)), p = f.path;
    const w = f.img.offsetWidth, h = f.img.offsetHeight, box = hero.getBoundingClientRect();
    const x = W * (p.cx + p.rx * Math.sin(clock * p.a + p.p));
    const y = H * (p.cy + p.ry * Math.sin(clock * p.b + p.p * 1.7)) + Math.sin(clock * 2.1 + p.p) * 5;
    // Dodge the cursor, then drift back.
    const ax = x + f.dx - (pointer.x - box.left), ay = y + f.dy - (pointer.y - box.top);
    const d = Math.hypot(ax, ay), reach = Math.max(130, w);
    if (d < reach) {
      f.dx += (ax / (d || 1)) * (reach - d) * 7 * dt;
      f.dy += (ay / (d || 1)) * (reach - d) * 7 * dt;
    }
    // Keep the copters from sitting on top of each other.
    for (const o of flyers) {
      if (o === f || o.x === null) continue;
      const ox = x + f.dx - o.x, oy = y + f.dy - o.y, od = Math.hypot(ox, oy) || 1;
      if (od < w * 1.05) {
        f.dx += ox / od * (w * 1.05 - od) * 3 * dt;
        f.dy += oy / od * (w * 1.05 - od) * 3 * dt;
      }
    }
    f.dx *= 1 - Math.min(1, 1.1 * dt);
    f.dy *= 1 - Math.min(1, 1.1 * dt);
    const px = clamp(x + f.dx, w * .5, W - w * .5);
    // Stay clear of the menu, and of the tagline and button on the left.
    const open = clamp((px / W - .52) / .16, 0, 1);
    const floor = heading.offsetTop + heading.offsetHeight + hero.querySelector('.title').offsetTop - h * .5;
    const py = clamp(y + f.dy, 74 + h * .5, Math.max(74 + h * .5, floor + (H * .72 - floor) * open));
    const speed = f.x === null || !dt ? 0 : (px - f.x) / dt;
    f.x = px;
    f.y = py;
    // The pictures face left, so turn them round when they head right.
    const want = speed > 8 ? -1 : speed < -8 ? 1 : Math.sign(f.face) || 1;
    f.face += (want - f.face) * Math.min(1, 7 * dt);
    const size = .92 + .16 * Math.sin(clock * .5 + p.p);
    const lean = clamp(speed * .045, -13, 13);
    f.img.style.transform = `translate(${px - w / 2}px,${py - h / 2}px) rotate(${lean}deg) scale(${f.face * size},${size})`;
  };

  const pose = (r, on) => {
    if (r.moving === on) return;
    r.moving = on;
    r.img.src = on ? moving(r.name) : still(r.name);
  };

  const run = (r, dt) => {
    const W = r.track.clientWidth, w = r.img.offsetWidth, box = r.track.getBoundingClientRect();
    r.timer -= dt;
    r.panic = Math.max(0, r.panic - dt);
    const gap = pointer.x - (r.x + w / 2);
    const near = pointer.y > box.top - 40 && pointer.y < box.bottom + 40 && Math.abs(gap) < w * .5 + 90;
    if (near && !r.panic) {           // bolt away from the cursor
      if (!r.habit.oneWay) r.dir = gap > 0 ? -1 : 1;
      r.panic = 1.4;
      r.timer = 1.8;
      pose(r, true);
    } else if (r.timer <= 0) {
      if (r.moving) {
        pose(r, false);
        r.timer = between(r.habit.rest);
      } else {
        if (Math.random() < r.habit.turn) r.dir *= -1;
        pose(r, true);
        r.timer = between(r.habit.dash);
      }
    }
    if (r.moving) r.x += r.dir * w * r.habit.stride * (r.panic ? 2 : 1) * dt;
    if (r.x > W + 20) { r.x = W + 20; r.dir = -1; }      // off the edge, so come back
    if (r.x < -w - 20) { if (r.habit.oneWay) r.x = W + 19; else { r.x = -w - 20; r.dir = 1; } }
    if (!r.moving && (r.x > W - w || r.x < 0)) r.timer = 0;
    r.img.style.transform = `translateX(${r.x}px) scaleX(${-r.dir})`;
  };

  const hop = img => {
    if (!playing || img.hopping) return;
    img.hopping = true;
    img.animate([
      { transform: 'none', easing: 'ease-out' },
      { transform: 'scale(1.05,.93) translateY(3%)', offset: .18, easing: 'ease-out' },
      { transform: 'translateY(-13%) rotate(-3deg)', offset: .5, easing: 'ease-in' },
      { transform: 'scale(1.04,.95) translateY(2%)', offset: .82, easing: 'ease-out' },
      { transform: 'none' }
    ], { duration: 520 }).finished.finally(() => { img.hopping = false; });
  };
  const crowd = [...document.querySelectorAll('.crowd .st img')];
  crowd.forEach(img => {
    img.style.transformOrigin = '50% 100%';
    img.addEventListener('pointerenter', () => hop(img));
    img.addEventListener('pointerdown', () => hop(img));
  });

  const step = now => {
    frame = 0;
    if (!playing || !visible.size) return;
    const dt = Math.min(.05, (now - last) / 1000 || 0);
    last = now;
    clock += dt;
    if (visible.has(hero)) {
      flyers.forEach(f => fly(f, dt));
      if (clock > nextHop) {
        nextHop = clock + 1 + Math.random() * 2;
        hop(crowd[Math.floor(Math.random() * crowd.length)]);
      }
    }
    for (const r of runners) if (visible.has(r.track)) run(r, dt);
    frame = requestAnimationFrame(step);
  };
  const start = () => { if (playing && !frame && visible.size) { last = performance.now(); frame = requestAnimationFrame(step); } };

  const apply = () => {
    button.textContent = playing ? 'Pause the robots' : 'Set the robots loose';
    root.classList.toggle('paused', !playing);
    if (playing) sky.classList.add('live');
    for (const f of flyers) f.img.src = playing ? moving(f.img.dataset.roam) : still(f.img.dataset.roam);
    if (!playing) runners.forEach(r => pose(r, false));
    for (const img of document.querySelectorAll('.motion img'))
      img.src = img.getAttribute('src').replace(/(-still)?\.webp$/, playing ? '.webp' : '-still.webp');
    start();
  };
  button.addEventListener('click', () => { playing = !playing; apply(); });
  addEventListener('pointermove', e => { pointer.x = e.clientX; pointer.y = e.clientY; }, { passive: true });
  addEventListener('pointerup', e => { if (e.pointerType !== 'mouse') pointer.x = pointer.y = -9999; });
  document.addEventListener('pointerleave', () => { pointer.x = pointer.y = -9999; });

  // Let the page finish loading first, so the animations never delay it.
  const begin = () => { button.hidden = false; if (playing) apply(); else button.textContent = 'Set the robots loose'; };
  if (document.readyState === 'complete') begin(); else addEventListener('load', begin);
}

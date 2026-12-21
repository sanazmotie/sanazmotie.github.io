/* Sanaz Motie: header, menu, page transitions, reveals, lightbox, filters, and two robotics animations. */
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* header state + mobile menu */
const top = document.querySelector('.top');
const onScroll = () => top && top.classList.toggle('scrolled', scrollY > 24);
addEventListener('scroll', onScroll, {passive:true}); onScroll();
const menu = document.querySelector('.menu'), nav = document.querySelector('.nav');
if (menu) menu.addEventListener('click', () => {
  const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', o);
});

/* page transitions: browsers without cross-document view transitions get a short fade-out */
const hasVT = 'onpagereveal' in window;
if (!hasVT && !reduce) document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || a.target) return;
  const u = new URL(a.href, location.href);
  if (u.origin !== location.origin || u.pathname === location.pathname || !/\.html$|\/$/.test(u.pathname)) return;
  e.preventDefault(); document.body.classList.add('leaving'); setTimeout(() => location.href = a.href, 230);
});
addEventListener('pageshow', () => document.body.classList.remove('leaving'));

/* 6: reading progress bar */
const prog = document.createElement('div'); prog.className = 'progress'; document.body.appendChild(prog);
const onProg = () => { const h = document.documentElement.scrollHeight - innerHeight; prog.style.transform = `scaleX(${h > 0 ? scrollY / h : 0})`; };
addEventListener('scroll', onProg, {passive:true}); addEventListener('resize', onProg); onProg();

/* 1: reveals that replay every time they enter the screen, scrolling down or up.
   Cards in two-column grids slide in from the left and right; full-width pictures zoom in. */
document.querySelectorAll('.grid.two').forEach(g => [...g.children].forEach((c, i) => { if (c.classList.contains('reveal')) c.classList.add(i % 2 ? 'from-right' : 'from-left'); }));
document.querySelectorAll('.gal button.full.reveal, .gal button.wide.reveal').forEach(b => b.classList.add('zoom'));
const io = new IntersectionObserver(es => es.forEach(x => x.target.classList.toggle('in', x.isIntersecting)), {threshold:.12});
document.querySelectorAll('.reveal').forEach(el => { el.style.transitionDelay = (el.dataset.d || 0) + 'ms'; io.observe(el); });

/* 2: page headline appears word by word */
const h1 = document.querySelector('.hero h1');
if (h1 && !reduce) {
  h1.innerHTML = h1.textContent.trim().split(/\s+/).map((w, i) => `<span class="wd" style="transition-delay:${150 + i*80}ms">${w}</span>`).join(' ');
  requestAnimationFrame(() => requestAnimationFrame(() => h1.classList.add('in')));
}

/* 5: cards tilt toward the pointer (mouse and pen only) */
if (!reduce && matchMedia('(hover: hover) and (pointer: fine)').matches) document.querySelectorAll('a.card, button.gal-card').forEach(c => {
  c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    c.classList.add('tilting'); c.style.transform = `perspective(900px) rotateX(${-y*9}deg) rotateY(${x*11}deg) translateY(-6px)`; });
  c.addEventListener('pointerleave', () => { c.classList.remove('tilting'); c.style.transform = ''; });
});

/* 7: soft light that follows the pointer on dark bands */
document.querySelectorAll('.sec.dark, .foot').forEach(s => { s.classList.add('spot');
  s.addEventListener('pointermove', e => { const r = s.getBoundingClientRect(); s.style.setProperty('--mx', (e.clientX - r.left) + 'px'); s.style.setProperty('--my', (e.clientY - r.top) + 'px'); });
  s.addEventListener('pointerleave', () => s.style.setProperty('--mx', '-999px')); });

/* lightbox */
const lb = document.querySelector('dialog.lb');
if (lb) {
  const img = lb.querySelector('img'), cap = lb.querySelector('p');
  document.querySelectorAll('.gal button, button.gal-card').forEach(b => b.addEventListener('click', () => {
    const i = b.querySelector('img'); img.src = i.src; img.alt = i.alt; cap.textContent = i.alt; lb.showModal();
  }));
  lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('.x')) lb.close(); });
}

/* project filters */
const fb = document.querySelector('.filters');
if (fb) fb.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  fb.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const f = b.dataset.f;
  document.querySelectorAll('[data-cat]').forEach(c => {
    const show = f === 'all' || c.dataset.cat.split(' ').includes(f);
    c.hidden = !show; if (show) { c.classList.remove('in'); requestAnimationFrame(() => requestAnimationFrame(() => c.classList.add('in'))); }
  });
});

/* helpers for canvases */
function setup(cv, draw) {
  const ctx = cv.getContext('2d'); let W = 0, H = 0, raf = 0, vis = true, t0 = performance.now();
  const size = () => { const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
  const ro = new ResizeObserver(() => { size(); if (reduce) draw(ctx, W, H, 6); }); ro.observe(cv);
  const vo = new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis && !reduce) loop(); }); vo.observe(cv);
  function loop() { cancelAnimationFrame(raf); const f = now => { if (!vis) return; draw(ctx, W, H, (now - t0) / 1000); raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); }
  size(); if (reduce) draw(ctx, W, H, 6);
}
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd());

/* 1. Research: a robot explores, builds an occupancy map and detects AprilTags */
const sl = document.getElementById('slam');
if (sl) {
  const GW = 64, GH = 38, occ = new Uint8Array(GW*GH), seen = new Uint8Array(GW*GH);
  const wall = (x0,y0,x1,y1) => { for (let x = Math.min(x0,x1); x <= Math.max(x0,x1); x++) for (let y = Math.min(y0,y1); y <= Math.max(y0,y1); y++) occ[y*GW+x] = 1; };
  wall(0,0,GW-1,0); wall(0,GH-1,GW-1,GH-1); wall(0,0,0,GH-1); wall(GW-1,0,GW-1,GH-1);
  wall(22,0,22,14); wall(22,22,22,GH-1); wall(42,12,GW-1,12); wall(42,12,42,24); wall(30,28,42,28); wall(8,24,14,29); wall(52,26,57,31); wall(30,6,34,9);
  const tags = [[22,10,'tag 0'],[42,18,'tag 1'],[1,18,'tag 2'],[GW-2,30,'tag 3'],[36,28,'tag 4'],[52,1,'tag 5']].map(t => ({x:t[0], y:t[1], id:t[2], hit:false}));
  const path = [[6,6],[16,8],[18,18],[10,32],[26,34],[28,20],[34,16],[38,4],[56,6],[58,18],[48,20],[48,34],[34,33],[26,18],[16,18],[6,6]];
  const Ls = []; let tot = 0; for (let i = 1; i < path.length; i++) { const d = Math.hypot(path[i][0]-path[i-1][0], path[i][1]-path[i-1][1]); Ls.push(d); tot += d; }
  const pos = s => { for (let i = 0; i < Ls.length; i++) { if (s <= Ls[i]) { const f = s/Ls[i], a = path[i], b = path[i+1]; return [a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f, Math.atan2(b[1]-a[1], b[0]-a[0])]; } s -= Ls[i]; } return [6,6,0]; };
  let lap = -1; const trail = [];
  setup(sl, (c, W, H, t) => {
    const sp = 6.5, s = (t*sp) % tot, l = Math.floor(t*sp/tot);
    if (l !== lap) { lap = l; seen.fill(0); trail.length = 0; tags.forEach(g => g.hit = false); }
    const [rx, ry, ra] = pos(s); trail.push([rx, ry]); if (trail.length > 900) trail.shift();
    for (let k = 0; k < 90; k++) { const a = k * Math.PI*2/90, dx = Math.cos(a), dy = Math.sin(a);
      for (let r = 0; r < 11; r += .4) { const x = Math.round(rx + dx*r), y = Math.round(ry + dy*r); if (x<0||y<0||x>=GW||y>=GH) break; const i = y*GW+x; seen[i] = 1; if (occ[i]) break; } }
    tags.forEach(g => { if (!g.hit && Math.hypot(g.x-rx, g.y-ry) < 10 && seen[g.y*GW+g.x]) g.hit = true; });
    const cw = W/GW, ch = H/GH;
    c.fillStyle = '#0b0c1e'; c.fillRect(0,0,W,H);
    for (let y = 0; y < GH; y++) for (let x = 0; x < GW; x++) { const i = y*GW+x; if (!seen[i]) continue;
      c.fillStyle = occ[i] ? '#a9a2ff' : 'rgba(255,255,255,.07)'; c.fillRect(x*cw+.5, y*ch+.5, cw-1, ch-1); }
    c.strokeStyle = 'rgba(255,155,122,.85)'; c.lineWidth = 2; c.beginPath(); trail.forEach(p => c.lineTo(p[0]*cw+cw/2, p[1]*ch+ch/2)); c.stroke();
    c.strokeStyle = 'rgba(169,162,255,.35)'; c.fillStyle = 'rgba(169,162,255,.06)'; c.beginPath(); c.moveTo(rx*cw+cw/2, ry*ch+ch/2); c.arc(rx*cw+cw/2, ry*ch+ch/2, 6*cw, ra-.55, ra+.55); c.closePath(); c.fill(); c.stroke();
    c.font = '600 11px Sora, sans-serif';
    tags.forEach(g => { if (!g.hit) return; const X = g.x*cw+cw/2, Y = g.y*ch+ch/2;
      c.fillStyle = '#fff'; c.fillRect(X-6, Y-6, 12, 12); c.fillStyle = '#0b0c1e'; c.fillRect(X-3, Y-3, 3, 3); c.fillRect(X+1, Y, 3, 3);
      c.strokeStyle = '#ff9b7a'; c.lineWidth = 2; c.strokeRect(X-9, Y-9, 18, 18); c.fillStyle = '#ffd2c3'; c.fillText(g.id, X+12, Y+4); });
    c.save(); c.translate(rx*cw+cw/2, ry*ch+ch/2); c.rotate(ra);
    c.fillStyle = '#ff9b7a'; c.strokeStyle = '#fff'; c.lineWidth = 2; c.beginPath(); c.arc(0, 0, Math.max(7, cw*1.1), 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#fff'; c.fillRect(2, -2, Math.max(7, cw*1.1), 4); c.restore();
    c.fillStyle = 'rgba(255,255,255,.8)'; c.font = '600 13px Sora, sans-serif'; c.fillText(`Tags found: ${tags.filter(g=>g.hit).length} of ${tags.length}`, 16, 26);
  });
}

/* 2. Projects: humanoid walking seen from above; the ZMP stays inside the support polygon */
const zm = document.getElementById('zmp');
if (zm) {
  const Ts = 1.1, Ld = .9, w = .22, fl = .5, fw = .2, dsr = .2;
  setup(zm, (c, W, H, t) => {
    c.clearRect(0,0,W,H);
    const u = Math.min(W/4.2, H/1.5), k = Math.floor(t/Ts), ph = (t % Ts)/Ts;
    const comX = (t/Ts)*Ld, comY = w*.55*Math.sin(Math.PI*t/Ts + Math.PI/2) * (1), cx0 = comX - (W*.42)/u;
    const X = x => (x - cx0)*u, Y = y => H/2 - y*u;
    c.strokeStyle = 'rgba(255,255,255,.06)'; for (let g = Math.floor(cx0); g < cx0 + W/u + 1; g += 1) { c.beginPath(); c.moveTo(X(g), 0); c.lineTo(X(g), H); c.stroke(); }
    const foot = i => ({x: i*Ld, y: (i%2 ? -1 : 1)*w});
    const rect = (f, fill, stroke) => { c.beginPath(); c.roundRect(X(f.x-fl/2), Y(f.y+fw/2), fl*u, fw*u, 8); if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.strokeStyle = stroke; c.lineWidth = 1.5; c.stroke(); } };
    for (let i = k-6; i <= k+8; i++) rect(foot(i), i < k ? 'rgba(255,255,255,.05)' : null, i <= k+1 ? 'rgba(255,255,255,.35)' : 'rgba(255,255,255,.12)');
    const st = foot(k), nx = foot(k+1); let zx, zy;
    if (ph < 1-dsr) { const p = ph/(1-dsr); zx = st.x - fl*.35 + fl*.7*p; zy = st.y*.8; rect(st, 'rgba(169,162,255,.28)', '#a9a2ff'); }
    else { const p = (ph-(1-dsr))/dsr; zx = st.x + fl*.35 + (nx.x - fl*.35 - st.x - fl*.35)*p; zy = st.y*.8 + (nx.y*.8 - st.y*.8)*p;
      c.beginPath(); [[st.x-fl/2,st.y+fw/2*Math.sign(st.y)],[st.x+fl/2,st.y+fw/2*Math.sign(st.y)],[nx.x+fl/2,nx.y+fw/2*Math.sign(nx.y)],[nx.x-fl/2,nx.y+fw/2*Math.sign(nx.y)]].forEach(p => c.lineTo(X(p[0]), Y(p[1]))); c.closePath();
      c.fillStyle = 'rgba(169,162,255,.22)'; c.fill(); c.strokeStyle = '#a9a2ff'; c.stroke(); }
    c.beginPath(); for (let s = t - 3; s <= t + .02; s += .02) { if (s < 0) continue; c.lineTo(X((s/Ts)*Ld), Y(w*.55*Math.sin(Math.PI*s/Ts + Math.PI/2))); }
    c.strokeStyle = '#ff9b7a'; c.lineWidth = 2.5; c.stroke();
    c.fillStyle = '#ff9b7a'; c.beginPath(); c.arc(X(comX), Y(comY), 9, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 2; c.stroke();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(X(zx), Y(zy), 5, 0, 7); c.fill(); c.strokeStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.arc(X(zx), Y(zy), 10 + (t*12 % 8), 0, 7); c.stroke();
    c.fillStyle = 'rgba(255,255,255,.8)'; c.font = '600 13px Sora, sans-serif'; c.fillText(ph < 1-dsr ? 'Single support: ZMP rolls heel to toe' : 'Double support: ZMP shifts to the next foot', 16, 26);
  });
}

/* 8: a slowly drifting network of nodes behind the home headline; nodes reach toward the pointer */
const net = document.getElementById('net');
if (net) {
  const c = net.getContext('2d'); let W = 0, H = 0, pts = [], mouse = {x:-1e4, y:-1e4}, vis = true, raf = 0;
  const size = () => { const d = Math.min(devicePixelRatio || 1, 2), r = net.getBoundingClientRect(); W = r.width; H = r.height; net.width = W*d; net.height = H*d; c.setTransform(d,0,0,d,0,0);
    const n = Math.min(110, Math.round(W*H/14000)); pts = Array.from({length:n}, () => ({x:Math.random()*W, y:Math.random()*H, vx:(Math.random()-.5)*.35, vy:(Math.random()-.5)*.35})); if (reduce) draw(); };
  const host = net.parentElement;
  host.addEventListener('pointermove', e => { const r = net.getBoundingClientRect(); mouse = {x:e.clientX - r.left, y:e.clientY - r.top}; });
  host.addEventListener('pointerleave', () => mouse = {x:-1e4, y:-1e4});
  function draw() {
    c.clearRect(0,0,W,H);
    for (const p of pts) { if (!reduce) { p.x += p.vx; p.y += p.vy; } if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1; }
    for (let i = 0; i < pts.length; i++) { const a = pts[i];
      for (let j = i+1; j < pts.length; j++) { const b = pts[j], d = Math.hypot(a.x-b.x, a.y-b.y); if (d < 130) { c.strokeStyle = `rgba(169,162,255,${.2*(1-d/130)})`; c.beginPath(); c.moveTo(a.x,a.y); c.lineTo(b.x,b.y); c.stroke(); } }
      const dm = Math.hypot(a.x-mouse.x, a.y-mouse.y); if (dm < 190) { c.strokeStyle = `rgba(255,155,122,${.5*(1-dm/190)})`; c.beginPath(); c.moveTo(a.x,a.y); c.lineTo(mouse.x,mouse.y); c.stroke(); }
      c.fillStyle = 'rgba(200,196,255,.7)'; c.beginPath(); c.arc(a.x, a.y, 1.8, 0, 7); c.fill(); }
  }
  const loop = () => { cancelAnimationFrame(raf); const f = () => { if (!vis) return; draw(); raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  new ResizeObserver(size).observe(net);
  new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis && !reduce) loop(); }).observe(net);
}

const y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
}

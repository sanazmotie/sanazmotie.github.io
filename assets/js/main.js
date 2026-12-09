(function () {
  const S = window.SITE;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const join = (...a) => a.filter(Boolean).map(esc).join(" · ");

  // Line icons for projects without a photo
  const GLYPHS = {
    wifi: '<path d="M10 28a31 31 0 0 1 44 0M18 37a19 19 0 0 1 28 0M26 45a8 8 0 0 1 12 0"/><circle cx="32" cy="52" r="2.5"/>',
    map: '<path d="M32 57s16-16 16-29a16 16 0 0 0-32 0c0 13 16 29 16 29z"/><circle cx="32" cy="28" r="5.5"/>',
    motor: '<circle cx="27" cy="32" r="15"/><circle cx="27" cy="32" r="4"/><path d="M42 32h15M12 20v24"/>',
    step: '<path d="M8 56V8M8 56h50"/><path d="M8 52c8 0 8-34 18-34s6 7 12 7 7-3 18-3"/>',
    wave: '<path d="M6 30c6-18 10-18 16 0s10 18 16 0 10-18 16 0"/><path d="M6 52h14v-8h12v8h12v-8h14"/>',
    balance: '<rect x="25" y="8" width="14" height="32" rx="3"/><circle cx="21" cy="48" r="8"/><circle cx="43" cy="48" r="8"/>',
    lock: '<rect x="15" y="28" width="34" height="25" rx="4"/><path d="M22 28v-7a10 10 0 0 1 20 0v7M32 38v6"/>',
    chain: '<circle cx="16" cy="18" r="7"/><circle cx="48" cy="18" r="7"/><circle cx="32" cy="48" r="7"/><path d="M23 18h18M44 25l-8 16M20 25l8 16"/>'
  };
  const glyph = (k) => `<svg viewBox="0 0 64 64" aria-hidden="true">${GLYPHS[k] || GLYPHS.step}</svg>`;
  const tags = (a) => `<div class="tags">${a.map((t) => `<span>${esc(t)}</span>`).join("")}</div>`;
  const pts = (a) => (a && a.length ? `<ul>${a.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>` : "");
  const photo = (src, alt, pos) => `<button class="ph" data-lb="${esc(src)}" data-cap="${esc(alt)}" aria-label="Enlarge photo: ${esc(alt)}"><img src="${esc(src)}" alt="${esc(alt)}" loading="lazy"${pos ? ` style="object-position:${esc(pos)}"` : ""}></button>`;

  // About
  $("about-text").innerHTML = S.profile.about.map((p) => `<p>${esc(p)}</p>`).join("");
  $("facts-list").innerHTML = S.profile.facts.map(([k, v]) => `<li><i class="ti ti-chevron-right"></i><b>${esc(k)}:</b> ${esc(v)}</li>`).join("");
  const counters = [
    ["cpu", S.projects.length, "Projects, from PCBs to robot learning"],
    ["trophy", S.awards.filter((a) => /^RoboCup/.test(a.org)).length, "Awards at RoboCup competitions"],
    ["users-group", S.committees.length, "Robotics competitions organized or judged"],
    ["school", S.teaching.labs.length + S.teaching.assistant.length + S.teaching.other.length + 1, "Teaching and lab roles"]
  ];
  $("counters").innerHTML = counters.map(([i, n, l]) => `<div class="counter"><i class="ti ti-${i}" aria-hidden="true"></i><div><b>${n}</b><span>${esc(l)}</span></div></div>`).join("");
  $("skills").innerHTML = S.skills.map(([h, a]) => `<div class="skill"><h5>${esc(h)}</h5>${tags(a)}</div>`).join("");

  // Projects
  const CATS = { all: "All", robotics: "Robotics", control: "Control", embedded: "Embedded", ml: "ML and data" };
  let filter = "all";
  const projectCard = (p) => {
    let media;
    if (p.media && p.media.video) media = `<div class="media"><video src="${esc(p.media.video)}${p.media.poster ? "" : "#t=1"}"${p.media.poster ? ` poster="${esc(p.media.poster)}"` : ""} controls preload="metadata" playsinline></video></div>`;
    else if (p.media && p.media.img) media = `<div class="media">${photo(p.media.img, p.title, p.media.pos)}</div>`;
    else media = `<div class="media glyph">${glyph(p.glyph)}</div>`;
    const links = [p.code ? `<a href="${esc(p.code)}"><i class="ti ti-brand-github"></i>Code</a>` : "", ...(p.links || []).map(([l, h]) => `<a href="${esc(h)}"><i class="ti ti-file-text"></i>${esc(l)}</a>`)].join("");
    return `<article class="project${p.featured ? " featured" : ""}">${media}<div class="body"><h4>${esc(p.title)}</h4><p class="meta">${join(p.context, p.date)}</p><p>${esc(p.desc)}</p>${tags(p.tags)}${links ? `<div class="links">${links}</div>` : ""}</div></article>`;
  };
  const renderProjects = () => {
    $("project-grid").innerHTML = S.projects.filter((p) => filter === "all" || p.cats.includes(filter)).map(projectCard).join("");
    $("filters").innerHTML = Object.entries(CATS).map(([k, l]) => `<button data-f="${k}" aria-pressed="${filter === k}">${l}</button>`).join("");
  };
  $("filters").addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { filter = b.dataset.f; renderProjects(); reveal(); } });
  renderProjects();

  // Resume
  const item = (e) => `<div class="item"><h5>${esc(e.title)}</h5>${e.date ? `<span class="date">${esc(e.date)}</span>` : ""}<p>${esc(e.org)}</p>${pts(e.points)}${e.img ? `<div class="item-photo">${photo(e.img, e.title)}</div>` : ""}</div>`;
  $("research").innerHTML = S.research.map(item).join("");
  $("publication-list").innerHTML = S.publications.map((p) => `<div class="pub"><h5><a href="${esc(p.link)}">${esc(p.title)}</a></h5><p>${esc(p.authors).replace("S. Motie", "<b>S. Motie</b>")}</p><p><i>${esc(p.venue)}</i></p></div>`).join("");
  $("experience-list").innerHTML = S.experience.map(item).join("");

  // Awards, certificates, teaching, contact
  const card = (e, icon, gold) => `<div class="card${gold ? " gold" : ""}"><i class="ti ti-${icon}" aria-hidden="true"></i><div><h5>${esc(e.title)}</h5><p>${join(e.org, e.date)}</p></div></div>`;
  $("award-list").innerHTML = S.awards.map((a) => card(a, a.icon, a.gold)).join("");
  $("cert-list").innerHTML = S.certificates.map((c) => c.img
    ? `<div class="card with-photo">${photo(c.img, c.title + ", " + c.org)}<div><h5>${esc(c.title)}</h5><p>${join(c.org, c.date)}</p></div></div>`
    : card(c, /TOEFL/.test(c.title) ? "language" : "certificate")).join("");
  $("committees").innerHTML = S.committees.map((c) => `<article class="committee">${c.img ? photo(c.img, c.org) : `<div class="ph none"><i class="ti ti-users-group"></i></div>`}<div class="body"><h5>${esc(c.title)}</h5><p class="meta">${join(c.org, c.date)}</p>${c.desc ? `<p>${esc(c.desc)}</p>` : ""}</div></article>`).join("");
  const t = S.teaching.feature;
  $("teach-feature").innerHTML = `<article class="teach-feature">${photo(t.img, t.title)}<div><h4>${esc(t.title)}</h4><p class="meta">${join(t.org, t.date)}</p><p>Students designed and implemented:</p>${pts(t.points)}</div></article>`;
  const li = (e) => `<li><h5>${esc(e.title)}</h5><p>${join(e.org, e.date)}</p></li>`;
  $("teach-labs").innerHTML = S.teaching.labs.map(li).join("");
  $("teach-ta").innerHTML = S.teaching.assistant.map(li).join("");
  $("teach-other").innerHTML = S.teaching.other.map(li).join("");
  const P = S.profile;
  $("contact-list").innerHTML = [
    `<a class="card link" href="mailto:${esc(P.email)}"><i class="ti ti-mail"></i><div><h5>Email</h5><p>${esc(P.email)}</p></div></a>`,
    `<a class="card link" href="${esc(P.linkedin)}"><i class="ti ti-brand-linkedin"></i><div><h5>LinkedIn</h5><p>in/sanaz-motie</p></div></a>`,
    `<a class="card link" href="${esc(P.github)}"><i class="ti ti-brand-github"></i><div><h5>GitHub</h5><p>sanazmotie</p></div></a>`,
    `<div class="card"><i class="ti ti-map-pin"></i><div><h5>Location</h5><p>${esc(P.location)}</p></div></div>`
  ].join("");
  $("year").textContent = new Date().getFullYear();

  // Fade things in as they scroll into view
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const REVEAL = ".hero-text > *, .title, .lead, .sub, .about-grid > *, .counter, .skill, .filters, .project, .item, .pub, .card, .committee, .teach-feature, .plain-list li";
  // Plays every time an element enters the screen, and resets when it leaves
  const shown = new IntersectionObserver((es) => es.forEach((x) => {
    const el = x.target;
    clearTimeout(el._rv);
    if (x.isIntersecting) {
      el.classList.add("in");
      // after the fade, drop the stagger delay so hover effects react at once
      el._rv = setTimeout(() => { el.style.transitionDelay = ""; }, 900 + (parseFloat(el.dataset.d) || 0) * 1000);
    } else {
      el.classList.remove("in");
      el.style.transitionDelay = el.dataset.d ? el.dataset.d + "s" : "";
    }
  }), { rootMargin: "0px 0px -8% 0px" });
  function reveal() {
    if (calm || !("IntersectionObserver" in window)) return;
    document.querySelectorAll(REVEAL).forEach((el) => {
      if (el.dataset.rv) return;
      el.dataset.rv = 1;
      el.classList.add("reveal");
      // cards in the same row appear one after another
      const sibs = [...el.parentElement.children].filter((c) => c.matches(REVEAL));
      const i = sibs.indexOf(el) % 3;
      if (i) { el.dataset.d = i * 0.1; el.style.transitionDelay = el.dataset.d + "s"; }
      shown.observe(el);
    });
  }
  reveal();

  // Lightbox
  const lb = $("lightbox");
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-lb]");
    if (b && lb.showModal) { lb.querySelector("img").src = b.dataset.lb; lb.querySelector("img").alt = b.dataset.cap; lb.querySelector(".lb-cap").textContent = b.dataset.cap; lb.showModal(); }
  });
  lb.addEventListener("click", (e) => { if (e.target === lb || e.target.closest(".lb-close")) lb.close(); });

  // Mobile menu
  const tog = document.querySelector(".menu-toggle"), side = $("side");
  tog.addEventListener("click", () => { const o = side.classList.toggle("open"); tog.setAttribute("aria-expanded", o); });
  side.addEventListener("click", (e) => { if (e.target.closest(".nav a")) { side.classList.remove("open"); tog.setAttribute("aria-expanded", false); } });

  // Highlight the section in view
  const links = [...document.querySelectorAll(".nav a")];
  const spy = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) links.forEach((a) => a.classList.toggle("on", a.getAttribute("href") === "#" + x.target.id)); }), { rootMargin: "-45% 0px -50% 0px" });
  document.querySelectorAll("main section[id]").forEach((s) => spy.observe(s));

  // Typed line
  const words = P.typed, el = $("typed");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
    let i = 0; setInterval(() => { el.textContent = words[i = (i + 1) % words.length]; }, 2500);
  } else {
    let w = 0, c = words[0].length, del = true, hold = 12;
    setInterval(() => {
      if (hold > 0) { hold--; return; }
      if (del) { c--; if (c <= 0) { del = false; w = (w + 1) % words.length; } }
      else { c++; if (c >= words[w].length) { del = true; hold = 18; } }
      el.textContent = words[w].slice(0, Math.max(c, 0)) || "​";
    }, 80);
  }
})();

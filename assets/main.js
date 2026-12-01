(() => {
  const d = document;
  const root = d.documentElement;
  root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = d) => c.querySelector(s);
  const $$ = (s, c = d) => (c ? [...c.querySelectorAll(s)] : []);

  /* ---------- Header: transparent over the hero, solid after scroll ---------- */
  const hdr = d.getElementById('hdr');
  const onScroll = () => hdr.classList.toggle('is-solid', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- Desktop dropdowns: hover (CSS) + keyboard / touch toggle ---------- */
  const dds = $$('.dd', hdr);
  const closeAll = (except) => dds.forEach(x => { if (x !== except) { x.classList.remove('is-open'); $('.dd__btn', x).setAttribute('aria-expanded', 'false'); } });
  dds.forEach(dd => {
    const btn = $('.dd__btn', dd);
    btn.addEventListener('click', e => {
      e.preventDefault();
      const open = !dd.classList.contains('is-open');
      closeAll(dd);
      dd.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open);
    });
    dd.addEventListener('focusout', e => { if (!dd.contains(e.relatedTarget)) { dd.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); } });
  });
  d.addEventListener('click', e => { if (!e.target.closest('.dd')) closeAll(); });

  /* ---------- Mobile menu + accordion submenus ---------- */
  const burger = $('.hdr__burger', hdr);
  const setMenu = (open) => {
    hdr.classList.toggle('is-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    d.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!hdr.classList.contains('is-open')));
  $$('.mnav a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  $$('.mnav__toggle').forEach(b => b.addEventListener('click', () => {
    const g = b.closest('.mnav__group');
    const open = !g.classList.contains('is-open');
    g.classList.toggle('is-open', open);
    b.setAttribute('aria-expanded', open);
  }));
  d.addEventListener('keydown', e => { if (e.key === 'Escape') { setMenu(false); closeAll(); } });

  /* ---------- Hero load sequence (home .hero and inner .phero) ---------- */
  const hero = $('.hero, .phero');
  let after = 400;
  if (hero) {
    const h1 = $('h1', hero);
    let wi = 0;
    const split = (node) => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.append(' '); return; }
            const w = d.createElement('span'); w.className = 'w';
            const i = d.createElement('span'); i.textContent = part;
            i.style.setProperty('--d', `${250 + wi++ * 70}ms`);
            w.append(i); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') split(n);
      });
    };
    if (h1) {
      h1.setAttribute('aria-label', h1.textContent.replace(/\s+/g, ' ').trim());
      split(h1);
      $$('.w', h1).forEach(w => w.setAttribute('aria-hidden', 'true'));
    }
    [...$$('.hero__spread span', hero), ...$$('.crumbs, .eyebrow', hero)].forEach((el, i) => {
      el.classList.add('ld'); el.style.setProperty('--d', `${100 + i * 90}ms`);
    });
    after = 250 + wi * 70 + 150;
    $$('.hero__lead, .hero__btns, .hero__card, .phero__lead, .phero__aside, .phero__btns', hero).forEach((el, i) => {
      el.classList.add('ld'); el.style.setProperty('--d', `${after + i * 150}ms`);
    });
    $$('.hero__stats-in > div').forEach((el, i) => el.style.setProperty('--d', `${after + 300 + i * 110}ms`));
    const bg = $('.hero__bg, .phero__bg', hero);
    if (reduce && bg && bg.pause) { bg.autoplay = false; bg.pause(); }
  }

  if (!reduce) $$('[data-count]').forEach(el => { el.textContent = el.dataset.from || 0; });
  let started = false;
  const go = () => {
    if (started) return; started = true;
    root.classList.add('is-loaded');
    setTimeout(() => $$('.hero__stats [data-count]').forEach(count), after + 300);
  };
  // double rAF so the hidden state paints first; timeout fallback if rAF is throttled
  requestAnimationFrame(() => requestAnimationFrame(go)); setTimeout(go, 300);

  /* ---------- Scroll reveals (FormWise "Fade Up 1st / 2nd") ---------- */
  const first = '.intro .eyebrow, .statement, .sec-head, .quals__lead > *, .areas__lead > *, .careers__txt > *, .cta__txt > *, .cta__card, .trust p, .ftr__brand, [data-up]';
  const groups = '.feats, .sec-cards, .quals__grid, .areas__list, .steps, .proof__in, .ftr__top, [data-stagger]';
  const tag = (el, delay) => { if (!el.hasAttribute('data-fx')) el.setAttribute('data-fx', 'up'); el.style.setProperty('--d', `${delay}ms`); };

  $$(first).forEach(el => {
    const sibs = el.parentElement ? [...el.parentElement.children].filter(c => c.matches(first)) : [el];
    tag(el, Math.max(0, sibs.indexOf(el)) * 60);
  });
  $$(groups).forEach(g => [...g.children].forEach((c, i) => {
    if (c.matches(first)) return;
    tag(c, 120 + i * 80);
  }));
  ['.svc', '.marquees'].forEach(s => { const el = $(s); if (el) tag(el, 300); });
  $$('.offer__panel, .careers__img, [data-clip]').forEach((el, i) => {
    el.setAttribute('data-fx', 'clip');
    el.style.setProperty('--d', `${(i % 2) * 150}ms`);
  });

  const fx = $$('[data-fx]');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (!en.isIntersecting) return;
      en.target.classList.add('in');
      const dl = parseInt(en.target.style.getPropertyValue('--d')) || 0;
      if (en.target.dataset.fx === 'clip') {
        setTimeout(() => en.target.classList.add('done'), 1900 + dl);
      } else {
        // once the entrance is over, hand control back to the element's own hover/transition styles
        setTimeout(() => { en.target.removeAttribute('data-fx'); en.target.classList.remove('in'); }, 1000 + dl);
      }
      $$('[data-count]', en.target).forEach(count);
      io.unobserve(en.target);
    }), { rootMargin: '0px 0px 6% 0px' }); // fire slightly before entering the viewport
    fx.forEach(el => io.observe(el));
  } else {
    fx.forEach(el => el.classList.add('in', 'done'));
    $$('[data-count]').forEach(count);
  }

  /* ---------- Count-up numbers ---------- */
  function count(el) {
    if (el.dataset.done) return; el.dataset.done = 1;
    const to = +el.dataset.count, from = +(el.dataset.from || 0);
    if (reduce) { el.textContent = to; return; }
    const dur = 1600, t0 = performance.now();
    const ease = t => 1 - Math.pow(1 - t, 4);
    const tick = now => {
      const p = Math.min(1, (now - t0) / dur);
      el.textContent = Math.round(from + (to - from) * ease(p));
      if (p < 1) requestAnimationFrame(tick);
    };
    el.textContent = from;
    requestAnimationFrame(tick);
  }

  /* ---------- Services tabs (home only) ---------- */
  const list = $('.svc__list');
  if (list) {
    const tabs = $$('[role=tab]', list);
    const select = (name, focus) => {
      tabs.forEach(t => {
        const on = t.dataset.tab === name;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        d.getElementById(t.getAttribute('aria-controls')).hidden = !on;
        if (on && focus) t.focus();
        if (on && list.scrollWidth > list.clientWidth) list.scrollTo({ left: t.offsetLeft - 16, behavior: 'smooth' });
      });
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t.dataset.tab));
      t.addEventListener('keydown', e => {
        const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (!k) return;
        e.preventDefault();
        select(tabs[(i + k + tabs.length) % tabs.length].dataset.tab, true);
      });
    });
  }

  /* ---------- Background videos: play only while visible ---------- */
  const vids = $$('.offer__vid, video[data-inview]');
  if (reduce) vids.forEach(v => { v.autoplay = false; v.pause(); });
  else if ('IntersectionObserver' in window) {
    const vio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) e.target.play().catch(() => {}); else e.target.pause();
    }), { threshold: .1 });
    vids.forEach(v => vio.observe(v));
  }

  /* ---------- Logos marquee: duplicate group for seamless loop ---------- */
  $$('.marquee').forEach(mq => {
    const g = $('.marquee__group', mq);
    const clone = g.cloneNode(true); clone.setAttribute('aria-hidden', 'true');
    clone.querySelectorAll('img').forEach(i => { i.alt = ''; });
    mq.append(clone);
  });

  /* ---------- Testimonial slider: ONE clock drives the progress bar and the slide change ---------- */
  const box = $('.proof__quote');
  if (box) {
    const slides = $$('.proof__slide', box);
    const fills = $$('.proof__prog i', box).map(b => { const f = d.createElement('span'); b.append(f); return f; });
    const T = 6500;
    let cur = 0, elapsed = 0, last = 0, onScreen = false, raf = 0;
    const paint = () => fills.forEach((f, i) => {
      f.style.transform = `scaleX(${i < cur ? 1 : i === cur ? Math.min(1, elapsed / T) : 0})`;
    });
    const show = (n) => {
      cur = (n + slides.length) % slides.length;
      elapsed = 0;
      slides.forEach((s, i) => { s.classList.toggle('is-on', i === cur); s.setAttribute('aria-hidden', i !== cur); });
      paint();
    };
    const tick = (now) => {
      raf = 0;
      if (!onScreen || d.hidden) { last = 0; return; }
      if (last) elapsed += Math.min(now - last, 250);
      last = now;
      if (elapsed >= T) show(cur + 1); else paint();
      raf = requestAnimationFrame(tick);
    };
    const run = () => { if (!reduce && !raf) { last = 0; raf = requestAnimationFrame(tick); } };
    $$('.proof__btn', box).forEach(b => b.addEventListener('click', () => { show(cur + +b.dataset.dir); run(); }));
    d.addEventListener('visibilitychange', () => { last = 0; run(); });
    new IntersectionObserver(([en]) => { onScreen = en.isIntersecting; run(); }, { threshold: .3 }).observe(box);
    show(0);
  }

  /* ---------- In-frame parallax for card photos ([data-par]) ---------- */
  const par = $$('img[data-par]');
  if (par.length && !reduce) {
    let ticking = false;
    const upd = () => {
      ticking = false;
      const vh = window.innerHeight;
      par.forEach(img => {
        const r = img.parentElement.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        const p = (r.top + r.height / 2 - vh / 2) / vh;          // -1 … 1 across the viewport
        img.style.setProperty('--py', `${(-p * 36).toFixed(1)}px`);
      });
    };
    const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(upd); } };
    window.addEventListener('scroll', req, { passive: true });
    window.addEventListener('resize', req);
    upd();
  }

  /* ---------- Blog: category filter ---------- */
  const filters = $$('.bfilter');
  if (filters.length) {
    filters.forEach(b => b.addEventListener('click', () => {
      filters.forEach(x => x.classList.toggle('is-on', x === b));
      const f = b.dataset.f;
      const grid = $('.blog .bgrid'); if (grid) grid.dataset.f = f;
      $$('.bgrid .bcard').forEach(c => c.classList.toggle('is-hidden', f !== 'all' && c.dataset.cat !== f));
    }));
  }

  /* ---------- Blog post: reading progress, active TOC, copy link ---------- */
  const article = $('.prose');
  const bar = $('.readbar');
  if (article && bar) {
    const heads = $$('h2[id]', article);
    const tocLinks = $$('.post__toc a');
    let t2 = false;
    const onRead = () => {
      t2 = false;
      const r = article.getBoundingClientRect();
      const total = r.height - window.innerHeight * .6;
      const p = Math.min(1, Math.max(0, -r.top / (total > 0 ? total : 1)));
      bar.style.setProperty('--rp', p.toFixed(3));
      let cur = null;
      heads.forEach(h => { if (h.getBoundingClientRect().top < 160) cur = h.id; });
      tocLinks.forEach(a => a.classList.toggle('is-on', a.getAttribute('href') === '#' + cur));
    };
    window.addEventListener('scroll', () => { if (!t2) { t2 = true; requestAnimationFrame(onRead); } }, { passive: true });
    onRead();
  }
  $$('.copylink').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.url); } catch (e) { /* clipboard blocked: still give feedback */ }
    b.classList.add('is-copied'); b.setAttribute('aria-label', 'Link copied');
    setTimeout(() => { b.classList.remove('is-copied'); b.setAttribute('aria-label', 'Copy link'); }, 1800);
  }));

  /* ---------- Deep links from submenus (page.html#section): land on the section reliably ---------- */
  const toHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const t = id && d.getElementById(id);
    if (!t) return;
    const y = t.getBoundingClientRect().top + window.scrollY - (parseInt(getComputedStyle(root).scrollPaddingTop) || 0);
    window.scrollTo({ top: y, behavior: 'instant' });
  };
  if (location.hash) {
    if (d.readyState === 'complete') setTimeout(toHash, 60);
    else window.addEventListener('load', () => setTimeout(toHash, 60));
  }

  /* ---------- FAQ accordions ---------- */
  $$('.faq__q').forEach(q => q.addEventListener('click', () => {
    const item = q.closest('.faq__item');
    const open = !item.classList.contains('is-open');
    item.classList.toggle('is-open', open);
    q.setAttribute('aria-expanded', open);
  }));

  /* ---------- Contact form: static site, so compose an email in the visitor's mail app ---------- */
  const form = $('#quote-form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const f = new FormData(form);
      const lines = [
        `Name: ${f.get('name')}`,
        `Company: ${f.get('company') || '-'}`,
        `Email: ${f.get('email')}`,
        `Phone: ${f.get('phone') || '-'}`,
        `Building type: ${f.get('industry')}`,
        `Service: ${f.get('service')}`,
        `Location: ${f.get('area')}`,
        '',
        f.get('message') || ''
      ];
      const subject = `Quote request – ${f.get('company') || f.get('name')}`;
      location.href = `mailto:info@omegamaintenance.ca?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
      const ok = $('.form__ok', form);
      if (ok) ok.hidden = false;
    });
  }
})();

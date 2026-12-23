/* Sihirli Akademi Sakarya */
(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const EN = document.documentElement.lang === 'en';
  const t = (tr, en) => EN ? en : tr;

  /* Tema */
  const tb = $('#themeBtn');
  if (tb) tb.addEventListener('click', () => {
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    const next = dark ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('tema', next); } catch (e) {}
  });


  $('#yr').textContent = new Date().getFullYear();

  /* Öğrenci girişi menüsü: dışarı tıklayınca / Esc ile kapanır */
  const og = $('.ogiris');
  if (og) {
    document.addEventListener('click', (e) => { if (og.open && !og.contains(e.target)) og.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') og.open = false; });
  }

  /* Çerez onayı (KVKK): Analytics yalnızca onayla yüklenir */
  const cz = $('#cerez');
  if (cz) {
    let secim = null;
    try { secim = localStorage.getItem('cerez'); } catch (e) {}
    const kapat = () => { cz.classList.remove('acik'); setTimeout(() => { cz.hidden = true; }, 300); };
    const goster = () => { cz.hidden = false; requestAnimationFrame(() => cz.classList.add('acik')); };
    const kaydet = (v) => { try { localStorage.setItem('cerez', v); } catch (e) {} };
    if (!secim) setTimeout(goster, 600);
    $('#cerezEvet').addEventListener('click', () => { kaydet('evet'); kapat(); if (window.gtmYukle) window.gtmYukle(); });
    $('#cerezHayir').addEventListener('click', () => {
      const once = secim === 'evet';
      kaydet('hayir'); kapat();
      if (window.gtag) gtag('consent', 'update', { analytics_storage: 'denied' });
      if (once) location.reload();
    });
    const ac = $('#cerezAc');
    if (ac) ac.addEventListener('click', () => { try { secim = localStorage.getItem('cerez'); } catch (e) {} goster(); });
  }

  /* Nav + progress */
  const nav = $('#nav'), prog = $('#progress');
  const onScroll = () => {
    const y = scrollY;
    nav.classList.toggle('scrolled', y > 60);
    const h = document.documentElement.scrollHeight - innerHeight;
    prog.style.width = (h > 0 ? (y / h) * 100 : 0) + '%';
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const burger = $('#burger'), menu = $('#menu');
  burger.addEventListener('click', () => { burger.classList.toggle('open'); menu.classList.toggle('open'); });
  $$('#menu a').forEach(a => a.addEventListener('click', () => { burger.classList.remove('open'); menu.classList.remove('open'); }));
  const closeMenu = () => { burger.classList.remove('open'); menu.classList.remove('open'); };
  document.addEventListener('click', e => { if (menu.classList.contains('open') && !menu.contains(e.target) && !burger.contains(e.target)) closeMenu(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeMenu(); });

  /* Reveal */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach(el => {
    const sib = $$('.reveal', el.parentElement).indexOf(el);
    el.style.transitionDelay = Math.min(sib, 6) * 90 + 'ms';
    io.observe(el);
  });

  /* Rotator */
  const words = t(['okuma hızını', 'dikkatini', 'matematik başarısını', 'özgüvenini', 'düşünme gücünü'],
                  ['reading speed', 'attention', 'math success', 'self-confidence', 'thinking power']);
  const rot = $('#rotator'); let wi = 0;
  if (rot && !reduce) setInterval(() => {
    const cur = rot.firstElementChild; cur.className = 'out';
    setTimeout(() => {
      wi = (wi + 1) % words.length;
      rot.innerHTML = `<span class="in">${words[wi]}</span>`;
    }, 420);
  }, 2800);

  /* Stars canvas */
  const cv = $('#stars');
  if (cv) {
  const ctx = cv.getContext('2d'); let W, H, stars = [], dpr = Math.min(devicePixelRatio || 1, 2);
  const mouse = { x: -999, y: -999 };
  function size() {
    W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = Math.min(160, Math.floor(W * H / 9000));
    stars = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.6 + .3, t: Math.random() * 6.28, s: Math.random() * .02 + .005, vy: Math.random() * .15 + .03, gold: Math.random() < .25 }));
  }
  size(); addEventListener('resize', size);
  cv.parentElement.addEventListener('mousemove', e => { const r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
  let heroVisible = true;
  new IntersectionObserver(e => heroVisible = e[0].isIntersecting).observe(cv);
  (function draw() {
    if (heroVisible) {
      ctx.clearRect(0, 0, W, H);
      for (const s of stars) {
        s.t += s.s; s.y -= reduce ? 0 : s.vy; if (s.y < -5) { s.y = H + 5; s.x = Math.random() * W; }
        const dx = s.x - mouse.x, dy = s.y - mouse.y, d = Math.hypot(dx, dy);
        let ox = 0, oy = 0; if (d < 120) { ox = dx / d * (120 - d) * .25; oy = dy / d * (120 - d) * .25; }
        const a = .35 + Math.sin(s.t) * .35 + .3;
        ctx.beginPath(); ctx.arc(s.x + ox, s.y + oy, s.r, 0, 6.28);
        ctx.fillStyle = s.gold ? `rgba(242,210,122,${a})` : `rgba(255,255,255,${a * .8})`; ctx.fill();
        if (s.r > 1.5) { ctx.fillStyle = `rgba(242,210,122,${a * .15})`; ctx.beginPath(); ctx.arc(s.x + ox, s.y + oy, s.r * 4, 0, 6.28); ctx.fill(); }
      }
    }
    requestAnimationFrame(draw);
  })();
  }

  /* Sihirli değnek tozu (tüm sitede) */
  if (fine && !reduce) {
    let last = 0, n = 0;
    document.addEventListener('mousemove', e => {
      const now = performance.now(); if (now - last < 40) return; last = now;
      const p = document.createElement('i'); p.className = (++n % 3 === 0) ? 'spark s2' : 'spark';
      p.style.left = e.clientX + 'px'; p.style.top = e.clientY + 'px';
      p.style.setProperty('--dx', (Math.random() * 40 - 20) + 'px'); p.style.setProperty('--dy', (Math.random() * 30 + 10) + 'px');
      document.body.appendChild(p); setTimeout(() => p.remove(), 900);
    });
  }

  /* Card tilt + glow */
  if (fine && !reduce) $$('.tilt').forEach(c => {
    c.addEventListener('mousemove', e => {
      const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      c.style.transform = `rotateY(${(x - .5) * 14}deg) rotateX(${(.5 - y) * 14}deg) translateY(-6px)`;
      c.style.setProperty('--mx', x * 100 + '%'); c.style.setProperty('--my', y * 100 + '%');
    });
    c.addEventListener('mouseleave', () => c.style.transform = '');
  });

  /* Magnetic buttons */
  if (fine && !reduce) $$('.magnetic').forEach(b => {
    b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .2}px,${(e.clientY - r.top - r.height / 2) * .3}px)`; });
    b.addEventListener('mouseleave', () => b.style.transform = '');
  });

  /* Counters */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, to = +el.dataset.count, t0 = performance.now(), dur = 1600;
    (function tick(t) { const p = Math.min((t - t0) / dur, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); })(t0);
  }), { threshold: .5 });
  $$('[data-count]').forEach(el => cio.observe(el));

  /* Analitik: olaylar Google etiketiyle doğrudan Analytics'e gider */
  const olay = (ad, bilgi) => { try { if (typeof gtag === 'function') gtag('event', ad, bilgi || {}); } catch (e) {} };

  document.addEventListener('click', e => {
    const l = e.target.closest('a[href]'); if (!l) return;
    const h = l.getAttribute('href');
    let ev = null;
    if (h.startsWith('tel:')) ev = 'telefon_tiklama';
    else if (h.includes('wa.me/')) ev = 'whatsapp_tiklama';
    if (ev) olay(ev, { tiklama_yeri: (l.className || 'link').toString().split(' ')[0], sayfa_dili: EN ? 'en' : 'tr' });
  });

  /* Bilgi formu -> e-posta (form-gonder.php) */
  const formT0 = Date.now();
  $$('.wa-form').forEach(form => form.addEventListener('submit', async e => {
    e.preventDefault();
    const msg = $('.form-msg', form), btn = $('button[type=submit]', form), bt = $('.bt', btn);
    const say = (txt, cls) => { msg.textContent = txt; msg.className = 'form-msg ' + (cls || ''); };
    const ad = form.ad.value.trim(), tel = form.tel.value.replace(/\D/g, '');
    $$('input,textarea', form).forEach(i => i.classList.remove('bad'));
    if (ad.length < 2) { form.ad.classList.add('bad'); form.ad.focus(); return say(t('Lütfen adınızı ve soyadınızı yazın.', 'Please enter your full name.'), 'err'); }
    if (tel.length < 10 || tel.length > 15) { form.tel.classList.add('bad'); form.tel.focus(); return say(t('Lütfen geçerli bir telefon numarası yazın.', 'Please enter a valid phone number.'), 'err'); }
    const eski = bt.textContent; btn.disabled = true; bt.textContent = t('Gönderiliyor…', 'Sending…'); say('');
    try {
      const fd = new FormData(form); fd.set('insan', 'evet-' + (Date.now() - formT0));
      const r = await fetch(form.action, { method: 'POST', body: fd });
      const d = await r.json().catch(() => ({}));
      if (d.ok) {
        olay('form_gonderildi', { form_program: form.program.value, sayfa_dili: EN ? 'en' : 'tr' });
        const sonra = form.sonra && form.sonra.value;
        if (sonra) { setTimeout(() => { location.href = sonra; }, 400); }
        form.reset();
        say(t('Teşekkürler! Mesajınız bize ulaştı, en kısa sürede sizi arayacağız.', "Thank you! We've received your message and will call you soon."), 'ok');
      } else if (d.kod === 'sinir') {
        say(t('Çok fazla deneme yapıldı. Lütfen biraz sonra tekrar deneyin ya da bizi arayın.', 'Too many attempts. Please try again later or call us.'), 'err');
      } else { throw new Error(d.kod || 'hata'); }
    } catch (err) {
      say(t('Mesaj gönderilemedi. Lütfen 0 505 014 72 08 numarasından bizi arayın ya da WhatsApp\'tan yazın.', "Your message couldn't be sent. Please call us on 0 505 014 72 08 or message us on WhatsApp."), 'err');
    } finally { btn.disabled = false; bt.textContent = eski; }
  }));
  $$('.wa-form input, .wa-form textarea').forEach(i => i.addEventListener('input', () => i.classList.remove('bad')));

  /* ===== Hızlı Matematik ===== */
  if ($('#mathGame')) (function () {
    const q = $('#mQ'), opts = $('#mOpts'), bar = $('#mTime'), st = $('#mStreak'), best = $('#mBest');
    let ans, streak = 0, hi = 0, timer, t0, LIMIT = 8000, locked = false;
    function next() {
      locked = false;
      const type = Math.random();
      let a, b, txt;
      if (type < .45) { a = 2 + Math.floor(Math.random() * 8); b = 2 + Math.floor(Math.random() * 8); ans = a * b; txt = `${a} × ${b}`; }
      else if (type < .75) { a = 10 + Math.floor(Math.random() * 60); b = 5 + Math.floor(Math.random() * 40); ans = a + b; txt = `${a} + ${b}`; }
      else { b = 2 + Math.floor(Math.random() * 8); ans = 2 + Math.floor(Math.random() * 9); a = ans * b; txt = `${a} ÷ ${b}`; }
      q.textContent = txt + ' = ?'; q.classList.remove('pop'); void q.offsetWidth; q.classList.add('pop');
      const set = new Set([ans]);
      while (set.size < 4) { const d = ans + (Math.floor(Math.random() * 11) - 5) || ans + 7; if (d > 0) set.add(d); }
      opts.innerHTML = '';
      [...set].sort(() => Math.random() - .5).forEach(v => {
        const btn = document.createElement('button'); btn.textContent = v;
        btn.onclick = () => pick(btn, v); opts.appendChild(btn);
      });
      t0 = performance.now(); cancelAnimationFrame(timer); run();
    }
    function run() {
      const p = 1 - (performance.now() - t0) / LIMIT;
      bar.style.transform = `scaleX(${Math.max(p, 0)})`;
      if (p <= 0) { fail(); return; }
      timer = requestAnimationFrame(run);
    }
    function pick(btn, v) {
      if (locked) return; locked = true; cancelAnimationFrame(timer);
      if (v === ans) { btn.classList.add('ok'); streak++; hi = Math.max(hi, streak); LIMIT = Math.max(3500, 8000 - streak * 300); }
      else { btn.classList.add('no'); $$('button', opts).find(b => +b.textContent === ans).classList.add('ok'); streak = 0; LIMIT = 8000; }
      st.textContent = streak; best.textContent = hi; setTimeout(next, 750);
    }
    function fail() { locked = true; $$('button', opts).find(b => +b.textContent === ans).classList.add('ok'); streak = 0; LIMIT = 8000; st.textContent = 0; setTimeout(next, 900); }
    let started = false;
    new IntersectionObserver(e => { if (e[0].isIntersecting && !started) { started = true; next(); } }, { threshold: .4 }).observe($('#mathGame'));
  })();

  /* ===== Koçluk planner ===== */
  if ($('#planner')) (function () {
    const lis = $$('#tasks li'), fg = $('#ringFg'), txt = $('#ringTxt');
    const upd = () => { const d = lis.filter(l => l.classList.contains('done')).length, p = d / lis.length; fg.style.strokeDashoffset = 100.5 * (1 - p); txt.textContent = Math.round(p * 100) + '%'; };
    lis.forEach(l => l.addEventListener('click', () => { l.classList.toggle('done'); upd(); }));
    let ran = false;
    new IntersectionObserver(e => {
      if (!e[0].isIntersecting || ran) return; ran = true;
      lis.slice(0, 4).forEach((l, i) => setTimeout(() => { l.classList.add('done'); upd(); }, 600 + i * 650));
    }, { threshold: .5 }).observe($('#planner'));
  })();

  /* ===== Hızını dene (okuma) ===== */
  if ($('#rStart')) (function () {
    const text = t('Okumak zihnin en güzel yolculuğudur. Gözlerin kelimeleri yakaladıkça hayal gücün kanatlanır. Düzenli çalışan her çocuk her gün biraz daha hızlı okur ve okuduğunu daha iyi anlar. Şimdi hızını biraz daha artırmaya ne dersin?',
                   'Reading is the most beautiful journey of the mind. As your eyes catch the words, your imagination takes flight. Every child who practises regularly reads a little faster each day and understands a little more. How about turning up the speed a bit?');
    const words = text.split(' '), el = $('#rWord'), r = $('#wpm'), v = $('#wpmVal'), btn = $('#rStart');
    let tm = null, i = 0;
    r.addEventListener('input', () => v.textContent = r.value);
    function stop(done) { clearTimeout(tm); tm = null; btn.textContent = done ? t('↻ Tekrar', '↻ Again') : t('▶ Başlat', '▶ Start'); }
    function step() {
      if (i >= words.length) { el.textContent = t('🎉 Harika!', '🎉 Great!'); stop(true); return; }
      el.textContent = words[i++]; tm = setTimeout(step, 60000 / r.value);
    }
    btn.addEventListener('click', () => {
      if (tm) { stop(); return; }
      i = 0; btn.textContent = t('■ Durdur', '■ Stop'); let c = 3;
      (function cd() { if (c) { el.textContent = c--; tm = setTimeout(cd, 500); } else step(); })();
    });
  })();

  /* ===== Schulte tablosu (dikkat) ===== */
  if ($('#sGrid')) (function () {
    const g = $('#sGrid'), tm = $('#sTime'), msg = $('#sMsg');
    let nextN = 1, t0 = 0, raf;
    function build() {
      nextN = 1; t0 = 0; cancelAnimationFrame(raf); tm.textContent = '0.0'; msg.innerHTML = t('Sıradaki', 'Next') + ': <b>1</b>';
      const nums = Array.from({ length: 16 }, (_, i) => i + 1).sort(() => Math.random() - .5);
      g.innerHTML = '';
      nums.forEach(n => {
        const b = document.createElement('button'); b.textContent = n;
        b.onclick = () => {
          if (n !== nextN) { b.classList.remove('miss'); void b.offsetWidth; b.classList.add('miss'); return; }
          if (n === 1) { t0 = performance.now(); tick(); }
          b.classList.add('hit'); nextN++;
          if (nextN > 16) { cancelAnimationFrame(raf); msg.innerHTML = `🎉 ${t('Süper!', 'Super!')} <b>${tm.textContent} ${t('sn', 's')}</b>`; }
          else msg.innerHTML = `${t('Sıradaki', 'Next')}: <b>${nextN}</b>`;
        };
        g.appendChild(b);
      });
    }
    function tick() { tm.textContent = ((performance.now() - t0) / 1000).toFixed(1); raf = requestAnimationFrame(tick); }
    $('#sReset').onclick = build; build();
  })();

  /* ===== Örüntü bulmacası (bilsem) ===== */
  if ($('#pSeq')) (function () {
    const C = ['#3B82F6', '#E4572E', '#2BB3A3', '#D4A73A', '#7C3AED'];
    const S = {
      circle: c => `<circle cx="20" cy="20" r="15" fill="${c}"/>`,
      square: c => `<rect x="6" y="6" width="28" height="28" rx="5" fill="${c}"/>`,
      tri: c => `<path d="M20 5 36 34H4z" fill="${c}"/>`,
      star: c => `<path d="M20 3l4.9 10.5 11.1 1.2-8.3 7.6 2.3 11.2L20 28l-10 5.5 2.3-11.2L4 14.7l11.1-1.2z" fill="${c}"/>`,
      arrow: (c, rot) => `<g transform="rotate(${rot} 20 20)"><path d="M20 5 33 20H24V35H16V20H7z" fill="${c}"/></g>`
    };
    const svg = (inner) => `<svg class="sh" viewBox="0 0 40 40" style="stroke:none">${inner}</svg>`;
    const seqEl = $('#pSeq'), optEl = $('#pOpts'), msg = $('#pMsg'), sc = $('#pScore'); let score = 0;
    const rnd = a => a[Math.floor(Math.random() * a.length)];
    function make() {
      const kind = Math.floor(Math.random() * 3); let seq, ans, wrong;
      if (kind === 0) { // AB AB A?
        const a = rnd(['circle', 'square', 'tri', 'star']); let b; do b = rnd(['circle', 'square', 'tri', 'star']); while (b === a);
        const ca = rnd(C), cb = rnd(C);
        seq = [S[a](ca), S[b](cb), S[a](ca), S[b](cb), S[a](ca)]; ans = S[b](cb);
        wrong = [S[a](ca), S[b](ca === cb ? C[(C.indexOf(cb) + 1) % 5] : ca)];
      } else if (kind === 1) { // rotating arrow
        const c = rnd(C), st = rnd([45, 90]);
        seq = [0, 1, 2, 3].map(i => S.arrow(c, i * st)); ans = S.arrow(c, 4 * st);
        wrong = [S.arrow(c, 3 * st), S.arrow(c, 4 * st + 90)];
      } else { // color cycle
        const sh = rnd(['circle', 'square', 'star']), cs = [...C].sort(() => Math.random() - .5).slice(0, 3);
        seq = [0, 1, 2, 3, 4].map(i => S[sh](cs[i % 3])); ans = S[sh](cs[5 % 3]);
        wrong = [S[sh](cs[0]), S[sh](cs[1])];
      }
      seqEl.innerHTML = seq.map((s, i) => svg(s).replace('class="sh"', `class="sh" style="animation-delay:${i * 90}ms;stroke:none"`)).join('') + '<span class="q">?</span>';
      const all = [{ h: ans, ok: true }, ...wrong.map(h => ({ h, ok: false }))].sort(() => Math.random() - .5);
      optEl.innerHTML = '';
      all.forEach(o => {
        const b = document.createElement('button'); b.innerHTML = svg(o.h);
        b.onclick = () => {
          if (o.ok) { b.classList.add('ok'); score++; sc.textContent = score; msg.textContent = rnd(t(['Harika! 🌟', 'Süpersin! 🚀', 'Tam isabet! 🎯'], ['Great! 🌟', "You're a star! 🚀", 'Spot on! 🎯'])); setTimeout(make, 900); }
          else { b.classList.add('no'); msg.textContent = t('Bir daha dene, sen yaparsın! 💪', 'Try again, you can do it! 💪'); setTimeout(() => b.classList.remove('no'), 500); }
        };
        optEl.appendChild(b);
      });
    }
    make();
  })();
})();

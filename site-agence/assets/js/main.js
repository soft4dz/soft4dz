/* SOFT4DZ — site agence : en-tête, menu mobile, héro au scroll, apparitions. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // En-tête opaque après le haut de page + barre d'action mobile
  const hd = $('.hd'), mbar = $('.mbar');
  const onScroll = () => {
    const y = scrollY;
    hd && hd.classList.toggle('sc', y > 30);
    mbar && mbar.classList.toggle('on', y > innerHeight * 0.9);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menu mobile
  const drawer = $('.drawer');
  $('.burger')?.addEventListener('click', () => { drawer.classList.add('open'); document.body.style.overflow = 'hidden'; });
  const close = () => { drawer.classList.remove('open'); document.body.style.overflow = ''; };
  $('.drawer .x')?.addEventListener('click', close);
  $$('.drawer a').forEach(a => a.addEventListener('click', close));

  // Apparitions au scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(el => io.observe(el));

  // Héro : travelling avant sur l'image, piloté par le scroll (canvas)
  const hero = $('.hero');
  if (!hero) return;
  const cv = $('canvas', hero), ctx = cv.getContext('2d');
  const stages = $$('.stage', hero), bar = $('.bar b', hero);
  const rtl = document.documentElement.dir === 'rtl';
  const img = new Image();
  img.src = matchMedia('(max-width:820px)').matches ? hero.dataset.img.replace('hero.webp', 'hero-m.webp') : hero.dataset.img;
  let p = 0, cur = 0, ready = false, raf = 0;

  const size = () => {
    const d = Math.min(devicePixelRatio || 1, 2);
    cv.width = cv.clientWidth * d; cv.height = cv.clientHeight * d;
    draw();
  };
  const draw = () => {
    if (!ready) return;
    const W = cv.width, H = cv.height;
    const zoom = 1.04 + cur * 0.42;                 // avance de 42 % dans la scène
    const s = Math.max(W / img.width, H / img.height) * zoom;
    const w = img.width * s, h = img.height * s;
    const fx = 0.62, fy = W < H ? 0.3 : 0.5;     // sur mobile, la scène est placée en haut                      // point de fuite : les panneaux de verre
    const x = (W - w) * fx;
    const y = (H - h) * fy - cur * H * 0.04;
    ctx.save();
    ctx.clearRect(0, 0, W, H);
    if (rtl) { ctx.translate(W, 0); ctx.scale(-1, 1); }   // version arabe : scène en miroir
    ctx.drawImage(img, x, y, w, h);
    ctx.restore();
  };
  const tick = () => {
    cur += (p - cur) * (reduce ? 1 : 0.12);         // lissage
    draw();
    if (Math.abs(p - cur) > 0.0005) raf = requestAnimationFrame(tick); else raf = 0;
  };
  const progress = () => {
    const r = hero.getBoundingClientRect();
    const total = hero.offsetHeight - innerHeight;
    p = Math.min(1, Math.max(0, -r.top / total));
    if (bar) bar.style.width = (p * 100) + '%';
    const i = Math.min(stages.length - 1, Math.floor(p * stages.length * 0.999));
    stages.forEach((s, k) => s.classList.toggle('on', k === i));
    if (!raf) raf = requestAnimationFrame(tick);
  };
  img.onload = () => { ready = true; size(); progress(); };
  addEventListener('resize', size);
  addEventListener('scroll', progress, { passive: true });
  stages[0]?.classList.add('on');
})();

// Message après envoi du formulaire de devis
(() => {
  const q = new URLSearchParams(location.search);
  if (!q.has('envoye') && !q.has('erreur')) return;
  const ok = q.has('envoye'), lang = document.documentElement.lang;
  const txt = {
    fr: ok ? 'Merci ! Votre demande est bien envoyée, nous vous répondons sous 24 h.' : "L'envoi a échoué. Écrivez-nous sur WhatsApp, nous vous répondons rapidement.",
    ar: ok ? 'شكرًا! تم إرسال طلبك، سنرد عليك خلال 24 ساعة.' : 'تعذّر الإرسال. راسلنا على واتساب وسنرد عليك بسرعة.',
    en: ok ? "Thank you! Your request was sent, we'll reply within 24 hours." : 'Sending failed. Message us on WhatsApp and we will reply quickly.'
  }[lang] || '';
  const f = document.querySelector('form.dv');
  if (!f) return;
  const n = document.createElement('p');
  n.className = 'full';
  n.setAttribute('role', 'status');
  n.style.cssText = `padding:14px 16px;border-radius:12px;font-weight:700;background:${ok ? 'rgba(43,196,160,.15)' : 'rgba(242,140,40,.15)'};color:${ok ? '#7ff0d2' : '#ffc58a'}`;
  n.textContent = txt;
  f.prepend(n);
})();

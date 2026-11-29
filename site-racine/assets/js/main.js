/* SOFT4DZ — site racine : en-tête, menu, apparitions, rosace, services, méthode. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // En-tête et barre mobile
  const hdr = $('.hdr'), mbar = $('.mbar');
  const onScroll = () => {
    hdr && hdr.classList.toggle('sc', scrollY > 20);
    mbar && mbar.classList.toggle('on', scrollY > innerHeight * 0.8);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menu mobile
  const drawer = $('.drawer'), burger = $('.burger');
  const setMenu = open => {
    drawer.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger?.addEventListener('click', () => setMenu(true));
  $('.drawer .x')?.addEventListener('click', () => setMenu(false));
  $$('.drawer a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => e.key === 'Escape' && drawer?.classList.contains('open') && setMenu(false));

  // Apparitions au défilement
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px' });
  $$('.rv').forEach(el => io.observe(el));

  // Rosace du héro : les écrans de nos réalisations défilent au centre
  const shots = $$('.rosace .shot img');
  if (shots.length > 1 && !reduce) {
    let i = 0;
    setInterval(() => {
      if (document.hidden) return;
      shots[i].classList.remove('on');
      i = (i + 1) % shots.length;
      shots[i].classList.add('on');
    }, 3200);
  }

  // Services : l'écran suit la ligne survolée, focalisée ou touchée
  const rows = $$('.rows li'), screens = $$('.screen img');
  const show = key => {
    rows.forEach(r => r.classList.toggle('on', r.dataset.k === key));
    screens.forEach(s => s.classList.toggle('on', s.dataset.k === key));
  };
  rows.forEach(r => {
    ['mouseenter', 'focus', 'click'].forEach(ev => r.addEventListener(ev, () => show(r.dataset.k)));
    r.addEventListener('keydown', e => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), show(r.dataset.k)));
  });

  // Effets liés au défilement (rosace, dunes, méthode), un seul calcul par image
  const rosace = $('.rosace svg'), dunes = $('.hero .dunes'), hero = $('.hero');
  const method = $('.method'), steps = $$('.steps li'), prog = $('.steps .prog'), mshots = $$('.method .screen img');
  let ticking = false;
  const frame = () => {
    ticking = false;
    const vh = innerHeight;
    if (!reduce && hero) {
      const r = hero.getBoundingClientRect();
      const t = Math.min(1, Math.max(0, -r.top / r.height));
      if (rosace) rosace.style.transform = `rotate(${t * 40}deg) scale(${1 - t * 0.08})`;
      if (dunes) dunes.style.transform = `translateY(${t * -30}px) scaleY(${1 + t * 0.5})`;
    }
    if (method && steps.length) {
      const r = method.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (vh * 0.6 - r.top) / r.height));
      prog?.style.setProperty('--p', p.toFixed(3));
      const k = Math.min(steps.length - 1, Math.floor(p * steps.length * 0.999));
      steps.forEach((s, j) => s.classList.toggle('on', j === k));
      mshots.forEach((s, j) => s.classList.toggle('on', j === k));
    }
  };
  const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', req);
  frame();
})();

// Message après envoi du formulaire de devis (retour de contact.php sans JavaScript)
(() => {
  const q = new URLSearchParams(location.search);
  if (!q.has('envoye') && !q.has('erreur')) return;
  const ok = q.has('envoye'), lang = document.documentElement.lang;
  const txt = {
    fr: ok ? 'Merci, votre demande de devis est envoyée.' : "L'envoi a échoué. Écrivez-nous sur WhatsApp.",
    ar: ok ? 'شكرًا، تم إرسال طلب عرض السعر.' : 'تعذّر الإرسال. راسلنا على واتساب.',
    en: ok ? 'Thank you, your quote request was sent.' : 'Sending failed. Message us on WhatsApp.'
  }[lang];
  const st = document.querySelector('[data-status]');
  if (st) { st.textContent = txt; st.hidden = false; st.style.color = ok ? '#127f8c' : '#c8102e'; }
})();

// Envoi du formulaire sans quitter la page
(() => {
  const f = document.querySelector('form.dv'), st = document.querySelector('[data-status]');
  if (!f || !st) return;
  f.addEventListener('submit', async e => {
    if (!f.checkValidity()) return;          // le navigateur montre les champs à corriger
    e.preventDefault();
    const btn = f.querySelector('button[type=submit]'), lang = document.documentElement.lang;
    const T = { fr: ['Envoi…', 'Merci, votre demande de devis est envoyée.', "L'envoi a échoué. Écrivez-nous sur WhatsApp."],
                ar: ['جارٍ الإرسال…', 'شكرًا، تم إرسال طلب عرض السعر.', 'تعذّر الإرسال. راسلنا على واتساب.'],
                en: ['Sending…', 'Thank you, your quote request was sent.', 'Sending failed. Message us on WhatsApp.'] }[lang];
    btn.disabled = true; st.hidden = false; st.style.color = ''; st.textContent = T[0];
    try {
      const r = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } });
      const ok = r.ok && (await r.json().catch(() => ({}))).ok;
      st.textContent = ok ? T[1] : T[2]; st.style.color = ok ? '#127f8c' : '#c8102e';
      if (ok) f.reset();
    } catch { st.textContent = T[2]; st.style.color = '#c8102e'; }
    btn.disabled = false;
  });
})();

// Ouverture locale (double-clic sur index.html) : les liens de langue pointent vers le fichier index.html
if (location.protocol === 'file:') {
  document.querySelectorAll('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (/^(\.\.?\/|ar\/|en\/|\.\.\/(ar|en)\/)$/.test(h) || h === './' || h === '../') a.setAttribute('href', h + 'index.html');
  });
}

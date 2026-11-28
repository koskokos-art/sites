/* Кейс: калькулятор, маска телефона, форма заявки, анимации */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const money = new Intl.NumberFormat('uk-UA');
  const slug = location.pathname.split('/').filter(Boolean).pop();

  /* header */
  const hdr = $('.hdr');
  const onScroll = () => hdr && hdr.classList.toggle('scrolled', scrollY > 6);
  onScroll(); addEventListener('scroll', onScroll, { passive: true });

  /* reveal */
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    $$('.rv').forEach((el) => io.observe(el));
  } else $$('.rv').forEach((el) => el.classList.add('in'));

  /* калькулятор */
  const calcForm = $('#calcForm');
  const size = $('#size');
  const sizeOut = $('#sizeOut');
  let lastEstimate = null;

  const state = () => ({
    size: size ? Number(size.value) : null,
    work_type: (calcForm && $( 'input[name=work_type]:checked', calcForm) || {}).value || null,
    options: calcForm ? $$('input[name=options]:checked', calcForm).map((i) => i.value) : [],
  });

  async function recalc() {
    if (!calcForm || !size) return;
    const unit = size.dataset.unit || '';
    sizeOut.textContent = size.value + ' ' + unit;
    const S = window.STATIC;
    if (S && S.calc) {
      const st = state();
      const size0 = Math.max(S.calc.min, Math.min(S.calc.max, st.size));
      const rate = (S.calc.types[st.work_type] || Object.values(S.calc.types)[0]).rate;
      const extra = st.options.reduce((a, o) => a + ((S.calc.options[o] || {}).rate || 0), 0);
      const mid0 = size0 * (rate + extra);
      const d = {
        size: size0,
        type_label: (S.calc.types[st.work_type] || Object.values(S.calc.types)[0]).label,
        mid: Math.floor(mid0 / 100) * 100,
        low: Math.floor(mid0 * 0.9 / 100) * 100,
        high: Math.floor(mid0 * 1.15 / 100) * 100,
      };
      lastEstimate = d;
      $('#priceLow').textContent = money.format(d.low);
      $('#priceHigh').textContent = money.format(d.high);
      $('#calcNote').textContent = `${d.type_label} · ${d.size} ${unit} · орієнтир ${money.format(d.mid)} ₴`;
      return;
    }
    try {
      const r = await fetch(`/api/${slug}/estimate`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(state()),
      });
      const d = await r.json();
      lastEstimate = d;
      $('#priceLow').textContent = money.format(d.low);
      $('#priceHigh').textContent = money.format(d.high);
      $('#calcNote').textContent = `${d.type_label} · ${d.size} ${unit} · орієнтир ${money.format(d.mid)} ₴`;
    } catch { $('#calcNote').textContent = 'Не вдалось порахувати — зателефонуйте, порахуємо вручну'; }
  }
  if (calcForm) {
    size.addEventListener('input', recalc);
    $$('input', calcForm).forEach((i) => i.addEventListener('change', recalc));
    recalc();
    calcForm.addEventListener('submit', (ev) => {
      ev.preventDefault();
      const hint = $('#calcHint');
      if (lastEstimate && hint) {
        hint.hidden = false;
        hint.textContent = `До заявки додамо розрахунок: ${lastEstimate.type_label}, ${lastEstimate.size} — ${money.format(lastEstimate.low)}–${money.format(lastEstimate.high)} ₴`;
      }
      $('#lead').scrollIntoView({ behavior: 'smooth' });
      setTimeout(() => $('#leadForm input[name=name]')?.focus({ preventScroll: true }), 500);
    });
  }

  /* телефон */
  const phone = $('#leadForm input[name=phone]');
  const fmt = (v) => {
    let d = v.replace(/\D/g, '');
    if (d.startsWith('380')) d = d.slice(2); else if (d.startsWith('80')) d = d.slice(1); else if (d.startsWith('0')) d = d.slice(1);
    d = d.slice(0, 9);
    let o = '+380';
    if (d.length) o += ' ' + d.slice(0, 2);
    if (d.length > 2) o += ' ' + d.slice(2, 5);
    if (d.length > 5) o += ' ' + d.slice(5, 7);
    if (d.length > 7) o += ' ' + d.slice(7, 9);
    return o;
  };
  if (phone) {
    phone.addEventListener('focus', () => { if (!phone.value) phone.value = '+380 '; });
    phone.addEventListener('input', () => { phone.value = fmt(phone.value); });
  }

  /* форма */
  const form = $('#leadForm');
  const err = $('#formErr');
  form?.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    err.hidden = true;
    const fd = new FormData(form);
    const payload = {
      name: (fd.get('name') || '').toString().trim(),
      phone: (fd.get('phone') || '').toString().trim(),
      comment: (fd.get('comment') || '').toString().trim(),
      company: (fd.get('company') || '').toString(),
      consent: fd.get('consent') === 'on',
      ...state(), source: 'case',
    };
    if (payload.name.length < 2) { err.hidden = false; err.textContent = 'Вкажіть, як до вас звертатися'; return; }
    const digits = payload.phone.replace(/\D/g, '');
    if (digits.length !== 12 || !digits.startsWith('380')) {
      err.hidden = false; err.textContent = 'Телефон у форматі +380 XX XXX XX XX'; return;
    }
    if (!payload.consent) { err.hidden = false; err.textContent = 'Потрібна згода на обробку даних'; return; }

    const btn = $('#leadBtn');
    btn.disabled = true; const prev = btn.textContent; btn.textContent = 'Надсилаємо…';
    if (window.STATIC) {
      try {
        const store = JSON.parse(localStorage.getItem('demo_leads') || '[]');
        store.push({ ...payload, slug, at: new Date().toISOString() });
        localStorage.setItem('demo_leads', JSON.stringify(store));
      } catch {}
      form.hidden = true;
      const done0 = $('#leadDone'); done0.hidden = false;
      $('#doneText').textContent = 'Демо: заявку збережено локально (на живому сайті вона йде в базу й месенджер).';
      done0.scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    try {
      const r = await fetch(`/api/${slug}/leads`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
      });
      const d = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(d.detail || 'Не вдалось надіслати');
      form.hidden = true;
      const done = $('#leadDone'); done.hidden = false;
      if (d.duplicate) $('#doneText').textContent = 'Ця заявка вже в нас — зв\'яжемось найближчим часом.';
      done.scrollIntoView({ behavior: 'smooth', block: 'center' });
    } catch (ex) {
      err.hidden = false; err.textContent = ex.message || 'Помилка мережі';
      btn.disabled = false; btn.textContent = prev;
    }
  });
})();
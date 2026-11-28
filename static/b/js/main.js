/* BudLine landing — interactions + backend calls */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const money = new Intl.NumberFormat('uk-UA');

  /* ---------- header ---------- */
  const hdr = $('.hdr');
  const onScroll = () => hdr.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const burger = $('#burger');
  burger?.addEventListener('click', () => {
    const open = hdr.classList.toggle('is-open');
    burger.setAttribute('aria-expanded', String(open));
  });
  $$('.nav a').forEach(a => a.addEventListener('click', () => {
    hdr.classList.remove('is-open');
    burger?.setAttribute('aria-expanded', 'false');
  }));

  /* ---------- reveal on scroll ---------- */
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    $$('.reveal').forEach(el => io.observe(el));
  } else {
    $$('.reveal').forEach(el => el.classList.add('in'));
  }

  /* ---------- calculator ---------- */
  const calcForm = $('#calcForm');
  const area = $('#area');
  const areaOut = $('#areaOut');
  const priceLow = $('#priceLow');
  const priceHigh = $('#priceHigh');
  const calcNote = $('#calcNote');
  const calcOutVal = $('.calc__out-val');
  let lastEstimate = null;
  let timer = null;

  const calcState = () => ({
    area: Number(area.value),
    work_type: ($('input[name=work_type]:checked', calcForm) || {}).value || 'capital',
    options: $$('input[name=options]:checked', calcForm).map(i => i.value),
  });

  async function recalc() {
    const state = calcState();
    areaOut.textContent = String(state.area);
    calcOutVal.classList.add('is-loading');
    const S = window.STATIC;
    if (S && S.calc) {
      const st = state();
      const base = (S.calc.types[st.work_type] || S.calc.types.capital).rate;
      const extra = st.options.reduce((a, o) => a + ((S.calc.options[o] || {}).rate || 0), 0);
      const mid0 = st.area * (base + extra);
      const d = { area: st.area, work_label: (S.calc.types[st.work_type] || S.calc.types.capital).label,
                  mid: Math.floor(mid0 / 1000) * 1000, low: Math.floor(mid0 * 0.92 / 1000) * 1000,
                  high: Math.floor(mid0 * 1.12 / 1000) * 1000 };
      lastEstimate = d;
      priceLow.textContent = money.format(d.low);
      priceHigh.textContent = money.format(d.high);
      calcNote.textContent = `${d.work_label} · ${d.area} м² · ${money.format(d.mid)} ₴ за орієнтир`;
      calcOutVal.classList.remove('is-loading');
      return;
    }
    try {
      const r = await fetch('/api/estimate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(state),
      });
      if (!r.ok) throw new Error('estimate failed');
      const d = await r.json();
      lastEstimate = d;
      priceLow.textContent = money.format(d.low);
      priceHigh.textContent = money.format(d.high);
      calcNote.textContent = `${d.work_label} · ${d.area} м² · ${Math.round(d.mid).toLocaleString('uk-UA')} ₴ за орієнтир`;
      calcOutVal.classList.remove('is-loading');
    } catch (e) {
      calcNote.textContent = 'Не вдалось порахувати — зателефонуйте, порахуємо вручну';
      calcOutVal.classList.remove('is-loading');
    }
  }

  if (calcForm) {
    const debounced = () => { clearTimeout(timer); timer = setTimeout(recalc, 220); };
    area.addEventListener('input', () => { areaOut.textContent = area.value; debounced(); });
    $$('input', calcForm).forEach(i => i.addEventListener('change', debounced));
    recalc();

    calcForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const hint = $('#calcHint');
      if (lastEstimate) {
        hint.hidden = false;
        hint.textContent = `До заявки додамо розрахунок: ${lastEstimate.work_label}, ${lastEstimate.area} м² — ${money.format(lastEstimate.low)}–${money.format(lastEstimate.high)} ₴`;
      }
      const nameField = $('#leadForm input[name=name]');
      $('#lead').scrollIntoView({ behavior: 'smooth', block: 'start' });
      setTimeout(() => nameField?.focus({ preventScroll: true }), 600);
    });
  }

  /* ---------- phone mask ---------- */
  const phoneInput = $('#leadForm input[name=phone]');
  const formatPhone = (v) => {
    let d = v.replace(/\D/g, '');
    if (d.startsWith('380')) d = d.slice(2);
    else if (d.startsWith('80')) d = d.slice(1);
    else if (d.startsWith('0')) d = d.slice(1);
    d = d.slice(0, 9);
    let out = '+380';
    if (d.length) out += ' ' + d.slice(0, 2);
    if (d.length > 2) out += ' ' + d.slice(2, 5);
    if (d.length > 5) out += ' ' + d.slice(5, 7);
    if (d.length > 7) out += ' ' + d.slice(7, 9);
    return out;
  };
  if (phoneInput) {
    phoneInput.addEventListener('focus', () => { if (!phoneInput.value) phoneInput.value = '+380 '; });
    phoneInput.addEventListener('input', () => {
      const pos = phoneInput.value.length;
      phoneInput.value = formatPhone(phoneInput.value);
      if (pos === 0) phoneInput.value = '';
    });
  }

  /* ---------- lead form ---------- */
  const leadForm = $('#leadForm');
  const formErr = $('#formErr');
  const leadBtn = $('#leadBtn');
  const doneBox = $('#leadDone');
  const doneText = $('#doneText');

  const showErr = (msg) => { formErr.hidden = false; formErr.textContent = msg; };
  const clearErr = () => { formErr.hidden = true; formErr.textContent = ''; };

  leadForm?.addEventListener('submit', async (e) => {
    e.preventDefault();
    clearErr();

    const fd = new FormData(leadForm);
    const state = calcState();
    const payload = {
      name: (fd.get('name') || '').toString().trim(),
      phone: (fd.get('phone') || '').toString().trim(),
      comment: (fd.get('comment') || '').toString().trim(),
      company: (fd.get('company') || '').toString(),
      consent: fd.get('consent') === 'on',
      area: state.area,
      work_type: state.work_type,
      options: state.options,
      source: 'landing',
    };

    if (payload.name.length < 2) return showErr('Вкажіть, як до вас звертатися');
    const digits = payload.phone.replace(/\D/g, '');
    if (digits.length !== 12 || !digits.startsWith('380')) return showErr('Вкажіть номер у форматі +380 XX XXX XX XX');
    if (!payload.consent) return showErr('Потрібна згода на обробку персональних даних');

    leadForm.classList.add('is-sending');
    leadBtn.disabled = true;
    const prev = leadBtn.innerHTML;
    leadBtn.innerHTML = 'Надсилаємо…';

    if (window.STATIC) {
      try {
        const store = JSON.parse(localStorage.getItem('demo_leads') || '[]');
        store.push({ ...payload, slug: 'budera', at: new Date().toISOString() });
        localStorage.setItem('demo_leads', JSON.stringify(store));
      } catch {}
      leadForm.hidden = true;
      doneBox.hidden = false;
      doneBox.scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    try {
      const r = await fetch('/api/leads', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      const data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(data.detail || 'Не вдалось надіслати заявку');
      leadForm.hidden = true;
      doneBox.hidden = false;
      if (data.duplicate) doneText.textContent = 'Ця заявка вже в нас — зателефонуємо найближчим часом.';
      doneBox.scrollIntoView({ behavior: 'smooth', block: 'center' });
      if (window.ym) window.ym(0, 'reachGoal', 'lead');
    } catch (err) {
      showErr(err.message || 'Помилка мережі. Спробуйте ще раз або зателефонуйте.');
      leadForm.classList.remove('is-sending');
      leadBtn.disabled = false;
      leadBtn.innerHTML = prev;
    }
  });
})();
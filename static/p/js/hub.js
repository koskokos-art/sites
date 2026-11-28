/* Витрина портфолио: маска телефона + заявка */
(() => {
  const $ = (s) => document.querySelector(s);
  const phone = $('#hubForm input[name=phone]');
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

  const form = $('#hubForm');
  const err = $('#hubErr');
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
      source: 'hub',
    };
    if (payload.name.length < 2 || payload.phone.replace(/\D/g, '').length !== 12) {
      err.hidden = false; err.textContent = "Вкажіть ім'я та телефон у форматі +380 XX XXX XX XX"; return;
    }
    if (!payload.consent) { err.hidden = false; err.textContent = 'Потрібна згода на обробку даних'; return; }
    const btn = form.querySelector('button');
    btn.disabled = true; const prev = btn.textContent; btn.textContent = 'Надсилаємо…';
    if (window.STATIC) {
      try {
        const store = JSON.parse(localStorage.getItem('demo_leads') || '[]');
        store.push({ ...payload, slug: 'portfolio', at: new Date().toISOString() });
        localStorage.setItem('demo_leads', JSON.stringify(store));
      } catch {}
      form.hidden = true; document.querySelector('#hubDone').hidden = false;
      return;
    }
    try {
      const r = await fetch('/api/portfolio/leads', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
      });
      const d = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(d.detail || 'Не вдалось надіслати');
      form.hidden = true; $('#hubDone').hidden = false;
    } catch (ex) {
      err.hidden = false; err.textContent = ex.message || 'Помилка мережі';
      btn.disabled = false; btn.textContent = prev;
    }
  });
})();
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Три демо-статті з різною структурою, формою запису і хуком на сайт."""
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites/statti")
OUT.mkdir(parents=True, exist_ok=True)
SITE = "https://koskokos-art.github.io/sites/dent.html"

BASE_CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:18px;line-height:1.68;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit}
img{max-width:100%;display:block}
.wrap{width:min(860px,100% - 40px);margin:0 auto}
.wide{width:min(1120px,100% - 40px);margin:0 auto}
.progress{position:fixed;top:0;left:0;height:2px;width:0;background:var(--acc);z-index:60;transition:width .1s linear}
.hdr{position:sticky;top:0;z-index:50;background:rgba(247,244,238,.86);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.hdr__in{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:13px 0}
.logo{font-family:var(--sans);font-weight:800;letter-spacing:.16em;font-size:16px;text-decoration:none}
.hdr__nav{display:flex;gap:22px;align-items:center;font-size:14px;color:var(--muted)}
.hdr__nav a{text-decoration:none;transition:color .2s}
.hdr__nav a:hover{color:var(--ink)}
.hdr__cta{background:var(--ink);color:#fff !important;padding:10px 18px;border-radius:100px;font-size:13px;font-weight:600}
@media (max-width:760px){.hdr__nav a:not(.hdr__cta){display:none}}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);display:flex;align-items:center;gap:10px;margin:0 0 14px}
.eyebrow i{width:26px;height:1px;background:var(--acc)}
h1,h2,h3{margin:0;font-family:var(--serif);font-weight:600;letter-spacing:-.01em}
h1{font-size:clamp(38px,5.4vw,68px);line-height:1.02}
h2{font-size:clamp(28px,3.6vw,44px);line-height:1.06;margin-bottom:14px}
h3{font-size:24px;line-height:1.15}
p{margin:0 0 18px}
.lead{font-size:21px;color:var(--muted);margin-top:18px;max-width:58ch}
em.s{font-family:var(--serif);font-style:italic;color:var(--acc)}
.hero{padding:66px 0 40px;position:relative}
.meta{display:flex;gap:18px;flex-wrap:wrap;font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:26px}
.meta span{display:flex;align-items:center;gap:8px}
.meta b{width:6px;height:6px;border-radius:50%;background:var(--acc);display:block}
.sec{padding:54px 0;border-top:1px solid var(--line)}
.sec--plain{border-top:0;padding-top:20px}
.hook{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:30px;display:grid;grid-template-columns:1.2fr .8fr;gap:26px;align-items:center;margin:40px 0}
.hook h3{font-size:30px;margin-bottom:8px}
.hook p{color:var(--muted);margin:0;font-size:16px}
.hook .btn{justify-self:end}
@media (max-width:720px){.hook{grid-template-columns:1fr}.hook .btn{justify-self:start}}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--acc);color:#fff;border:0;border-radius:100px;padding:15px 28px;font-family:var(--sans);font-weight:700;font-size:15px;text-decoration:none;cursor:pointer;transition:transform .25s var(--ease),box-shadow .25s,background .25s}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px rgba(0,0,0,.14);background:var(--acc-2)}
.btn--ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--line-2)}
.btn--ghost:hover{background:rgba(0,0,0,.04);box-shadow:inset 0 0 0 1px var(--ink)}
.btn--wide{width:100%}
table{width:100%;border-collapse:collapse;font-size:16px;margin:18px 0}
td,th{padding:13px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400}
td:last-child,th:last-child{text-align:right;font-family:var(--mono);font-size:14px;white-space:nowrap}
ul,ol{margin:0 0 18px;padding-left:22px}
li{margin-bottom:9px}
.note{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
/* form */
.book{display:grid;grid-template-columns:.9fr 1.1fr;gap:40px;align-items:start}
@media (max-width:820px){.book{grid-template-columns:1fr;gap:22px}}
form{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px;display:grid;gap:14px}
.f2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media (max-width:520px){.f2{grid-template-columns:1fr}}
label{display:block}
label span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
input,select,textarea{width:100%;min-width:0;padding:13px 15px;border:1px solid var(--line-2);border-radius:12px;background:#fff;font-family:var(--sans);font-size:16px;color:var(--ink);transition:border-color .2s,box-shadow .2s}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--acc);box-shadow:0 0 0 3px color-mix(in srgb,var(--acc) 14%,transparent)}
.err{color:#A8402A;font-size:14px;margin:0;display:none}
.ok{display:none;background:var(--panel);border:1px solid var(--acc);border-radius:20px;padding:30px;text-align:center}
.ok b{display:block;font-family:var(--serif);font-size:30px;margin-bottom:8px}
/* footer */
footer{border-top:1px solid var(--line);padding:30px 0 44px;margin-top:50px;font-size:13.5px;color:var(--muted)}
.ftr{display:flex;justify-content:space-between;gap:18px;flex-wrap:wrap}
/* reveal */
.rv{opacity:0;transform:translateY(24px);transition:opacity .8s var(--ease),transform .8s var(--ease);transition-delay:var(--d,0ms)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
"""

JS_COMMON = """
(function(){
  var bar=document.querySelector('.progress');
  function upd(){
    var h=document.documentElement.scrollHeight-window.innerHeight;
    bar.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
  }
  upd(); window.addEventListener('scroll',upd,{passive:true}); window.addEventListener('resize',upd);
})();
(function(){
  var els=document.querySelectorAll('.rv');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in');});return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  els.forEach(function(e){io.observe(e);});
})();
(function(){
  var f=document.getElementById('bookForm'); if(!f) return;
  var err=document.getElementById('fErr'), ok=document.getElementById('fOk'), btn=f.querySelector('button[type=submit]');
  var ph=f.querySelector('[name=phone]');
  if(ph) ph.addEventListener('input',function(){
    var d=ph.value.replace(/\\D/g,'');
    if(d.indexOf('380')===0) d=d.slice(2);
    if(d[0]!=='0') d='0'+d;
    d=d.slice(0,10);
    ph.value=d.length>1?('+380 ('+d.slice(1,3)+') '+d.slice(3,6)+'-'+d.slice(6,8)+'-'+d.slice(8,10)):'';
  });
  f.addEventListener('submit',function(e){
    e.preventDefault(); err.style.display='none';
    var name=f.name.value.trim(), digits=ph.value.replace(/\\D/g,'');
    if(name.length<2){err.textContent='Вкажіть, як до вас звертатися';err.style.display='block';return;}
    if(digits.length!==12){err.textContent='Телефон у форматі +380 XX XXX XX XX';err.style.display='block';return;}
    btn.textContent='Надсилаємо…'; btn.disabled=true;
    setTimeout(function(){f.style.display='none';ok.style.display='block';},450);
  });
})();
"""


def page(fn, title, desc, accent, accent2, bg, panel, ink, muted, body, extra_css="", extra_js=""):
    html = f"""<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Manrope:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--bg:{bg};--panel:{panel};--ink:{ink};--muted:{muted};--acc:{accent};--acc-2:{accent2};
--line:rgba(21,33,29,.12);--line-2:rgba(21,33,29,.35);
--serif:"Cormorant Garamond",Georgia,serif;--sans:"Manrope",-apple-system,sans-serif;--mono:"JetBrains Mono",monospace;
--ease:cubic-bezier(.2,.75,.25,1)}}
{BASE_CSS}
{extra_css}
</style>
</head>
<body>
<div class="progress"></div>
<header class="hdr"><div class="wide hdr__in">
  <a class="logo" href="{SITE}">ДЕМО</a>
  <nav class="hdr__nav">
    <a href="{SITE}">Про клініку</a>
    <a href="{SITE}#services">Послуги</a>
    <a href="{SITE}#calc">Ціни</a>
    <a class="hdr__cta" href="#book">Записатися</a>
  </nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wide ftr">
  <span>ДЕМО · стаття для прикладу</span>
  <span>Демонстраційний матеріал · ціни й терміни умовні</span>
</div></footer>
<script>{JS_COMMON}</script>
<script>{extra_js}</script>
</body>
</html>"""
    (OUT / fn).write_text(html, encoding="utf-8")
    print("written", fn)


FORM = """
  <form id="bookForm" novalidate>
    <div class="f2">
      <label><span>Ім'я *</span><input name="name" placeholder="Олена" autocomplete="name" required></label>
      <label><span>Телефон *</span><input name="phone" type="tel" placeholder="+380 __ ___ __ __" inputmode="tel" autocomplete="tel" required></label>
    </div>
    <div class="f2">
      <label><span>Послуга</span>
        <select name="service"><option>Консультація</option><option>Лікування карієсу</option><option>Професійна гігієна</option><option>Імплантація</option><option>Вініри</option></select>
      </label>
      <label><span>Зручний день</span><input name="date" type="date"></label>
    </div>
    <label><span>Коментар</span><textarea name="comment" rows="2" placeholder="Коротко, що турбує"></textarea></label>
    <p class="err" id="fErr"></p>
    <button class="btn btn--wide" type="submit">Записатися на консультацію</button>
    <p class="note" style="margin:0">Передзвонюємо протягом 15 хвилин у робочий час</p>
  </form>
  <div class="ok" id="fOk"><b>Дякуємо!</b>Заявку прийнято. Адміністратор зателефонує протягом 15 хвилин у робочий час.</div>
"""

# ------------------------------------------------------------------ 1
body1 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>01 · Ціни · 6 хв читання</p>
  <h1 class="rv" style="--d:80ms">Скільки насправді<br>коштує <em class="s">лікування зубів</em><br>у Києві</h1>
  <p class="lead rv" style="--d:160ms">Розібрали, з чого складається чек, чому «від 1 500 ₴» часто означає 6 000 ₴ і як попросити план, який не зміниться в кріслі.</p>
  <div class="meta rv" style="--d:240ms"><span><b></b>Оновлено 2026</span><span><b></b>Перевірено лікарем</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv">
    <h2>Головне в трьох пунктах</h2>
    <ul>
      <li><strong>Ціна лікування карієсу</strong> — від 1 800 до 3 200 ₴ за один зуб.</li>
      <li><strong>Найчастіша причина «зростання» чека</strong> — не сказали до початку, що входить у ціну.</li>
      <li><strong>Що просити завжди:</strong> письмовий план із цінами по кожному етапу.</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">З чого складається ціна</h2>
  <div class="rv">
    <table>
      <thead><tr><th>Послуга</th><th>Ціна</th></tr></thead>
      <tbody>
        <tr><td>Консультація та план лікування</td><td>0 ₴</td></tr>
        <tr><td>Лікування карієсу (пломба)</td><td>від 1 800 ₴</td></tr>
        <tr><td>Лікування каналів</td><td>від 4 800 ₴</td></tr>
        <tr><td>Професійна гігієна</td><td>від 1 400 ₴</td></tr>
        <tr><td>Імплантація (імплант + коронка)</td><td>від 22 000 ₴</td></tr>
      </tbody>
    </table>
  </div>
  <p class="rv">Це медиана ринку. Нижча ціна зазвичай означає коротший прийом або дешевші матеріали — варто питати, які саме.</p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Порахувати ваш випадок</h3>
      <p>На сайті є калькулятор: кілька питань — і видно вилку вартості. Без дзвінка.</p>
    </div>
    <a class="btn btn--ghost" href="{SITE}#calc">Відкрити калькулятор →</a>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Покажемо кошторис<br>до лікування</h2>
      <p class="lead" style="font-size:17px">Залиште номер — адміністратор передзвонить і підбере зручний час.</p>
    </div>
    <div class="rv" style="--d:100ms">{FORM}</div>
  </div>
</div></section>
</article>
"""
page("1-skilky-koshtuye-likuvannya.html",
     "Скільки коштує лікування зубів у Києві — розбір цін",
     "Розібрали, з чого складається ціна лікування зубів і як попросити план лікування.",
     "#1E5A4A", "#2E7A63", "#F7F4EE", "#FDFBF7", "#15211D", "#6C7A74", body1)

# ------------------------------------------------------------------ 2
body2 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>02 · Помилки · 5 хв</p>
  <h1 class="rv" style="--d:80ms">Імплантація:<br>5 помилок, які<br>коштують <em class="s">подвійно</em></h1>
  <p class="lead rv" style="--d:160ms">Дешевше зробити один раз добре, ніж двічі — тому що переробити імплант складніше, ніж поставити.</p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="mistakes">
    <article class="mist rv"><b>01</b><div><h3>Економія на знімку</h3><p>Без КТ лікар не бачить товщини кістки — і це лотерея на етапі встановлення.</p><span class="fix">Як правильно: КТ до плану, а не після.</span></div></article>
    <article class="mist rv" style="--d:80ms"><b>02</b><div><h3>Імплант без плану</h3><p>«Поставимо один — там розберемося» — це шлях до двох операцій замість однієї.</p><span class="fix">Як правильно: письмовий план на всі етапи.</span></div></article>
    <article class="mist rv"><b>03</b><div><h3>Коронка з найдешевшої кераміки</h3><p>Матеріал впливає не на вигляд, а на те, скільки вона витримає жування.</p><span class="fix">Як правильно: питати про виробника й термін служби.</span></div></article>
    <article class="mist rv" style="--d:80ms"><b>04</b><div><h3>Немає гарантії в договорі</h3><p>Слово лікаря — добре, але запис із термінами — надійніше.</p><span class="fix">Як правильно: гарантія в договорі, а не на словах.</span></div></article>
    <article class="mist rv"><b>05</b><div><h3>Ігнорування гігієни перед імплантацією</h3><p>Запалення ясен = ризик відторгнення.</p><span class="fix">Як правильно: гігієна за 1–2 тижні до операції.</span></div></article>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Подивіться, як працює клініка</h3>
      <p>На сайті — етапи лікування, гарантія і приклад плану для імплантації.</p>
    </div>
    <a class="btn" href="{SITE}#services">Дивитись етапи →</a>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Консультація<br>безкоштовна</h2>
      <p class="lead" style="font-size:17px">Покажемо знімок, пояснимо варіанти й ціни — без тиску.</p>
    </div>
    <div class="rv" style="--d:100ms">{FORM}</div>
  </div>
</div></section>
</article>
"""
extra2 = """
.mistakes{display:grid;gap:16px}
.mist{display:grid;grid-template-columns:90px 1fr;gap:20px;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px 28px;transition:transform .3s var(--ease),border-color .3s,box-shadow .3s}
.mist:hover{transform:translateY(-4px);border-color:var(--acc);box-shadow:0 18px 40px rgba(0,0,0,.06)}
.mist b{font-family:var(--serif);font-weight:600;font-size:64px;line-height:.9;color:var(--acc)}
.mist h3{font-size:26px;margin-bottom:6px}
.mist p{margin:0 0 10px;color:var(--muted);font-size:16px}
.mist .fix{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--acc)}
@media (max-width:620px){.mist{grid-template-columns:52px 1fr;gap:14px;padding:20px}.mist b{font-size:44px}.mist h3{font-size:21px}}
"""
page("2-pomylky-implantatsiya.html",
     "Імплантація зубів: 5 помилок, які коштують подвійно",
     "П'ять типових помилок під час імплантації зубів і як їх уникнути.",
     "#A2543A", "#BC6547", "#F8F4EF", "#FDFAF5", "#1F1A16", "#7A6A5D", body2, extra_css=extra2)

# ------------------------------------------------------------------ 3
body3 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>03 · Гайд · чек-лист</p>
  <h1 class="rv" style="--d:80ms">Як обрати стоматолога:<br><em class="s">10 питань</em>, які<br>варто поставити</h1>
  <p class="lead rv" style="--d:160ms">Спитайте це на першій консультації — і одразу буде видно, чи вам хочуть допомогти, чи просто продати.</p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv">
    <h2>Чек-лист</h2>
    <p>Позначайте те, що вам розповіли на прийомі.</p>
    <div id="chk">
      <label><input type="checkbox"><span>Чи є письмовий план із цінами по етапах?</span></label>
      <label><input type="checkbox"><span>Скільки візитів потрібно і чому?</span></label>
      <label><input type="checkbox"><span>Які матеріали використовують?</span></label>
      <label><input type="checkbox"><span>Чи є гарантія і чи прописана вона в договорі?</span></label>
      <label><input type="checkbox"><span>Хто лікуватиме — і скільки у нього досвіду?</span></label>
      <label><input type="checkbox"><span>Чи можна подивитись приклад роботи?</span></label>
    </div>
    <p class="note" id="chkOut">Позначено 0 з 6</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Дізнайтесь ціни до візиту</h3>
      <p>На сайті — прайс, лікарі й відповіді на часті питання.</p>
    </div>
    <a class="btn btn--ghost" href="{SITE}">Перейти на сайт →</a>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Запишіться<br>на консультацію</h2>
      <p class="lead" style="font-size:17px">Оглянемо, відповімо на питання зі списку й надішлемо план.</p>
    </div>
    <div class="rv" style="--d:100ms">{FORM}</div>
  </div>
</div></section>
</article>
"""
extra3 = """
#chk{display:grid;gap:10px;margin:20px 0}
#chk label{display:flex;gap:14px;align-items:flex-start;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:15px 18px;cursor:pointer;transition:border-color .2s,transform .2s}
#chk label:hover{border-color:var(--acc);transform:translateX(3px)}
#chk input{width:20px;height:20px;accent-color:var(--acc);margin:3px 0 0;flex:none}
#chk input:checked+span{color:var(--muted);text-decoration:line-through}
#chk label span{text-transform:none;letter-spacing:0;font-family:var(--sans);font-size:17px;color:var(--ink);margin:0}
#chk input:checked+span{color:var(--muted)}
"""
js3 = """
(function(){
  var box=document.getElementById('chk'), out=document.getElementById('chkOut');
  if(!box) return;
  box.addEventListener('change',function(){
    var n=box.querySelectorAll('input:checked').length;
    out.textContent='Позначено '+n+' з 6';
  });
})();
"""
page("3-yak-obraty-stomatoloha.html",
     "Як обрати стоматолога: 10 питань — гайд",
     "Чек-лист із 10 питань, які варто поставити стоматологу на першій консультації.",
     "#2A3F8F", "#3A52B0", "#F4F5F9", "#FBFBFE", "#141826", "#5F6579", body3,
     extra_css=extra3, extra_js=js3)

# ------------------------------------------------------------------ index
idx = """<!doctype html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ДЕМО — три статті</title><meta name="robots" content="noindex, nofollow">
<style>body{margin:0;background:#F7F4EE;color:#15211D;font-family:Manrope,sans-serif;padding:60px 20px}
.w{max-width:800px;margin:0 auto}h1{font-family:'Cormorant Garamond',serif;font-size:52px;line-height:1;margin:0 0 26px}
a{display:block;padding:22px 0;border-top:1px solid rgba(21,33,29,.15);text-decoration:none;color:inherit;font-size:20px;font-weight:600}
a span{display:block;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#6C7A74;margin-top:6px}
a:hover{color:#1E5A4A}</style></head><body><div class="w">
<h1>Три статті · різні структури</h1>
<a href="1-skilky-koshtuye-likuvannya.html">Скільки коштує лікування зубів<span>структура: цифри + таблиці + калькулятор-хук</span></a>
<a href="2-pomylky-implantatsiya.html">Імплантація: 5 помилок<span>структура: нумеровані помилки</span></a>
<a href="3-yak-obraty-stomatoloha.html">Як обрати стоматолога<span>структура: гайд + інтерактивний чек-лист</span></a>
</div></body></html>"""
(OUT / "index.html").write_text(idx, encoding="utf-8")
print("index.html")

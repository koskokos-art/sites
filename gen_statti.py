#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Три демо-статті з різною структурою, формою запису і хуком на сайт."""
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites/statti")
OUT.mkdir(parents=True, exist_ok=True)
SITE = "https://koskokos-art.github.io/sites/clean/"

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

figure{margin:26px 0}
figure img{width:100%;border-radius:18px;aspect-ratio:16/9;object-fit:cover;display:block}
figcaption{font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;color:var(--muted);margin-top:10px;text-transform:uppercase}
.faq{display:grid;gap:0;border-top:1px solid var(--line);margin-top:8px}
.faq details{border-bottom:1px solid var(--line);padding:16px 0}
.faq summary{cursor:pointer;list-style:none;font-weight:700;font-size:18px;display:flex;justify-content:space-between;gap:18px;align-items:center}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-family:var(--mono);color:var(--acc);font-size:20px;transition:transform .3s var(--ease)}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq p{margin:10px 0 0;color:var(--muted)}
.example{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px;margin:24px 0}
.example h3{margin-bottom:10px}
.example table{margin:8px 0 0}
.example tr:last-child td{border-bottom:0;font-weight:700}
.days{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:22px 0}
.day{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:20px 22px;transition:transform .3s var(--ease),border-color .3s}
.day:hover{transform:translateY(-4px);border-color:var(--acc)}
.day b{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--acc);display:block;margin-bottom:6px}
.day h3{font-size:22px;margin-bottom:6px}
.day p{margin:0;color:var(--muted);font-size:15.5px}
@media (max-width:620px){.days{grid-template-columns:1fr}}
ol.steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:18px;margin:20px 0}
ol.steps li{counter-increment:s;display:grid;grid-template-columns:46px 1fr;column-gap:18px;align-items:start;padding:0}
ol.steps li::before{content:counter(s,decimal-leading-zero);font-family:var(--serif);font-size:30px;color:var(--acc);line-height:1;grid-column:1;grid-row:1 / span 2}
ol.steps li strong{grid-column:2;grid-row:1;display:block;margin-bottom:2px;font-size:19px}
ol.steps li span{grid-column:2;grid-row:2;color:var(--muted);font-size:17px;line-height:1.6}
@media (max-width:600px){ol.steps li{grid-template-columns:34px 1fr;column-gap:12px}ol.steps li::before{font-size:24px}ol.steps li strong{font-size:18px}}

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
    <a href="{SITE}pro-nas.html">Про нас</a>
    <a href="{SITE}kvartyry.html">Послуги</a>
    <a href="{SITE}tsiny.html">Ціни</a>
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
        <select name="service"><option>Прибирання будинку</option><option>Генеральне прибирання</option><option>Підтримуюче прибирання</option><option>Після ремонту</option><option>Миття вікон</option><option>Хімчистка меблів</option></select>
      </label>
      <label><span>Зручний день</span><input name="date" type="date"></label>
    </div>
    <label><span>Коментар</span><textarea name="comment" rows="2" placeholder="Коротко, що турбує"></textarea></label>
    <p class="err" id="fErr"></p>
    <button class="btn btn--wide" type="submit">Записатися на прибирання</button>
    <p class="note" style="margin:0">Передзвонюємо протягом 15 хвилин у робочий час</p>
  </form>
  <div class="ok" id="fOk"><b>Дякуємо!</b>Заявку прийнято. Адміністратор зателефонує протягом 15 хвилин у робочий час.</div>
"""



# ------------------------------------------------------------------ 1
body1 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>01 · Ціни · 8 хв читання</p>
  <h1 class="rv" style="--d:80ms">Скільки коштує<br>прибирання будинку<br>у Вінниці: <em class="s">ціни 2026</em></h1>
  <p class="lead rv" style="--d:160ms">Розібрали, з чого складається сума в рахунку, чому «від 25 грн/м²» на сайті — це ще не ціна і як попросити фіксовану суму до виїзду.</p>
  <div class="meta rv" style="--d:240ms"><span><b></b>Оновлено у 2026</span><span><b></b>Вінниця та область</span><span><b></b>Перевірено на 100+ об'єктах</span></div>
</div></section>

<section class="sec sec--plain"><div class="wrap"><figure class="rv">
  <img src="../img/clean/hero.webp" alt="Клінер з пилососом прибирає будинок" loading="lazy">
  <figcaption>Підтримуюче прибирання: 3–4 години, двоє клінерів</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <div class="rv">
    <h2>Головне коротко</h2>
    <ul>
      <li><strong>Будинок 80–120 м²</strong> — підтримуюче прибирання близько <strong>2 500 ₴</strong>, генеральне <strong>3 900 ₴</strong>.</li>
      <li><strong>Ціна залежить від площі, типу прибирання й стану</strong> будинку — не лише від квадратних метрів.</li>
      <li><strong>Додаткові роботи</strong> (вікна, духовка, холодильник, хімчистка меблів) рахуються окремо й радяться до виїзду.</li>
      <li><strong>Просіть фіксовану суму</strong> в переписці до приїзду бригади — тоді вона не зміниться на місці.</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">З чого складається ціна</h2>
  <div class="rv">
    <p>Сума в рахунку — це не одна цифра, а чотири складові, які клінінгова компанія додає. Знаючи їх, легко порівняти пропозиції й не переплатити.</p>
    <p><strong>1. Площа будинку.</strong> Рахується по підлозі, яку прибираємо: житлові кімнати, кухня, санвузол, прихожа. Гараж, тераса й топкова — окремо.</p>
    <p><strong>2. Тип прибирання.</strong> Підтримуюче — те, що робиться щотижня або раз на два тижні. Генеральне — глибоке, раз на 3–6 місяців: зсередини техніки, шви, плінтуси, вікна.</p>
    <p><strong>3. Стан будинку.</strong> Якщо після ремонту — це інший тариф: пилу у 5 разів більше, він осідає на стелях і стінах. Якщо є тварини — потрібен час на шерсть і алергени.</p>
    <p><strong>4. Додаткові роботи.</strong> Вікна, хімчистка дивана чи матраца, холодильник усередині, духовка, мікрохвильовка. Їх варто погодити заздалегідь — на місці додавати дорожче.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Ціни за площею (Вінниця, 2026)</h2>
  <div class="rv">
    <table>
      <thead><tr><th>Будинок</th><th>Підтримуюче</th><th>Генеральне</th></tr></thead>
      <tbody>
        <tr><td>до 80 м²</td><td>1 900 ₴</td><td>3 100 ₴</td></tr>
        <tr><td>80–120 м²</td><td>2 500 ₴</td><td>3 900 ₴</td></tr>
        <tr><td>120–180 м²</td><td>3 200 ₴</td><td>5 400 ₴</td></tr>
        <tr><td>180–250 м²</td><td>від 4 200 ₴</td><td>від 6 900 ₴</td></tr>
      </tbody>
    </table>
    <p>Ці цифри — вилка для середнього будинку без запущених ділянок. Якщо давно не прибирали, до суми додається 15–30%.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Що входить у підтримуюче</h2>
  <div class="rv">
    <ul>
      <li>Пил з усіх відкритих поверхонь: полиці, підвіконня, техніка</li>
      <li>Пилосос: підлога, килими, дивани, щілини</li>
      <li>Миття підлоги у два проходи</li>
      <li>Санвузол: сантехніка, кахель, дзеркала</li>
      <li>Кухня: фасади, стільниця, мийка, плита зверху</li>
      <li>Плінтуси, ручки, вимикачі, скло біля дверей</li>
      <li>Винос сміття</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Що додається у генеральному</h2>
  <div class="rv">
    <ul>
      <li>Миємо фасади кухні, духовку та холодильник усередині</li>
      <li>Чистимо шви плитки й сантехніку від нальоту</li>
      <li>Миємо вікна, рами та підвіконня</li>
      <li>Плінтуси та радіатори повністю, а не лише зверху</li>
      <li>Вимиваємо люстри та світильники (за можливості)</li>
      <li>Хімчистка дивана або матраца — за окрему плату</li>
      <li>Прасування? Ні, це окрема послуга — її обговорюємо окремо</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap"><figure class="rv">
  <img src="../img/clean/spray.webp" alt="Засоби для прибирання" loading="lazy">
  <figcaption>Своя хімія: різні засоби для санвузла, кухні та дитячих</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Додаткові роботи: скільки коштують</h2>
  <div class="rv">
    <table>
      <thead><tr><th>Що додатково</th><th>Ціна</th></tr></thead>
      <tbody>
        <tr><td>Склопакет, 1 стулка</td><td>120 ₴</td></tr>
        <tr><td>Балконний блок</td><td>від 400 ₴</td></tr>
        <tr><td>Хімчистка дивана</td><td>900 ₴</td></tr>
        <tr><td>Хімчистка матраца</td><td>1 400 ₴</td></tr>
        <tr><td>Холодильник усередині</td><td>500 ₴</td></tr>
        <tr><td>Духовка</td><td>400 ₴</td></tr>
      </tbody>
    </table>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Приклад розрахунку</h2>
  <div class="rv example">
    <h3>Будинок 120 м², генеральне прибирання</h3>
    <table>
      <tbody>
        <tr><td>Генеральне прибирання</td><td>3 900 ₴</td></tr>
        <tr><td>Вікна, 6 стулок</td><td>720 ₴</td></tr>
        <tr><td>Духовка</td><td>400 ₴</td></tr>
        <tr><td>Разом</td><td>5 020 ₴</td></tr>
      </tbody>
    </table>
    <p style="margin-top:14px;color:var(--muted);font-size:15.5px">Двоє клінерів, близько 7 годин роботи. Цю суму й фіксуємо в переписці — далі вона не змінюється.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Як не переплатити: 5 правил</h2>
  <div class="rv">
    <ol class="steps">
      <li><strong>Питайте, що входить у ціну</strong><span>Просте «прибирання будинку» за 2 500 ₴ може не включати вікна, духовку й плінтуси.</span></li>
      <li><strong>Просіть назвати суму до виїзду</strong><span>Так чекаєте на конкретну цифру, а не на «доплатите за складність».</span></li>
      <li><strong>Не замовляйте генеральне «в останній момент»</strong><span>Перед генеральним зазвичай є запущений стан — краще підтримуюче раз на два тижні.</span></li>
      <li><strong>Погодьте додаткові роботи одразу</strong><span>Вікна й духовка, замовити за 5 хвилин до виїзду — чесно попередити.</span></li>
      <li><strong>Не беріть найдешевшу пропозицію</strong><span>1 200 ₴ за будинок — це одна людина без пилососа, дешева хімія й 2 години.</span></li>
    </ol>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Порахувати ваш будинок</h3>
      <p>На сайті — повний прайс і калькулятор: кілька питань, і видно суму. Без дзвінка.</p>
    </div>
    <a class="btn btn--ghost" href="{SITE}tsiny.html">Відкрити прайс →</a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Часті питання</h2>
  <div class="faq rv">
    <details><summary>Чи потрібно бути вдома під час прибирання?</summary><p>Ні. Уперше краще показати, де що лежить і які кімнати мити. Далі можна залишати ключ або погоджувати час — бригада працює сама.</p></details>
    <details><summary>Скільки триває прибирання будинку 100 м²?</summary><p>Підтримуюче — близько 3 годин, генеральне — близько 6 годин, двоє клінерів. Час залежить від ступеня забруднення.</p></details>
    <details><summary>Чи можна замовити лише кухню чи ванну?</summary><p>Так, рахуємо як частину прибирання: кухня — від 900 ₴, санвузол — від 700 ₴. Мінімальний виїзд 2 000 ₴.</p></details>
    <details><summary>Чи виїжджаєте за місто?</summary><p>Так, по Вінницькій області — за домовленістю. До 20 км від міста виїзд безкоштовний.</p></details>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Назвемо суму<br>до виїзду</h2>
      <p class="lead" style="font-size:17px">Залиште номер — уточнимо площу й побажання, підберемо зручний день.</p>
    </div>
    <div class="rv" style="--d:100ms">{FORM}</div>
  </div>
</div></section>
</article>
"""
page("1-skilky-koshtuye-prybyrannya-budynku.html",
     "Скільки коштує прибирання будинку у Вінниці — ціни 2026",
     "Ціни прибирання будинку у Вінниці 2026: таблиця за площею, додаткові роботи, приклад розрахунку і як попросити фіксовану суму.",
     "#1E5A4A", "#2E7A63", "#F7F4EE", "#FDFBF7", "#15211D", "#6C7A74", body1)

# ------------------------------------------------------------------ 2
body2 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>02 · Генеральне прибирання · 7 хв</p>
  <h1 class="rv" style="--d:80ms">Генеральне прибирання<br>будинку: що входить,<br><em class="s">скільки триває</em><br>і в якому порядку</h1>
  <p class="lead rv" style="--d:160ms">Це не «те саме, але довше». Ось детальний перелік робіт, реальні години для будинку 120 м² і порядок, у якому клінери рухаються по будинку, щоб не переробляти двічі.</p>
  <div class="meta rv" style="--d:240ms"><span><b></b>Оновлено у 2026</span><span><b></b>Вінниця</span></div>
</div></section>

<section class="sec sec--plain"><div class="wrap"><figure class="rv">
  <img src="../img/clean/team.webp" alt="Клінери прибирають вітальню будинку" loading="lazy">
  <figcaption>Генеральне: двоє клінерів, 5–8 годин для будинку</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <div class="rv">
    <h2>Коротко</h2>
    <ul>
      <li><strong>Генеральне</strong> — глибоке прибирання: всередині техніки, шви плитки, вікна, плінтуси.</li>
      <li><strong>Триває 5–8 годин</strong> для будинку 100–150 м², двоє клінерів.</li>
      <li><strong>Дешевше, ніж після ремонту</strong>, але дорожче за підтримуюче на 50–60%.</li>
      <li><strong>Кому підходить:</strong> раз на 3–6 місяців або після довгої перерви.</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Що це таке</h2>
  <div class="rv">
    <p>Генеральне прибирання — це повний прохід по будинку, де ми забираємо те, що накопичувалося тижнями. Якщо підтримуюче прибирання прибирає видиме, то генеральне дістає навіть те, що не видно з відстані пів метра: шви між плиткою, внутрішні поверхні шаф, наліт на сантехніці, пил під радіаторами.</p>
    <p>Тому це не «підтримуюче, але довше». Це інший набір інструментів і засобів: кислотний засіб для вапнякового нальоту, пароочисник для швів, жиророзчинник для фасадів кухні. Якщо замовити генеральне у компанії, де немає цих засобів, — ви просто платите за звичайне прибирання ще раз.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Чим відрізняється від підтримуючого</h2>
  <div class="rv">
    <table>
      <thead><tr><th>Зона</th><th>Підтримуюче</th><th>Генеральне</th></tr></thead>
      <tbody>
        <tr><td>Кухня</td><td>Стільниця, мийка, плита зверху</td><td>+ фасади, духовка, холодильник, фартух, витяжка</td></tr>
        <tr><td>Санвузол</td><td>Сантехніка, кахель, дзеркала</td><td>+ шви, наліт на кранах, пральна машина зовні</td></tr>
        <tr><td>Кімнати</td><td>Пил, пилосос, підлога</td><td>+ плінтуси, двері, ручки, вимикачі, під радіаторами</td></tr>
        <tr><td>Вікна</td><td>—</td><td>Рами, скло зсередини, підвіконня</td></tr>
        <tr><td>Меблі</td><td>Зовні</td><td>Зовні + хімчистка оббивки (за окрему плату)</td></tr>
        <tr><td>Час</td><td>2–4 години</td><td>5–8 годин</td></tr>
      </tbody>
    </table>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Що входить у генеральне</h2>
  <div class="rv">
    <p><strong>Кухня.</strong> Миємо фасади, стільницю, мийку, фартух, витяжку. Духовка й холодильник — усередині: жир і запахи, які не прибираються губкою. Плита — повністю, включаючи решітки.</p>
    <p><strong>Санвузол.</strong> Сантехніка, кахель, дзеркала, шви між плиткою. Вапняковий наліт на кранах і склі — засобом, який його розчиняє. Пральна машина — зовні й лоток для порошку.</p>
    <p><strong>Кімнати.</strong> Пил з усіх поверхонь, пилосос по підлозі й килимах, миття підлоги у два проходи. Плінтуси, двері, ручки, вимикачі, радіатори — повністю, а не лише видиму частину.</p>
    <p><strong>Вікна.</strong> Скло зсередини, рами, підвіконня. Зовнішнє миття — окрема послуга, якщо це приватний будинок (там безпека важливіша).</p>
    <p>Окремо оплачуються хімчистка дивана, матраца, килима. Їх можна додати в ту саму дату.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap"><figure class="rv">
  <img src="../img/clean/stove.webp" alt="Миття плити під час генерального прибирання" loading="lazy">
  <figcaption>Плита повністю: решітки, духовка, скло</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Порядок робіт</h2>
  <div class="rv">
    <ol class="steps">
      <li><strong>Готуємо інвентар і засоби</strong><span>Окремі засоби для кухні, санвузла й скла. Клінери працюють у рукавичках і з мітками на флаконах.</span></li>
      <li><strong>Сухе збирання зверху вниз</strong><span>Пил зі стелі, люстр, шаф, полиць, радіаторів. Пилосос — лише після того, як пил уже спустили вниз.</span></li>
      <li><strong>Кухня</strong><span>Фасади, стільниця, фартух, плита, духовка, холодильник, мийка. Жир не змивається водою з ганчіркою — потрібен засіб і час.</span></li>
      <li><strong>Санвузол</strong><span>Сантехніка, кахель, шви, дзеркала. Наносимо засіб на 5–10 хвилин, щоб він розчинив наліт, а не здирали його руками.</span></li>
      <li><strong>Підлога й плінтуси</strong><span>Миємо підлогу у два проходи: перший — від бруду, другий — начисто. Плінтуси протираємо після підлоги.</span></li>
      <li><strong>Фінал</strong><span>Вікна, дзеркала, вимикачі, ручки, двері. Виносимо сміття. Проходимо по будинку з власником або за списком — показуємо, що зроблено.</span></li>
    </ol>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Скільки триває</h2>
  <div class="rv">
    <table>
      <thead><tr><th>Будинок</th><th>Час</th><th>Клінерів</th></tr></thead>
      <tbody>
        <tr><td>до 80 м²</td><td>3–4 години</td><td>2</td></tr>
        <tr><td>80–120 м²</td><td>5–6 годин</td><td>2</td></tr>
        <tr><td>120–180 м²</td><td>6–8 годин</td><td>2–3</td></tr>
        <tr><td>180–250 м²</td><td>8–10 годин</td><td>3</td></tr>
      </tbody>
    </table>
    <p>Час може зрости, якщо будинок занедбано: наліт на сантехніці за 3 роки не змивається за 5 хвилин. Ми попереджаємо про це одразу після уточнення деталей.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Коли варто замовити генеральне</h2>
  <div class="rv">
    <ul>
      <li><strong>Раз на 3–6 місяців</strong> — це норма: воно підтримує будинок у стані, коли не треба «рятувати».</li>
      <li><strong>Перед святами або після тривалого простою</strong> — коли хочеться, щоб було видно все.</li>
      <li><strong>Після ремонту</strong> — але це вже окремий тариф: будівельного пилу набагато більше, і він у стелях.</li>
    </ul>
    <p>Якщо сумніваєтесь, що саме потрібно — напишіть у формі нижче площу й останнє прибирання. Ми підкажемо: іноді підтримуюче потрібніше за генеральне.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Подивіться, що входить у прибирання</h3>
      <p>На сайті — детальний перелік робіт і приклад прайсу для будинку.</p>
    </div>
    <a class="btn" href="{SITE}kvartyry.html">Що входить →</a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Часті питання</h2>
  <div class="faq rv">
    <details><summary>Скільки коштує генеральне прибирання будинку 120 м²?</summary><p>Близько 3 900 ₴ за будинок 80–120 м², або 5 400 ₴ за 120–180 м². Точна сума — після уточнення площі й додаткових робіт.</p></details>
    <details><summary>Чи можна зробити генеральне без вікон?</summary><p>Так. Вікна — необов'язкова частина. Ми рахуємо їх окремо: 120 ₴ за одну стулку.</p></details>
    <details><summary>Чи потрібно щось готувати?</summary><p>Лише звільнити поверхні від особистих речей і попередити про тварин. Засоби й обладнання — наші.</p></details>
    <details><summary>Що після генерального?</summary><p>Далі достатньо підтримуючого прибирання раз на два тижні — будинок стільки не накопичує.</p></details>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Генеральне<br>прибирання будинку</h2>
      <p class="lead" style="font-size:17px">Залиште номер — назвемо точну суму й оберемо день. Без огляду.</p>
    </div>
    <div class="rv" style="--d:100ms">{FORM}</div>
  </div>
</div></section>
</article>
"""
page("2-heneralne-prybyrannya-budynku.html",
     "Генеральне прибирання будинку: що входить, скільки триває",
     "Що входить у генеральне прибирання будинку, скільки триває, в якому порядку робимо і чим відрізняється від підтримуючого.",
     "#9C5A2E", "#B36A38", "#F8F4EF", "#FDFAF5", "#1F1A16", "#7A6A5D", body2)

# ------------------------------------------------------------------ 3
body3 = f"""
<article>
<section class="hero"><div class="wrap">
  <p class="eyebrow rv"><i></i>03 · План на тиждень · 6 хв</p>
  <h1 class="rv" style="--d:80ms">Як прибирати будинок<br>щотижня: <em class="s">план на 7 днів</em>,<br>який реально виконувати</h1>
  <p class="lead rv" style="--d:160ms">Без «суботнього подвигу» на 4 години. Прибираємо по 15–20 хвилин щодня — і будинок залишається чистим, а вихідний вільний.</p>
  <div class="meta rv" style="--d:240ms"><span><b></b>Перевірено на собі</span><span><b></b>Вінниця</span></div>
</div></section>

<section class="sec sec--plain"><div class="wrap"><figure class="rv">
  <img src="../img/clean/vacuum.webp" alt="Пилосос на підлозі" loading="lazy">
  <figcaption>15 хвилин щодня краще, ніж 4 години в суботу</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <div class="rv">
    <h2>Головний принцип</h2>
    <p>Коли прибираєш раз на тиждень, це завжди більше ніж планував: бруд накопичується, і замість 20 хвилин виходить 3 години. Коли прибираєш щодня по 15 хвилин — бруд просто не встигає накопичитися. Тому цей план побудований не на силах, а на регулярності.</p>
    <p>Правило: якщо не встигли зробити день — не переносите його на завтра. Пропускаєте — і йдете далі за планом. Інакше застрягнете на одній кімнаті й покинете ідею.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">План на 7 днів</h2>
  <div class="rv days">
    <div class="day"><b>Понеділок · 15 хв</b><h3>Кухня</h3><p>Стільниця, мийка, плита зверху. Викинути те, що зіпсувалось. Протерти крани.</p></div>
    <div class="day"><b>Вівторок · 15 хв</b><h3>Санвузол</h3><p>Дзеркало, раковина, унітаз, кахель. Засіб нанести й залишити на 5 хвилин, потім змити.</p></div>
    <div class="day"><b>Середа · 20 хв</b><h3>Спальні</h3><p>Пил з поверхонь, застелити ліжка, поправити речі. Пройти пилососом підлогу.</p></div>
    <div class="day"><b>Четвер · 15 хв</b><h3>Прихожа й взуття</h3><p>Помити підлогу, протерти дзеркало, розібрати взуття, яке лежить не парами.</p></div>
    <div class="day"><b>П'ятниця · 20 хв</b><h3>Вітальня</h3><p>Пилосос на диван і підлогу, прибрати речі зі столів, протерти екран техніки.</p></div>
    <div class="day"><b>Субота · 30 хв</b><h3>Пральня й дрібниці</h3><p>Запустити пральну машину, змінити рушники, протерти дверні ручки й вимикачі.</p></div>
    <div class="day"><b>Неділя</b><h3>Вихідний</h3><p>Нічого не робимо. Якщо хочеться — просто пройтися пилососом 10 хвилин, і досить.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Як не кинути через два тижні</h2>
  <div class="rv">
    <ol class="steps">
      <li><strong>Прибирати в один і той самий час</strong><span>Наприклад, одразу після вечері. Час, закріплений за дією, працює краще за нагадування.</span></li>
      <li><strong>Таймер на 15 хвилин</strong><span>Коли чуєте сигнал — зупиняєтесь, навіть якщо не все зробили. Краще завтра, ніж ніколи.</span></li>
      <li><strong>Не переставляти меблі й не розбирати шафи</strong><span>Це окремі задачі на генеральне прибирання, а не на щоденне.</span></li>
      <li><strong>Робити найгірше першим</strong><span>Якщо не любите санвузол — робіть його вівторком, доки є сили. Решта піде легше.</span></li>
    </ol>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Чек-лист тижня</h2>
  <div class="rv">
    <p>Позначайте те, що вже зробили.</p>
    <div id="chk">
      <label><input type="checkbox"><span>Кухня: стільниця, мийка, плита</span></label>
      <label><input type="checkbox"><span>Санвузол: дзеркало, раковина, унітаз, кахель</span></label>
      <label><input type="checkbox"><span>Спальні: пил і підлога</span></label>
      <label><input type="checkbox"><span>Прихожа: підлога й дзеркало</span></label>
      <label><input type="checkbox"><span>Вітальня: пилосос, речі зі столів</span></label>
      <label><input type="checkbox"><span>Рушки й вимикачі протерті</span></label>
    </div>
    <p class="note" id="chkOut">Позначено 0 з 6</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Що доручити клінерам</h2>
  <div class="rv">
    <p>План на тиждень не замінює генерального прибирання. Ось що ми робимо за вас — і чому на це варто виділяти окремий день раз на 3–6 місяців:</p>
    <ul>
      <li>Кухня: фасади, духовка, холодильник, витяжка</li>
      <li>Санвузол: шви плитки, наліт на кранах і склі</li>
      <li>Вікна: рами та скло зсередини</li>
      <li>Підлога: миття у два проходи</li>
      <li>Плінтуси, двері, радіатори</li>
    </ul>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="rv hook">
    <div>
      <h3>Хочете, щоб раз на два тижні приходили ми?</h3>
      <p>Порахуємо вартість підтримуючого прибирання для вашого будинку.</p>
    </div>
    <a class="btn btn--ghost" href="{SITE}index.html#order">Залишити заявку →</a>
  </div>
</div></section>

<section class="sec"><div class="wrap"><figure class="rv">
  <img src="../img/norda/kitchen.webp" alt="Чиста кухня після прибирання" loading="lazy">
  <figcaption>Чиста кухня — це не про багато часу, а про регулярність</figcaption>
</figure></div></section>

<section class="sec"><div class="wrap">
  <h2 class="rv">Часті питання</h2>
  <div class="faq rv">
    <details><summary>Чи достатньо 15 хвилин щодня для будинку 120 м²?</summary><p>Для підтримуючого — так, якщо робити за планом. Але раз на кілька тижнів потрібне прибирання складніше: вікна, кухня, санвузол.</p></details>
    <details><summary>Що робити, якщо пропустив день?</summary><p>Нічого. Пропускаєте й продовжуєте за планом. Переносити пропущене на завтра — головна причина, чому план помирає.</p></details>
    <details><summary>Чи можна поєднувати план з клінером?</summary><p>Так, найзручніше: клінери раз на два тижні роблять підтримуюче, а план — це те, що ви робите між їхніми візитами.</p></details>
  </div>
</div></section>

<section class="sec sec--plain" id="book"><div class="wide">
  <div class="book">
    <div class="rv">
      <p class="eyebrow"><i></i>Запис</p>
      <h2>Запишіться<br>на прибирання</h2>
      <p class="lead" style="font-size:17px">Уточнимо площу будинку, побажання й знайдемо зручний день.</p>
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
page("3-plan-prybyrannya-budynku-na-tyzhden.html",
     "Як прибирати будинок щотижня: план на 7 днів",
     "План прибирання будинку на тиждень: по 15 хвилин щодня, що робити в який день, чек-лист і що доручити клінерам.",
     "#2B5F7A", "#3A7694", "#F4F7FA", "#FBFDFE", "#101C26", "#5F6E7A", body3,
     extra_css=extra3, extra_js=js3)

# ------------------------------------------------------------------ index
idx = """<!doctype html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ДЕМО — три статті</title><meta name="robots" content="noindex, nofollow">
<style>body{margin:0;background:#F7F4EE;color:#15211D;font-family:Manrope,sans-serif;padding:60px 20px}
.w{max-width:800px;margin:0 auto}h1{font-family:'Cormorant Garamond',serif;font-size:52px;line-height:1;margin:0 0 26px}
a{display:block;padding:22px 0;border-top:1px solid rgba(21,33,29,.15);text-decoration:none;color:inherit;font-size:20px;font-weight:600}
a span{display:block;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#6C7A74;margin-top:6px}
a:hover{color:#1E5A4A}</style></head><body><div class="w">
<h1>Три статті · прибирання будинку</h1>
<a href="1-skilky-koshtuye-prybyrannya-budynku.html">Скільки коштує прибирання будинку<span>ціни + таблиці + приклад розрахунку</span></a>
<a href="2-heneralne-prybyrannya-budynku.html">Генеральне прибирання: що входить<span>перелік робіт + порядок + час</span></a>
<a href="3-plan-prybyrannya-budynku-na-tyzhden.html">План прибирання на 7 днів<span>розклад по днях + чек-лист</span></a>
</div></body></html>"""
(OUT / "index.html").write_text(idx, encoding="utf-8")
print("index.html")

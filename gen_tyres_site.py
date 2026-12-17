#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демо-сайт магазину шин «Шинний двір»: головна, каталог, 3 сезони, доставка, контакти."""
import json
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites/tyres")
BASE = "https://koskokos-art.github.io/sites/tyres/"
OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.html"):
    f.unlink()

# size, season, brand+model, price, note
ITEMS = [
    ("175/70 R13", "літні", "Rosava ITEGRO", 1650, "в наявності"),
    ("185/65 R15", "зимові", "Matador MP-44 Sibir", 2800, "в наявності"),
    ("195/65 R15", "літні", "Nexen N'Blue HD", 2350, "в наявності"),
    ("195/65 R15", "літні", "Rotalla Setula S-Race", 2050, "в наявності"),
    ("195/65 R15", "зимові", "Barum Polaris 5", 3150, "під замовлення, 1 день"),
    ("195/65 R15", "всесезонні", "Vredestein Quatrac", 3450, "в наявності"),
    ("195/60 R15", "літні", "Hankook Kinergy Eco2", 2950, "в наявності"),
    ("205/55 R16", "літні", "Torque TQ-01", 2150, "в наявності"),
    ("205/55 R16", "літні", "Nexen N'Fera SU1", 3100, "в наявності"),
    ("205/55 R16", "літні", "Michelin Primacy 5", 4250, "в наявності"),
    ("205/55 R16", "зимові", "Kumho WinterCraft WS71", 3500, "в наявності"),
    ("205/60 R16", "літні", "Giti GitiComfort 225", 2900, "в наявності"),
    ("205/65 R16", "зимові", "Barum Polaris 5", 3150, "під замовлення, 1 день"),
    ("215/55 R17", "літні", "Goodyear EfficientGrip Performance", 4600, "в наявності"),
    ("215/65 R16", "зимові", "Sava Eskimo HP2", 3200, "в наявності"),
    ("215/70 R16", "всесезонні", "General Grabber AT3", 4900, "в наявності"),
    ("225/45 R17", "літні", "Kumho Ecsta HS52", 3700, "в наявності"),
    ("225/50 R17", "зимові", "Continental WinterContact TS 870", 6200, "під замовлення, 2 дні"),
    ("225/60 R17", "зимові", "Bridgestone Blizzak LM005", 5400, "в наявності"),
    ("225/40 R18", "літні", "Nokian Wetproof", 5900, "в наявності"),
    ("235/45 R18", "літні", "Michelin Pilot Sport 5", 7400, "під замовлення, 2 дні"),
    ("235/55 R18", "зимові", "Pirelli Scorpion Winter", 6800, "в наявності"),
]

SEASONS = [("litni.html", "Літні", "літні", "від 2 050 ₴"), ("zimovi.html", "Зимові", "зимові", "від 2 800 ₴"),
           ("vsesezonni.html", "Всесезонні", "всесезонні", "від 3 450 ₴")]

CSS = """
:root{--bg:#f2efe9;--card:#fbfaf6;--ink:#14181a;--muted:#6b6f6d;--line:rgba(20,24,26,.14);--line2:rgba(20,24,26,.4);
--acc:#b8661d;--acc2:#d07a2c;--dsp:"Barlow Condensed",Impact,sans-serif;--sans:"Inter",-apple-system,sans-serif;
--mono:"JetBrains Mono",ui-monospace,monospace}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.6;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{width:min(1180px,100% - 40px);margin:0 auto}
section[id],div[id]{scroll-margin-top:84px}
header{position:sticky;top:0;z-index:30;background:rgba(242,239,233,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:13px 0}
.logo{display:flex;align-items:center;gap:10px;font-family:var(--dsp);font-weight:700;font-size:25px;letter-spacing:.01em;text-transform:uppercase;line-height:1}
.logo svg{width:26px;height:26px;flex:none}
nav{display:flex;gap:22px;align-items:center}
nav a{font-size:14px;color:var(--muted)}
nav a:hover,nav a.on{color:var(--ink)}
.cta-btn{background:var(--ink);color:#fff;padding:10px 18px;border-radius:3px;font-size:13px;font-weight:600;white-space:nowrap;letter-spacing:.02em}
.cta-btn:hover{background:var(--acc)}
@media (max-width:940px){nav a:not(.cta-btn){display:none}}
h1,h2,h3{font-family:var(--dsp);font-weight:700;text-transform:uppercase;letter-spacing:.005em}
h1{font-size:clamp(42px,5.8vw,74px);line-height:.95;margin:8px 0 0}
h2{font-size:clamp(30px,4vw,48px);line-height:1;margin:54px 0 14px}
h3{font-size:26px;line-height:1.05;margin:22px 0 6px}
p{margin:0 0 14px}
.mono{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.crumbs{padding-top:22px;font-size:13px;color:var(--muted)}
.lead{font-size:19px;color:var(--muted);margin-top:14px;max-width:52ch}
/* hero: тёмная полоса на всю ширину */
.hero{background:#14181a;color:#f1ede4;margin-top:0;padding:44px 0 54px}
.hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.hero h1{color:#fbf9f4;margin-top:16px}
.hero p{color:rgba(241,237,228,.72);font-size:18px;max-width:44ch;margin-top:18px}
.hero .mono{color:rgba(241,237,228,.55)}
.hero-img{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hero-img img{width:100%;height:250px;object-fit:cover;display:block;border-radius:4px}
.hero-img img:first-child{grid-column:1/3;height:300px}
@media (max-width:900px){.hero .wrap{grid-template-columns:1fr;gap:26px}}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:14px 24px;font-weight:600;font-size:14px;border-radius:3px;white-space:nowrap;border:0;cursor:pointer;font-family:var(--sans);letter-spacing:.02em}
.btn:hover{background:var(--acc2)}
.btn--light{background:#f5f1e7;color:#14181a}
.btn--light:hover{background:#fff}
.btn--ghost{background:transparent;border:1px solid var(--line2);color:var(--ink)}
.btn--ghost:hover{background:#fff}
/* підбір */
.pick{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:22px}
.pick h3{margin:0 0 14px;font-size:24px}
.pick .row{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.pick .row2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
@media (max-width:520px){.pick .row,.pick .row2{grid-template-columns:1fr 1fr}}
label{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:5px}
input,select,textarea{width:100%;min-width:0;padding:12px 12px;border:1px solid var(--line2);border-radius:3px;background:#fff;font-family:var(--sans);font-size:15.5px;color:var(--ink)}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--acc)}
.pick .btn{width:100%;margin-top:14px}
.pick-out{display:none;margin-top:14px;border-top:1px solid var(--line);padding-top:12px;font-size:15px}
.pick-out b{font-family:var(--mono);font-size:13px}
table{width:100%;border-collapse:collapse;margin:14px 0 20px;font-size:16px}
td,th{padding:12px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
th{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:400}
td.size{font-family:var(--mono);font-size:14px;white-space:nowrap}
td.price{text-align:right;font-family:var(--mono);font-size:14.5px;white-space:nowrap}
td.note{font-size:13.5px;color:var(--muted);text-align:right;white-space:nowrap}
@media (max-width:700px){td.note{display:none}th.note-h{display:none}}
ul{margin:0 0 16px;padding-left:20px}li{margin-bottom:7px}
.seasons{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:20px 0}
.season{position:relative;display:block;border-radius:6px;overflow:hidden;background:#14181a;color:#fff;min-height:260px}
.season img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55;transition:.3s}
.season:hover img{opacity:.7;transform:scale(1.03)}
.season .txt{position:relative;padding:22px;display:flex;flex-direction:column;height:100%;min-height:260px;justify-content:space-between}
.season h3{margin:0;color:#fff;font-size:34px}
.season span{font-family:var(--mono);font-size:12px}
.season .more{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#f0c58c}
@media (max-width:820px){.seasons{grid-template-columns:1fr}}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0}
.step{border-top:2px solid var(--ink);padding-top:14px}
.step b{font-family:var(--mono);font-size:12px;color:var(--acc);display:block;margin-bottom:8px}
.step h3{font-size:24px;margin:0 0 6px}
.step p{margin:0;color:var(--muted);font-size:15px}
@media (max-width:820px){.steps{grid-template-columns:1fr}}
.brands{display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center;border-top:1px solid var(--line2);border-bottom:1px solid var(--line2);padding:16px 0;margin:8px 0 0;font-family:var(--dsp);font-size:21px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.brands span b{color:var(--ink);font-weight:700}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.rev{border-left:1px solid var(--line2);padding:4px 0 4px 18px}
.rev p{margin:0 0 10px;font-size:16px}
.rev span{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
@media (max-width:860px){.revs{grid-template-columns:1fr}}
.faq{border-top:1px solid var(--line2);margin-top:10px}
.faq details{border-bottom:1px solid var(--line);padding:14px 0}
.faq summary{cursor:pointer;font-size:19px;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-family:var(--mono);color:var(--acc)}
.faq details[open] summary::after{content:"–"}
.faq p{margin:8px 0 0;color:var(--muted)}
.book{display:grid;grid-template-columns:.85fr 1.15fr;gap:44px;align-items:start;margin:18px 0 0}
@media (max-width:860px){.book{grid-template-columns:1fr;gap:24px}}
form{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:24px;display:grid;gap:14px}
.f2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media (max-width:520px){.f2{grid-template-columns:1fr}}
.err{color:#a8402a;font-size:14px;display:none;margin:0}
.ok{display:none;background:#e9efe3;border:1px solid #4f6b3a;border-radius:4px;padding:18px;font-size:16px}
.contacts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.cc{border-top:2px solid var(--ink);padding-top:14px}
.cc b{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:6px;font-weight:400}
.cc span{font-size:18px;font-weight:600}
@media (max-width:760px){.contacts{grid-template-columns:1fr}}
.cta{background:#14181a;color:#f1ede4;padding:34px 30px;margin:48px 0 0;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center;border-radius:6px}
.cta h3{margin:0;color:#fff;font-size:34px}
.cta p{margin:6px 0 0;color:rgba(241,237,228,.7);font-size:15px}
footer{border-top:1px solid var(--line2);margin-top:56px;padding:26px 0 44px;font-size:13.5px;color:var(--muted)}
.frow{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.note{margin-top:16px;font-family:var(--mono);font-size:10px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 4px}
.filters button{background:transparent;border:1px solid var(--line2);padding:9px 16px;border-radius:30px;font-family:var(--sans);font-size:13.5px;cursor:pointer;color:var(--ink)}
.filters button.on,.filters button:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.burger{display:none;width:46px;height:40px;border:1px solid var(--line2);border-radius:3px;background:transparent;cursor:pointer;padding:0;position:relative}
.burger span{position:absolute;left:13px;right:13px;height:2px;background:var(--ink);transition:.18s}
.burger span:nth-child(1){top:12px}.burger span:nth-child(2){top:19px}.burger span:nth-child(3){top:26px}
.burger.on span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.burger.on span:nth-child(2){opacity:0}
.burger.on span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.mback{position:fixed;inset:0;background:rgba(15,20,22,.45);z-index:39;opacity:0;visibility:hidden;transition:opacity .28s,visibility .28s}
.mback.on{opacity:1;visibility:visible}
.mnav{position:fixed;top:0;left:0;bottom:0;width:min(370px,88vw);background:var(--bg);z-index:40;transform:translateX(-104%);visibility:hidden;transition:transform .34s cubic-bezier(.2,.8,.25,1),visibility .34s;padding:18px 26px 26px;display:flex;flex-direction:column;overflow-y:auto;box-shadow:24px 0 70px rgba(15,20,22,.25)}
.mnav.on{transform:none;visibility:visible}
.mnav .logo{font-size:21px;gap:9px;padding-right:10px}
.mnav .logo svg{width:22px;height:22px}
.mhead{display:flex;align-items:center;justify-content:space-between;padding-bottom:18px;border-bottom:1px solid var(--line2);margin-bottom:8px}
.mclose{width:42px;height:42px;border:1px solid var(--line2);border-radius:3px;background:transparent;cursor:pointer;position:relative;flex:none}
.mclose span{position:absolute;left:11px;right:11px;top:50%;height:2px;background:var(--ink)}
.mclose span:first-child{transform:rotate(45deg)}
.mclose span:last-child{transform:rotate(-45deg)}
.mclose:hover{background:var(--ink)}
.mclose:hover span{background:#fff}
.mlinks{display:flex;flex-direction:column}
.mlinks a{display:flex;align-items:baseline;gap:12px;font-family:var(--dsp);font-size:24px;letter-spacing:.01em;text-transform:uppercase;line-height:1;padding:14px 0;border-bottom:1px solid var(--line);transition:color .15s, padding-left .18s}
.mlinks a b{font-family:var(--mono);font-size:10.5px;color:var(--muted);font-weight:400;letter-spacing:.08em;transition:color .15s}
.mlinks a:hover{color:var(--acc);padding-left:6px}
.mlinks a:hover b{color:var(--acc)}
.mfoot{margin-top:auto;padding-top:26px}
.mfoot .mono{display:block;margin-bottom:4px}
.mtel{font-family:var(--mono);font-size:19px;margin:0 0 14px}
.mfoot .btn{display:block;text-align:center}
@media (max-width:940px){body.navopen{overflow:hidden}nav{display:none}.burger{display:block}}
"""

LOGO = '<svg viewBox="0 0 26 26" fill="none"><circle cx="13" cy="13" r="11.5" stroke="currentColor" stroke-width="2.2"/><path d="M6.5 9.5h13M5.5 13h15M6.5 16.5h13" stroke="currentColor" stroke-width="2"/></svg>'

NAV = """<header>
  <div class="wrap bar">
    <a class="logo" href="index.html">"""+LOGO+"""Шинний двір</a>
    <nav>
      <a href="catalog.html" class="{catalog}">Каталог</a>
      <a href="dostavka.html" class="{dostavka}">Доставка</a>
      <a href="kontakty.html" class="{kontakty}">Контакти</a>
      <a class="cta-btn" href="index.html#order">Підібрати шини</a>
    </nav>
    <button class="burger" id="burger" aria-label="Меню" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="mback" id="mback"></div>
<aside class="mnav" id="mnav" aria-label="Меню">
  <div class="mhead">
    <a class="logo" href="index.html">""" + LOGO + """Шинний двір</a>
    <button class="mclose" id="mclose" aria-label="Закрити"><span></span><span></span></button>
  </div>
  <div class="mlinks">
    <a href="catalog.html"><b>01</b>Каталог</a>
    <a href="litni.html"><b>02</b>Літні</a>
    <a href="zimovi.html"><b>03</b>Зимові</a>
    <a href="vsesezonni.html"><b>04</b>Всесезонні</a>
    <a href="dostavka.html"><b>05</b>Доставка</a>
    <a href="kontakty.html"><b>06</b>Контакти</a>
  </div>
  <div class="mfoot">
    <span class="mono">Пн–Сб 9:00–19:00</span>
    <p class="mtel">+380 __ ___ __ __</p>
    <a class="btn" href="index.html#order">Підібрати шини</a>
  </div>
</aside>"""

FOOTER = """<footer>
  <div class="wrap">
    <div class="frow"><span>Шинний двір · шини та диски · Вінниця</span><span>Пн–Сб 9:00–19:00</span><span>+380 __ ___ __ __</span></div>
    <p class="note">Демонстраційний макет. Не є офіційним сайтом — назва, ціни й телефони підставляються під конкретну компанію.</p>
  </div>
</footer>"""

FORM_HTML = """
<form id="leadForm" novalidate>
  <div class="f2">
    <div><label for="f-name">Ім'я *</label><input id="f-name" name="name" placeholder="Як до вас звертатись" required maxlength="60"></div>
    <div><label for="f-phone">Телефон *</label><input id="f-phone" name="phone" class="tel" placeholder="+380 __ ___ __ __" inputmode="tel" required></div>
  </div>
  <div class="f2">
    <div><label for="f-size">Розмір</label><input id="f-size" name="size" placeholder="205/55 R16"></div>
    <div><label for="f-seas">Сезон</label>
      <select id="f-seas" name="season"><option>Літні</option><option>Зимові</option><option>Всесезонні</option><option>Ще не вибрав</option></select>
    </div>
  </div>
  <div><label for="f-com">Коментар</label><textarea id="f-com" name="comment" rows="2" placeholder="Авто, рік, побажання"></textarea></div>
  <p class="err" id="f-err"></p>
  <button class="btn" type="submit" id="f-btn">Замовити шини</button>
  <p class="mono" style="margin:0">Передзвонюємо протягом 15 хвилин і підтверджуємо наявність</p>
</form>
<div class="ok" id="f-ok"><b>Дякуємо, заявку прийнято!</b><br>Демо: у робочій версії заявка йде менеджеру в Telegram — він передзвонює протягом 15 хвилин.</div>
"""

JS_FORM = """
(function(){
  var f=document.getElementById('leadForm'); if(!f) return;
  var err=document.getElementById('f-err'), ok=document.getElementById('f-ok');
  var ph=document.getElementById('f-phone');
  ph.addEventListener('input', function(){
    var d=ph.value.replace(/\\D/g,'');
    if(d.indexOf('380')===0) d=d.slice(2);
    if(d[0]!=='0') d='0'+d;
    d=d.slice(0,10);
    var out='+380 ('+d.slice(1,3)+') '+d.slice(3,6)+'-'+d.slice(6,8)+'-'+d.slice(8,10);
    ph.value=d.length>1?out:'';
  });
  f.addEventListener('submit', function(e){
    e.preventDefault(); err.style.display='none';
    var name=f.name.value.trim(), digits=ph.value.replace(/\\D/g,'');
    if(name.length<2){ err.textContent='Вкажіть імʼя'; err.style.display='block'; return; }
    if(digits.length!==12){ err.textContent='Телефон у форматі +380 XX XXX XX XX'; err.style.display='block'; return; }
    f.style.display='none'; ok.style.display='block';
  });
})();
(function(){
  var b=document.getElementById('burger'), m=document.getElementById('mnav'), k=document.getElementById('mback'), x=document.getElementById('mclose');
  if(!b||!m) return;
  function set(on){ b.classList.toggle('on',on); m.classList.toggle('on',on); if(k) k.classList.toggle('on',on); document.body.classList.toggle('navopen',on); b.setAttribute('aria-expanded', on?'true':'false'); }
  b.addEventListener('click', function(){ set(!m.classList.contains('on')); });
  if(k) k.addEventListener('click', function(){ set(false); });
  if(x) x.addEventListener('click', function(){ set(false); });
  m.addEventListener('click', function(e){ if(e.target.tagName==='A') set(false); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape') set(false); });
})();
"""


def page(title, desc, h1, crumbs, body, canonical, form=False, faq=None, active="", show_h1=True):
    faq = faq or []
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AutoPartsStore", "name": "Шинний двір", "image": "https://koskokos-art.github.io/sites/img/tyres/hero.webp",
         "address": {"@type": "PostalAddress", "addressLocality": "Вінниця", "addressCountry": "UA"},
         "telephone": "+380000000000", "priceRange": "від 1 650 ₴", "openingHours": "Mo-Sa 09:00-19:00"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, **({"item": u} if u else {})}
            for i, (n, u) in enumerate(crumbs)]}]}
    if faq:
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    crumbs_html = " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    faq_html = ""
    if faq:
        faq_html = "<h2>Часті питання</h2><div class='faq'>" + "".join(
            f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</div>"
    if form:
        form_block = f'''<section id="order">
  <h2>Замовити або підібрати</h2>
  <div class="book">
    <div><p class="lead">Напишіть розмір і марку авто — підкажемо, що є в наявності й що краще під ваш пробіг. Дзвонимо протягом 15 хвилин.</p>
    <p class="mono" style="margin-top:16px">або телефоном: +380 __ ___ __ __</p></div>
    <div>{FORM_HTML}</div>
  </div>
</section>'''
        body = body.replace("@@FORM@@", form_block)
    html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
{NAV.format(catalog='on' if active=='catalog' else '', dostavka='on' if active=='dostavka' else '', kontakty='on' if active=='kontakty' else '')}
{'' if show_h1 else ''}
<main>
{f'<div class="wrap"><p class="crumbs">{crumbs_html}</p><h1>{h1}</h1></div>' if show_h1 else f'<div class="hero"><div class="wrap"><div><p class="crumbs" style="padding-top:0">{crumbs_html}</p><h1>{h1}</h1>__HERO__</div>__HEROIMG__</div></div>'}
<div class="wrap">
  {body}
  {faq_html}
  <div class="cta">
    <div><h3>Не впевнені в розмірі?</h3><p>Напишіть марку й рік авто — підберемо за каталогом виробника.</p></div>
    <a class="btn btn--light" href="{'#order' if form else 'index.html#order'}">Підібрати шини</a>
  </div>
</div>
</main>
{FOOTER}
<script>{JS_FORM}</script>
</body>
</html>"""
    (OUT / canonical).write_text(html, encoding="utf-8")


def hero_html():
    return ("<p>Літні, зимові та всесезонні шини з наявності. Називаємо ціну за комплект одразу, без «уточнимо пізніше».</p>"
            '<div class="hero-cta"><a class="btn" href="#order">Підібрати шини</a>'
            '<a class="btn btn--ghost" style="border-color:rgba(255,255,255,.35);color:#f1ede4" href="catalog.html">Каталог</a></div>',
            '<div class="hero-img"><img src="../img/tyres/hero.webp" alt="Нові шини"><img src="../img/tyres/rack.webp" alt=""><img src="../img/tyres/wheels.webp" alt=""></div>')


# ---------- главная ----------
sizes = sorted({(i[0].split()[0], i[0].split()[1]) for i in ITEMS}, key=lambda x: (x[1], x[0]))
widths = sorted({s[0].split("/")[0] for s in sizes})
profs = sorted({s[0].split("/")[1] for s in sizes})
diams = sorted({s[1] for s in sizes})

hero_text, hero_img = hero_html()
hero_text = hero_text.replace("@@FORM@@", "")
pick = f"""<div class="pick" id="pick">
  <h3>Підбір за розміром</h3>
  <div class="row">
    <div><label>Ширина</label><select id="p-w"><option value="">Будь-яка</option>{''.join(f'<option>{w}</option>' for w in widths)}</select></div>
    <div><label>Профіль</label><select id="p-p"><option value="">Будь-який</option>{''.join(f'<option>{p}</option>' for p in profs)}</select></div>
    <div><label>Діаметр</label><select id="p-d"><option value="">Будь-який</option>{''.join(f'<option>{d}</option>' for d in diams)}</select></div>
  </div>
  <div class="row2">
    <div><label>Сезон</label><select id="p-s"><option value="">Без різниці</option><option>літні</option><option>зимові</option><option>всесезонні</option></select></div>
    <div style="display:flex;align-items:flex-end"><button class="btn" id="p-go" type="button">Показати</button></div>
  </div>
  <div class="pick-out" id="p-out"></div>
</div>
<script>
var TYRES={json.dumps([list(i) for i in ITEMS], ensure_ascii=False)};
(function(){{
  var go=document.getElementById('p-go'), out=document.getElementById('p-out');
  if(!go) return;
  go.addEventListener('click', function(){{
    var w=document.getElementById('p-w').value, p=document.getElementById('p-p').value,
        d=document.getElementById('p-d').value, s=document.getElementById('p-s').value;
    var res=TYRES.filter(function(t){{
      var parts=t[0].split(' '), wh=parts[0].split('/');
      return (!w||wh[0]===w) && (!p||wh[1]===p) && (!d||parts[1]===d) && (!s||t[1]===s);
    }});
    out.style.display='block';
    if(!res.length){{ out.innerHTML='<b>Нічого не знайшли.</b> Під замовлення привеземо за 1–2 дні — залиште заявку.'; return; }}
    out.innerHTML='<b>Знайдено: '+res.length+'</b><table>'+res.map(function(t){{
      return '<tr><td class="size">'+t[0]+'</td><td>'+t[2]+'</td><td class="price">'+t[3].toLocaleString('uk-UA')+' ₴</td></tr>';
    }}).join('')+'</table><a class="mono" href="#order">Замовити →</a>';
  }});
}})();
</script>"""

home_body = f"""
{hero_text}
@@FORM@@
"""
home_html_body = f"""
<div class="wrap" style="padding-top:6px">{pick}</div>
<h2 id="seasons">Обери сезон</h2>
<div class="seasons">
  <a class="season" href="litni.html"><img src="../img/tyres/studio.webp" alt="Літні шини"><div class="txt"><h3>Літні</h3><span class="more">від 2 050 ₴ · дивитись →</span></div></a>
  <a class="season" href="zimovi.html"><img src="../img/tyres/pair.webp" alt="Зимові шини"><div class="txt"><h3>Зимові</h3><span class="more">від 2 800 ₴ · дивитись →</span></div></a>
  <a class="season" href="vsesezonni.html"><img src="../img/tyres/rack2.webp" alt="Всесезонні шини"><div class="txt"><h3>Всесезонні</h3><span class="more">від 3 450 ₴ · дивитись →</span></div></a>
</div>

<h2>Популярні розміри</h2>
<table><thead><tr><th>Розмір</th><th>Шина</th><th class="price">Ціна</th></tr></thead><tbody>
{''.join(f'<tr><td class="size">{i[0]}</td><td>{i[2]}</td><td class="price">{i[3]:,} ₴</td></tr>'.replace(",", " ") for i in [ITEMS[7], ITEMS[9], ITEMS[14], ITEMS[19], ITEMS[21]])}
</tbody></table>
<p><a class="mono" href="catalog.html">Увесь каталог — 22 позиції →</a></p>

<div class="brands"><span><b>Michelin</b></span><span>Nokian</span><span>Bridgestone</span><span>Continental</span><span>Goodyear</span><span>Kumho</span><span>Nexen</span><span>Barum</span></div>

<h2>Як замовити</h2>
<div class="steps">
  <div class="step"><b>01</b><h3>Розмір або авто</h3><p>Пишете розмір із боковини шини або марку й рік — підберемо за каталогом.</p></div>
  <div class="step"><b>02</b><h3>Ціна й наявність</h3><p>Кажемо, що є на складі, а що привезуть за 1–2 дні. Ціну фіксуємо в переписці.</p></div>
  <div class="step"><b>03</b><h3>Забираєте</h3><p>Самовивіз зі складу або доставка по Вінниці й області. Шини з етикетками виробника.</p></div>
</div>

<h2>Відгуки</h2>
<div class="revs">
  <article class="rev"><p>«Взяли 205/55 R16 Michelin, привезли наступного дня. Ціна як на сайті, без +200 за монтаж у сусідньому сервісі».</p><span>Дмитро · Passat B8</span></article>
  <article class="rev"><p>«Не знав розміру — скинув фото авто, підібрали за 2 хвилини. Зимові вже на дисках, забрав цього ж дня».</p><span>Олена · Golf 7</span></article>
  <article class="rev"><p>«Беру вже другий сезон. Ті самі люди, ті самі ціни. Ніякого «іншого менеджера»».</p><span>Сергій · Kodiaq</span></article>
</div>

@@FORM@@
"""
page("Шинний двір — шини в наявності у Вінниці: літні, зимові, всесезонні",
     "Магазин шин у Вінниці: літні від 2 050 ₴, зимові від 2 800 ₴, всесезонні від 3 450 ₴. Підбір за розміром, наявність на складі, доставка по Вінниці та області.",
     "Шини в наявності сьогодні", [("Головна", None)],
     home_html_body, "index.html", form=True,
     faq=[("Як дізнатись свій розмір?", "На боковині шини: 205/55 R16. Або напишіть марку й рік авто."),
          ("Чи можна замовити шини, яких немає?", "Так, під замовлення — 1–2 дні. Ми повідомимо, коли приїдуть."),
          ("Чи є доставка?", "По Вінниці — у день замовлення, по області — Нова пошта.")],
     active="home", show_h1=False)

# подставим hero в главную (page() при show_h1=False ждёт __HERO__/__HEROIMG__)
p = OUT / "index.html"
h = p.read_text()
h = h.replace("__HERO__", hero_text).replace("__HEROIMG__", hero_img)
p.write_text(h)
print("index.html")


# ---------- каталог ----------
def rows(items):
    return "".join(f'<tr><td class="size">{i[0]}</td><td>{i[1]}</td><td>{i[2]}</td><td class="note">{i[4]}</td><td class="price">{i[3]:,} ₴</td></tr>'.replace(",", " ") for i in items)

def table(items, with_season=True):
    hs = '<th class="note-h">Наявність</th>' if with_season else ''
    return f'<table><thead><tr><th>Розмір</th><th>Шина</th><th>Наявність</th><th>Ціна</th></tr></thead><tbody>{rows(items)}</tbody></table>'

# season pages
TIPS = {
 "літні": ["Літня гума: склад + стійкість на мокрому. Не варто їздити на ній нижче +7°C.",
           "Звертайте увагу на індекс навантаження й швидкості — він має бути не нижчим, ніж у штатних шин.",
           "Комплект ставимо однією моделлю на обидві осі."],
 "зимові": ["Зимова гума: м'якша суміш, краще тримає на снігу й каші.",
            "На льоду головне — глибина протектора: до 4 мм вже небезпечно.",
            "Не ставте зимові шини лише на передню вісь."],
 "всесезонні": ["Всесезонка — компроміс: підходить містам із м'якою зимою.",
                "На сильному морозі й на льоду поступається зимовій.",
                "Не варто ставити всесезонку, якщо взимку багато їздите за містом."],
}

for fn, name, key, pr in SEASONS:
    items = [i for i in ITEMS if i[1] == key]
    tips_html = "".join(f"<li>{x}</li>" for x in TIPS[key])
    body = f"""<p class="lead">{name} шини у Вінниці: {len(items)} позицій у наявності та під замовлення. Ціни за одну шину, комплект — ціна × 4.</p>
{table(items)}
<p class="mono">Під замовлення привозимо за 1–2 дні. Якщо потрібного розміру немає в списку — напишіть, знайдемо.</p>
<h2>Що врахувати</h2>
<ul>{tips_html}</ul>"""
    page(f"{name} шини у Вінниці — ціни й наявність | Шинний двір",
         f"{name} шини у Вінниці: ціни від {pr}, наявність на складі, під замовлення 1–2 дні. Підбір за розміром і маркою авто.",
         f"{name} шини", [("Головна", "index.html"), ("Каталог", "catalog.html"), (name, None)],
         body, fn, active="catalog", faq=[
             ("Ціна вказана за шину чи за комплект?", "За одну шину. Комплект — ціна × 4."),
             ("Чи можна забрати сьогодні?", "Так, те, що «в наявності» — самовивіз зі складу в день замовлення.")])
    print(fn)

# catalog
filters = '<div class="filters" id="flt">' + "".join(
    f'<button data-s="{s}" class="{"on" if s=="" else ""}">{n}</button>' for s, n in
    [("", "Усі"), ("літні", "Літні"), ("зимові", "Зимові"), ("всесезонні", "Всесезонні")]) + "</div>"
catalog_body = f"""<p class="lead">22 позиції в наявності й під замовлення. Ціна — за одну шину.</p>
{filters}
<div id="cat-table">{table(ITEMS)}</div>
<script>
(function(){{
  var TYRES={json.dumps([list(i) for i in ITEMS], ensure_ascii=False)};
  var btns=document.querySelectorAll('#flt button'), host=document.getElementById('cat-table');
  function money(n){{ return n.toLocaleString('uk-UA')+' ₴'; }}
  function draw(s){{
    var res=TYRES.filter(function(t){{ return !s || t[1]===s; }});
    host.innerHTML='<table><thead><tr><th>Розмір</th><th>Шина</th><th class="note-h">Наявність</th><th>Ціна</th></tr></thead><tbody>'+
      res.map(function(t){{
        return '<tr><td class="size">'+t[0]+'</td><td>'+t[2]+'</td><td class="note">'+t[4]+'</td><td class="price">'+money(t[3])+'</td></tr>';
      }}).join('')+'</tbody></table>';
  }}
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      btns.forEach(function(x){{ x.classList.remove('on'); }});
      b.classList.add('on'); draw(b.dataset.s);
    }});
  }});
}})();
</script>"""
page("Каталог шин у Вінниці — ціни, розміри, наявність | Шинний двір",
     "Каталог шин у Вінниці: 22 позиції літніх, зимових і всесезонних шин з цінами й наявністю на складі.",
     "Каталог шин", [("Головна", "index.html"), ("Каталог", None)], catalog_body, "catalog.html",
     active="catalog", faq=[("Як замовити?", "Залиште заявку або зателефонуйте — підтвердимо наявність і ціну.")])
print("catalog.html")

# доставка
dostavka_body = """<p class="lead">Самовивіз зі складу, доставка по Вінниці й відправка Новою поштою по Україні.</p>
<h2>Самовивіз</h2>
<ul><li>Склад: вул. ________, Вінниця</li><li>Пн–Сб 9:00–19:00, без перерви</li><li>Шини видаємо після підтвердження замовлення</li></ul>
<h2>Доставка по Вінниці</h2>
<ul><li>У день замовлення — 150 ₴</li><li>При замовленні від 8 000 ₴ — безкоштовно</li><li>Час узгоджуємо по телефону</li></ul>
<h2>Нова пошта</h2>
<ul><li>По Україні — 1–2 дні, оплата доставки за тарифами перевізника</li><li>Комплект 4 шини пакуємо в плівку, обов'язково з етикетками виробника</li><li>Номер накладної надсилаємо в Telegram або SMS</li></ul>
<p class="mono">Шини без етикеток виробника не продаємо — це правило.</p>"""
page("Доставка шин по Вінниці та Україні | Шинний двір",
     "Доставка шин: самовивіз у Вінниці, доставка по місту 150 ₴, Нова пошта по Україні. Комплект у плівці з етикетками виробника.",
     "Доставка і самовивіз", [("Головна", "index.html"), ("Доставка", None)], dostavka_body, "dostavka.html",
     active="dostavka", faq=[("Скільки чекати по Україні?", "1–2 дні Новою поштою."),
                             ("Чи можна примірку перед оплатою?", "На складі так, перед самовивозом.")])
print("dostavka.html")

# контакты
contacts_body = """<p class="lead">Передзвонюємо протягом 15 хвилин у робочий час. Можна написати в Telegram або зателефонувати.</p>
<div class="contacts" style="margin-top:24px">
  <div class="cc"><b>Телефон</b><span>+380 __ ___ __ __</span></div>
  <div class="cc"><b>Склад</b><span>вул. ________, Вінниця</span></div>
  <div class="cc"><b>Графік</b><span>Пн–Сб 9:00–19:00</span></div>
</div>
@@FORM@@"""
page("Контакти магазину шин у Вінниці | Шинний двір",
     "Контакти магазину шин у Вінниці: телефон, адреса складу, графік. Залишити заявку онлайн — передзвонюємо за 15 хвилин.",
     "Контакти", [("Головна", "index.html"), ("Контакти", None)], contacts_body, "kontakty.html", form=True, active="kontakty")
print("kontakty.html")

# sitemap
urls = ["index.html", "catalog.html", "dostavka.html", "kontakty.html"] + [s[0] for s in SEASONS]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{BASE}{u}</loc><changefreq>weekly</changefreq></url>")
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "sitemap.xml\n", encoding="utf-8")
print("всього сторінок:", len(urls))

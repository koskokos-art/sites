#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демо-сайт клінінгу «Чисто»: багатосторінковий сайт + 4 SEO-статті без посилань із меню."""
import json, shutil
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites/clean")
BASE = "https://koskokos-art.github.io/sites/clean/"
OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.html"):
    f.unlink()
for f in ("sitemap.xml", "robots.txt"):
    (OUT / f).unlink(missing_ok=True)

CSS = """
:root{--bg:#eef1ef;--card:#fbfdfc;--ink:#0f1f1c;--muted:#5f7169;--line:rgba(15,31,28,.13);
--line2:rgba(15,31,28,.42);--acc:#1f5c4a;--acc2:#2d7a63;--sans:"Manrope",-apple-system,sans-serif;
--mono:"IBM Plex Mono",ui-monospace,monospace}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.62;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{width:min(1140px,100% - 40px);margin:0 auto}
section[id],div[id]{scroll-margin-top:86px}
header{position:sticky;top:0;z-index:30;background:rgba(238,241,239,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:13px 0}
.logo{display:flex;align-items:center;gap:9px;font-weight:800;font-size:21px;letter-spacing:-.01em}
.logo i{width:22px;height:22px;border-radius:50%;background:var(--acc);position:relative}
.logo i::after{content:"";position:absolute;inset:5px;border-radius:50%;background:var(--bg)}
nav{display:flex;gap:22px;align-items:center}
nav a{font-size:14px;color:var(--muted)}
nav a:hover,nav a.on{color:var(--ink)}
.cta-btn{background:var(--ink);color:#fff;padding:10px 18px;border-radius:10px;font-size:13px;font-weight:700;white-space:nowrap}
.cta-btn:hover{background:var(--acc)}
@media (max-width:900px){nav a:not(.cta-btn){display:none}}
h1{font-size:clamp(36px,5.4vw,62px);font-weight:800;letter-spacing:-.025em;line-height:1.04;margin:14px 0 0}
h2{font-size:clamp(27px,3.4vw,40px);font-weight:800;letter-spacing:-.02em;line-height:1.1;margin:52px 0 14px}
h3{font-size:21px;margin:22px 0 6px}
p{margin:0 0 14px}
.mono{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.crumbs{padding-top:22px;font-size:13px;color:var(--muted)}
.crumbs a:hover{color:var(--ink)}
.lead{font-size:19px;color:var(--muted);margin-top:14px;max-width:50ch}
.hook{background:var(--card);border-left:2px solid var(--acc);padding:18px 22px;margin:26px 0;border-radius:0 12px 12px 0}
table{width:100%;border-collapse:collapse;margin:14px 0 20px;font-size:16px}
td,th{padding:11px 0;border-bottom:1px solid var(--line);text-align:left}
th{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400}
td:last-child,th:last-child{text-align:right;font-family:var(--mono);font-size:14px;white-space:nowrap}
ul{margin:0 0 16px;padding-left:22px}li{margin-bottom:7px}
.cta{background:var(--ink);color:#f3efe6;padding:32px 30px;margin:44px 0 0;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center;border-radius:18px}
.cta h3{margin:0;color:#f3efe6;font-size:26px;font-weight:800}
.cta p{margin:6px 0 0;color:rgba(243,239,230,.72);font-size:14.5px}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:14px 24px;font-weight:700;font-size:14px;border-radius:12px;white-space:nowrap;border:0;cursor:pointer;font-family:var(--sans)}
.btn:hover{background:var(--acc2)}
.btn--dark{background:var(--ink)}
.btn--ghost{background:transparent;border:1px solid var(--line2);color:var(--ink)}
.btn--ghost:hover{background:#fff}
.faq{border-top:1px solid var(--line2);margin-top:10px}
.faq details{border-bottom:1px solid var(--line);padding:14px 0}
.faq summary{cursor:pointer;font-size:19px;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-family:var(--mono);color:var(--acc)}
.faq details[open] summary::after{content:"–"}
.faq p{margin:8px 0 0;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:20px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 22px;display:flex;flex-direction:column;min-height:170px;transition:.15s}
.card:hover{border-color:var(--acc);transform:translateY(-2px)}
.card h3{margin:0 0 8px;font-size:21px;font-weight:800}
.card p{margin:0;color:var(--muted);font-size:15px;flex:1}
.card .p{font-family:var(--mono);font-size:13px;margin-top:12px}
.card .more{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-top:12px}
@media (max-width:820px){.cards{grid-template-columns:1fr 1fr}}
@media (max-width:540px){.cards{grid-template-columns:1fr}}
.hero{padding:46px 0 30px;display:grid;grid-template-columns:1.08fr .92fr;gap:44px;align-items:center}
.hero img{border-radius:20px;width:100%;height:440px;object-fit:cover;display:block}
@media (max-width:860px){.hero{grid-template-columns:1fr;padding-top:28px}.hero img{height:280px}}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.facts{display:flex;gap:30px;flex-wrap:wrap;margin-top:30px}
.facts b{display:block;font-family:var(--mono);font-size:20px}
.facts span{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:18px 0}
.step{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.step b{display:block;font-family:var(--mono);font-size:11px;color:var(--acc);margin-bottom:10px}
.step h3{font-size:18px;margin:0 0 6px;font-weight:800}
.step p{margin:0;color:var(--muted);font-size:14.5px}
@media (max-width:820px){.steps{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.steps{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.rev{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}
.rev p{margin:0 0 12px;font-size:16px}
.rev span{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
@media (max-width:860px){.revs{grid-template-columns:1fr}}
.book{display:grid;grid-template-columns:.85fr 1.15fr;gap:44px;align-items:start;margin:18px 0 0}
@media (max-width:860px){.book{grid-template-columns:1fr;gap:24px}}
form{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px;display:grid;gap:14px}
.f2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media (max-width:520px){.f2{grid-template-columns:1fr}}
label{display:block;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:5px}
input,select,textarea{width:100%;min-width:0;padding:13px 14px;border:1px solid var(--line2);border-radius:12px;background:#fff;font-family:var(--sans);font-size:16px;color:var(--ink)}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--acc)}
.err{color:#b4402c;font-size:14px;display:none;margin:0}
.ok{display:none;background:#e3f1ea;border:1px solid var(--acc);border-radius:12px;padding:18px;font-size:16px}
.contacts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.cc{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}
.cc b{display:block;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:8px;font-weight:400}
.cc span{font-size:18px;font-weight:700}
@media (max-width:760px){.contacts{grid-template-columns:1fr}}
footer{border-top:1px solid var(--line2);margin-top:56px;padding:26px 0 44px;font-size:13.5px;color:var(--muted)}
.frow{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.note{margin-top:16px;font-family:var(--mono);font-size:10px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.article p,.article li{font-size:17.5px}
.article h2{margin-top:40px}
.article table{margin:16px 0}

.lft{display:flex;align-items:center;gap:12px}
.logo{display:flex;align-items:center;gap:9px}
.logo i{display:none}
.burger{display:none;width:44px;height:40px;border:1px solid var(--line);background:var(--card);border-radius:12px;cursor:pointer;padding:0;position:relative}
.burger span{position:absolute;left:11px;right:11px;height:2px;background:var(--ink);border-radius:2px;transition:.18s}
.burger span:nth-child(1){top:12px}.burger span:nth-child(2){top:19px}.burger span:nth-child(3){top:26px}
.burger.on span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.burger.on span:nth-child(2){opacity:0}
.burger.on span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.mback{position:fixed;inset:0;background:rgba(15,31,28,.4);z-index:39;opacity:0;visibility:hidden;transition:opacity .28s,visibility .28s}
.mback.on{opacity:1;visibility:visible}
.mnav{position:fixed;top:0;left:0;bottom:0;width:min(350px,88vw);background:var(--bg);z-index:40;transform:translateX(-104%);visibility:hidden;transition:transform .34s cubic-bezier(.2,.8,.25,1),visibility .34s;border-radius:0 22px 22px 0;box-shadow:26px 0 70px rgba(15,31,28,.22);padding:18px 24px 24px;display:flex;flex-direction:column;overflow-y:auto}
.mnav.on{transform:none;visibility:visible}
.mhead{display:flex;align-items:center;justify-content:space-between;padding-bottom:16px;border-bottom:1px solid var(--line);margin-bottom:4px}
.mclose{width:40px;height:40px;border:1px solid var(--line);background:var(--card);border-radius:12px;cursor:pointer;position:relative;flex:none}
.mclose span{position:absolute;left:10px;right:10px;top:50%;height:2px;border-radius:2px;background:var(--ink)}
.mclose span:first-child{transform:rotate(45deg)}
.mclose span:last-child{transform:rotate(-45deg)}
.mgroup{display:flex;flex-direction:column;padding-top:6px}
.mgroup .lbl{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:14px 0 4px}
.mgroup a{font-size:17px;font-weight:600;padding:11px 0;border-bottom:1px solid var(--line);transition:color .15s,padding-left .18s}
.mgroup a:last-child{border-bottom:0}
.mgroup a:hover{color:var(--acc);padding-left:5px}
.mfoot{margin-top:auto;padding-top:22px}
.mfoot .mono{display:block;margin-bottom:4px}
.mtel{font-family:var(--mono);font-size:17px;margin:0 0 12px}
.mfoot .btn{display:block;text-align:center}
@media (max-width:900px){body.navopen{overflow:hidden}nav{display:none}.burger{display:block}}
"""

FORM_HTML = """
<form id="leadForm" novalidate>
  <div class="f2">
    <div><label for="f-name">Ім'я *</label><input id="f-name" name="name" placeholder="Як до вас звертатись" required maxlength="60"></div>
    <div><label for="f-phone">Телефон *</label><input id="f-phone" name="phone" class="tel" placeholder="+380 __ ___ __ __" inputmode="tel" required></div>
  </div>
  <div class="f2">
    <div><label for="f-svc">Послуга</label>
      <select id="f-svc" name="service">
        <option>Підтримуюче прибирання</option><option>Генеральне прибирання</option>
        <option>Після ремонту</option><option>Офіс</option><option>Миття вікон</option><option>Хімчистка меблів</option>
      </select>
    </div>
    <div><label for="f-date">Бажана дата</label><input id="f-date" name="date" type="date"></div>
  </div>
  <div><label for="f-com">Коментар</label><textarea id="f-com" name="comment" rows="2" placeholder="Площа, адреса, побажання"></textarea></div>
  <p class="err" id="f-err"></p>
  <button class="btn" type="submit" id="f-btn">Замовити прибирання</button>
  <p class="mono" style="margin:0">Передзвонюємо протягом 15 хвилин у робочий час</p>
</form>
<div class="ok" id="f-ok"><b>Дякуємо, заявку прийнято!</b><br>Демо: у робочій версії заявка йде адміністратору в Telegram — він передзвонює протягом 15 хвилин.</div>
"""

JS = """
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

def nav_html(active=""):
    return f'''<header>
  <div class="wrap bar">
    <div class="lft">
      <button class="burger" id="burger" aria-label="Меню" aria-expanded="false"><span></span><span></span><span></span></button>
      <a class="logo" href="index.html">Чисто</a>
    </div>
    <nav>
      <a href="pro-nas.html" class="{"on" if active=="pronas" else ""}">Хто ми</a>
      <a href="index.html#services" class="{"on" if active=="services" else ""}">Послуги</a>
      <a href="tsiny.html" class="{"on" if active=="tsiny" else ""}">Ціни</a>
      <a href="kontakty.html" class="{"on" if active=="kontakty" else ""}">Контакти</a>
      <a class="cta-btn" href="index.html#order">Замовити</a>
    </nav>
  </div>
</header>
<div class="mback" id="mback"></div>
<aside class="mnav" id="mnav" aria-label="Меню">
  <div class="mhead">
    <a class="logo" href="index.html">Чисто</a>
    <button class="mclose" id="mclose" aria-label="Закрити"><span></span><span></span></button>
  </div>
  <div class="mgroup">
    <span class="lbl">Меню</span>
    <a href="pro-nas.html">Хто ми</a>
    <a href="tsiny.html">Ціни</a>
    <a href="kontakty.html">Контакти</a>
  </div>
  <div class="mgroup">
    <span class="lbl">Послуги</span>
    <a href="kvartyry.html">Прибирання квартир</a>
    <a href="pislya-remontu.html">Після ремонту</a>
    <a href="ofisy.html">Офіси</a>
    <a href="vikna.html">Миття вікон</a>
    <a href="himchystka.html">Хімчистка меблів</a>
  </div>
  <div class="mfoot">
    <p class="mono">8:00–21:00 щодня · Вінниця</p>
    <p class="mtel">+380 __ ___ __ __</p>
    <a class="btn" href="index.html#order">Замовити прибирання</a>
  </div>
</aside>'''

FOOTER = """<footer>
  <div class="wrap">
    <div class="frow"><span>Чисто · клінінг · Вінниця</span><span>8:00–21:00 щодня</span><span>+380 __ ___ __ __</span></div>
    <p class="note">Демонстраційний макет. Не є офіційним сайтом — назва, ціни, телефони підставляються під конкретну компанію.</p>
  </div>
</footer>"""


def page(title, desc, h1, crumbs, body, canonical, form=False, faq=None, active="", article=False, noindex=False):
    faq = faq or []
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "LocalBusiness", "name": "Чисто", "image": "https://koskokos-art.github.io/sites/img/clean/hero.webp",
         "address": {"@type": "PostalAddress", "addressLocality": "Вінниця", "addressCountry": "UA"},
         "telephone": "+380000000000", "priceRange": "від 500 ₴"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, **({"item": u} if u else {})}
            for i, (n, u) in enumerate(crumbs)]}]}
    if article:
        ld["@graph"].append({"@type": "Article", "headline": h1, "description": desc, "inLanguage": "uk",
                             "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + canonical}})
    if faq:
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    crumbs_html = " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    faq_html = ""
    if faq:
        faq_html = "<h2>Часті питання</h2><div class='faq'>" + "".join(
            f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</div>"
    body_with_form = body
    if form:
        form_block = f'''<section id="order">
  <h2>Залишити заявку</h2>
  <div class="book">
    <div><p class="lead">Уточнимо площу та побажання, назвемо точну суму. Дзвонимо протягом 15 хвилин у робочий час.</p>
    <p class="mono" style="margin-top:16px">або телефоном: +380 __ ___ __ __</p></div>
    <div>{FORM_HTML}</div>
  </div>
</section>'''
        body_with_form = body.replace("{{FORM}}", form_block).replace("{FORM}", form_block)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{BASE}{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
{nav_html(active)}
<main class="wrap{' article' if article else ''}">
  <p class="crumbs">{crumbs_html}</p>
  <h1>{h1}</h1>
  {body_with_form}
  {faq_html}
  <div class="cta">
    <div><h3>Порахуємо вашу квартиру за 2 хвилини</h3><p>Питаємо площу й день — називаємо суму. Без виїзду й передоплати.</p></div>
    <a class="btn" href="{'index.html#order' if not form else '#order'}">Замовити прибирання</a>
  </div>
</main>
{FOOTER}
<script>{JS}</script>
</body>
</html>"""
    (OUT / canonical).write_text(html, encoding="utf-8")


SERVICES = [
 ("kvartyry.html", "Прибирання квартир у Вінниці — від 1 900 ₴", "Прибирання квартир у Вінниці",
  "Прибирання квартир у Вінниці: підтримуюче від 1 900 ₴, генеральне від 3 100 ₴. Фіксована ціна до виїзду, бригада з двох.",
  [("1-кімнатна, до 45 м²", "1 900 ₴", "3 100 ₴"), ("2-кімнатна, до 65 м²", "2 500 ₴", "3 900 ₴"),
   ("3-кімнатна, до 90 м²", "3 400 ₴", "4 900 ₴"), ("Будинок, до 150 м²", "від 4 200 ₴", "від 6 500 ₴")],
  ["Пил з усіх відкритих поверхонь", "Пилосос: килими, дивани, щілини", "Миття підлоги у два проходи",
   "Санвузол: сантехніка, кахель, дзеркала", "Кухня: фасади, стільниця, мийка", "Плінтуси, ручки, вимикачі", "Винос сміття"],
  [("Чи потрібно бути вдома?", "Ні. Перший раз краще показати, де що лежить; далі залишаєте ключ або погоджуємо час."),
   ("Що робите, якщо щось зіпсували?", "Компенсуємо вартість речі. Таких випадків було два за весь час."),
   ("Можна замовити лише санвузол?", "Так: санвузол від 700 ₴, вікна 120 ₴/стулка.")]),

 ("pislya-remontu.html", "Прибирання після ремонту у Вінниці — від 4 500 ₴", "Прибирання після ремонту",
  "Прибирання після ремонту у Вінниці: будівельний пил, сліди фарби, шпаклівки, клею. Ціни від 4 500 ₴.",
  [("1-кімнатна, до 45 м²", "від 4 500 ₴"), ("2-кімнатна, до 65 м²", "від 5 800 ₴"),
   ("3-кімнатна, до 90 м²", "від 7 200 ₴"), ("Будинок, до 150 м²", "від 9 500 ₴")],
  ["Сухе збирання пилу зі стель і стін", "Миття плитки та швів від цементу", "Видалення слідів фарби, клею, шпаклівки зі скла",
   "Миття підвіконь і рам", "Два-три проходи підлоги", "Чистка техніки й фільтрів", "Винос будівельного сміття"],
  [("Коли замовляти прибирання після ремонту?", "Через 1–2 дні після останнього «пильного» етапу."),
   ("Чи ви прибираєте будівельне сміття?", "Виносимо, якщо воно спаковане; демонтаж і вивіз великого обсягу — окремо."),
   ("Чи можна прибрати частину квартири?", "Так, рахуємо за площами. Мінімальний виїзд — 2 000 ₴.")]),

 ("ofisy.html", "Прибирання офісів у Вінниці — 70 ₴/м²", "Прибирання офісів",
  "Прибирання офісів у Вінниці: разове 70 ₴/м², щоденне 50 ₴/м², тричі на тиждень 58 ₴/м². Приходимо до або після робочого дня.",
  [("Разове прибирання", "70 ₴/м²"), ("Щодня (абонемент)", "50 ₴/м²"),
   ("Тричі на тиждень", "58 ₴/м²"), ("Після ремонту офісу", "від 6 000 ₴")],
  ["Пил на столах, підвіконнях, техніці", "Миття підлоги, плінтусів", "Санвузли, кухня або зона кави",
   "Миття скла перегородок", "Винос сміття"],
  [("Чи можна прибирати після 18:00?", "Так, більшість офісів ми обслуговуємо ввечері або вранці до 9:00."),
   ("Чи потрібно підписувати договір?", "Для абонемента — так, простий договір на 1 сторінку.")]),

 ("vikna.html", "Миття вікон у Вінниці — 120 ₴/стулка", "Миття вікон",
  "Миття вікон у Вінниці: склопакети, рами, підвіконня — 120 ₴ за стулку. Висотні роботи за домовленістю.",
  [("Склопакет, 1 стулка", "120 ₴"), ("Балконний блок", "від 400 ₴"),
   ("Рами й підвіконня", "+50 ₴"), ("Вітрина / комерційне скло", "від 80 ₴/м²")],
  ["Знімаємо бруд з рам і підвіконь", "Миємо скло у два проходи, гумовим скребком", "Протираємо насухо, щоб не було розводів"],
  [("Чи можна мити вікна взимку?", "Так, поки температура вище −5°C і без вітру."),
   ("Ви миєте висотні вікна?", "Так, за домовленістю — обговорюємо безпеку й час.")]),

 ("himchystka.html", "Хімчистка дивана у Вінниці — 900 ₴", "Хімчистка меблів",
  "Хімчистка дивана, матраца, килима у Вінниці: екстрактор, висихає за 4 години. Ціни та що робити перед приїздом.",
  [("Диван двомісний", "900 ₴"), ("Диван кутовий", "від 1 400 ₴"), ("Крісло", "400 ₴"),
   ("Матрац 160×200", "1 400 ₴"), ("Килим, до 3 м²", "800 ₴")],
  ["Тканина: велюр, рогожка, шкіра — для кожної свій засіб", "Плями від кави, вина, крові, сечі — кажіть одразу",
   "Шкіру не миємо водою — чистимо спеціальним молочком", "Сохне 3–4 години"],
  [("Чи можна хімчистити диван з дітьми вдома?", "Так, засоби сертифіковані, після роботи провітрюємо 20–30 хвилин."),
   ("Чи виводить хімчистка запах сечі?", "У 9 випадках з 10 — так. Якщо ні, скажемо до початку роботи.")]),
]

for fn, title, h1, desc, prices, includes, faq in SERVICES:
    if len(prices[0]) == 3:
        table = "<table><thead><tr><th>Квартира</th><th>Підтримуюче</th><th>Генеральне</th></tr></thead><tbody>" + \
                "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in prices) + "</tbody></table>"
    else:
        table = "<table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>" + \
                "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in prices) + "</tbody></table>"
    body = f"""<p class="lead">{desc}</p>
<h2>Ціни</h2>{table}
<h2>Що входить</h2><ul>{''.join(f'<li>{x}</li>' for x in includes)}</ul>
<p class="mono">Точна сума — після короткого уточнення по телефону. Виїзд по Вінниці безкоштовний.</p>"""
    page(title + " | Чисто", desc, h1, [("Головна", "index.html"), ("Послуги", "index.html#services"), (h1, None)],
         body, fn, faq=faq, active="services")
    print("услуга:", fn)

PRICES_BY_FN = {"kvartyry.html": "від 1 900 ₴", "pislya-remontu.html": "від 4 500 ₴", "ofisy.html": "70 ₴/м²",
                "vikna.html": "120 ₴/стулка", "himchystka.html": "від 400 ₴"}
svc_cards = "".join(
    f'<a class="card" href="{s[0]}"><h3>{s[2]}</h3><p>{s[3].split(".")[0]}.</p><span class="p">{PRICES_BY_FN[s[0]]}</span><span class="more">Детальніше →</span></a>'
    for s in SERVICES)

home_body = f"""
<div class="hero">
  <div>
    <p class="lead" style="font-size:20px">Прибираємо квартири, будинки й офіси. Своя хімія, своє обладнання, фіксована ціна до виходу.</p>
    <div class="hero-cta">
      <a class="btn" href="#order">Замовити прибирання</a>
      <a class="btn btn--ghost" href="#services">Послуги</a>
    </div>
    <div class="facts">
      <div><b>від 1 900 ₴</b><span>квартира під ключ</span></div>
      <div><b>2–4 год</b><span>звичайне прибирання</span></div>
      <div><b>2 клінери</b><span>виїжджають разом</span></div>
    </div>
  </div>
  <img src="../img/clean/hero.webp" alt="Клінер з пилососом">
</div>

<h2 id="services">Послуги</h2>
<div class="cards">{svc_cards}</div>
<p><a class="mono" href="tsiny.html">Повний прайс на всі послуги →</a></p>

<h2>Як працюємо</h2>
<div class="steps">
  <div class="step"><b>01</b><h3>Заявка</h3><p>Пишете в Telegram або дзвоните — площа й що важливо прибрати.</p></div>
  <div class="step"><b>02</b><h3>Ціна й час</h3><p>Називаємо суму, обираємо день, фіксуємо в переписці.</p></div>
  <div class="step"><b>03</b><h3>Приїзд</h3><p>Клінери приходять зі своєю хімією та обладнанням.</p></div>
  <div class="step"><b>04</b><h3>Приймання</h3><p>Проходите по квартирі; якщо щось не так — повертаємося.</p></div>
</div>

<h2>Ціни коротко</h2>
<table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>
<tr><td>Прибирання 1-кімнатної</td><td>1 900 ₴</td></tr>
<tr><td>Прибирання 2-кімнатної</td><td>2 500 ₴</td></tr>
<tr><td>Генеральне прибирання (1-кімнатна)</td><td>3 100 ₴</td></tr>
<tr><td>Після ремонту</td><td>від 4 500 ₴</td></tr>
<tr><td>Хімчистка дивана</td><td>900 ₴</td></tr>
</tbody></table>
<p><a class="mono" href="tsiny.html">Усі 14 позицій прайсу →</a></p>

<h2>Відгуки</h2>
<div class="revs">
  <article class="rev"><p>«Замовила генеральне перед святами. Прийшли двоє, о 9:00, о 14:00 вже все готово. Вікна вимили так, що видно небо, а не смуги».</p><span>Оксана · Вінниця</span></article>
  <article class="rev"><p>«Мили офіс 60 м² після ремонту. Самі винесли пакети, не довелося нагадувати про дрібниці».</p><span>Андрій · IT-студія</span></article>
  <article class="rev"><p>«Робимо прибирання раз на два тижні. Ціна не змінюється, часи ті самі, ми вже й не домовляємось щоразу».</p><span>Марічка · 2-кімнатна</span></article>
</div>

{{FORM}}
"""
page("Чисто — клінінг у Вінниці: прибирання квартир від 1 900 ₴",
     "Клінінг у Вінниці: прибирання квартир від 1 900 ₴, будинків, офісів. Хімчистка меблів, миття вікон. Фіксована ціна до виїзду.",
     "Порядок, який видно з порога", [("Головна", None)], home_body, "index.html", form=True, active="home",
     faq=[("Чи потрібно бути вдома?", "Ні, перший раз краще показати, де що лежить."),
          ("Скільки коштує прибирання?", "1-кімнатна — 1 900 ₴, 2-кімнатна — 2 500 ₴."),
          ("Чи є виїзд за місто?", "Так, по Вінницькій області — за домовленістю.")])
print("index.html")

price_rows = [
 ("Прибирання 1-кімнатної, підтримуюче", "1 900 ₴"), ("Прибирання 2-кімнатної, підтримуюче", "2 500 ₴"),
 ("Прибирання 3-кімнатної, підтримуюче", "3 400 ₴"), ("Будинок, підтримуюче", "від 4 200 ₴"),
 ("Генеральне: 1-кімнатна", "3 100 ₴"), ("Генеральне: 2-кімнатна", "3 900 ₴"), ("Генеральне: 3-кімнатна", "4 900 ₴"),
 ("Після ремонту", "від 4 500 ₴"), ("Офіс, разове", "70 ₴/м²"), ("Офіс, щодня за абонементом", "50 ₴/м²"),
 ("Склопакет, 1 стулка", "120 ₴"), ("Хімчистка дивана", "900 ₴"), ("Хімчистка матраца", "1 400 ₴"),
 ("Холодильник зсередини", "500 ₴")]
price_body = "<p class='lead'>Усі ціни фіксуються до виїзду. Додаткові роботи — тільки після вашого «так».</p><table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>" + \
    "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in price_rows) + "</tbody></table>{{FORM}}"
page("Ціни на клінінг у Вінниці — повний прайс | Чисто",
     "Повний прайс на прибирання у Вінниці: квартири, генеральне, після ремонту, офіси, вікна, хімчистка меблів.",
     "Ціни на всі послуги", [("Головна", "index.html"), ("Ціни", None)], price_body, "tsiny.html", form=True, active="tsiny")
print("tsiny.html")

contacts_body = """
<p class="lead">Передзвонюємо протягом 15 хвилин у робочий час. Можна написати в Telegram або зателефонувати.</p>
<div class="contacts" style="margin-top:24px">
  <div class="cc"><b>Телефон</b><span>+380 __ ___ __ __</span></div>
  <div class="cc"><b>Адреса</b><span>вул. ________, Вінниця</span></div>
  <div class="cc"><b>Графік</b><span>8:00–21:00 щодня</span></div>
</div>
{{FORM}}
"""
page("Контакти клінінгової компанії у Вінниці | Чисто",
     "Контакти клінінгу у Вінниці: телефон, адреса, графік роботи. Залишити заявку онлайн — передзвонюємо за 15 хвилин.",
     "Контакти", [("Головна", "index.html"), ("Контакти", None)], contacts_body, "kontakty.html", form=True, active="kontakty")
print("kontakty.html")

# ---------- 4 SEO-статті (без посилань із сайту) ----------
ARTICLES = [
 ("stattya-skilky-koshtuye-prybyrannya.html",
  "Скільки коштує прибирання квартири у Вінниці: ціни 2026",
  "Скільки коштує прибирання квартири у Вінниці — і від чого залежить ціна",
  "Ціни на прибирання квартир у Вінниці: підтримуюче від 1 900 ₴, генеральне від 3 100 ₴. Що входить у суму і чому «дешевше» виходить дорожче.",
  """<p class="lead">Ціна залежить від двох речей: площа і тип прибирання. Все інше — маркетинг.</p>
<div class="hook"><p>Компанія, яка бере 1 200 ₴ за квартиру, зазвичай приїжджає однією людиною без пилососа і засобів для санвузла. Ви доплачуєте за все окремо — або переробляєте самі.</p></div>
<h2>Ціни 2026</h2>
<table><thead><tr><th>Квартира</th><th>Підтримуюче</th><th>Генеральне</th></tr></thead><tbody>
<tr><td>1-кімнатна</td><td>1 900 ₴</td><td>3 100 ₴</td></tr>
<tr><td>2-кімнатна</td><td>2 500 ₴</td><td>3 900 ₴</td></tr>
<tr><td>3-кімнатна</td><td>3 400 ₴</td><td>4 900 ₴</td></tr></tbody></table>
<h2>Що впливає на ціну</h2>
<ul><li>Площа: кожні 10 м² — приблизно +200 ₴</li><li>Тип: генеральне дорожче на 60% за підтримуюче</li><li>Додаткові роботи: вікна, хімчистка, холодильник</li></ul>
<h2>Як не переплатити</h2>
<p>Беріть підтримуюче раз на тиждень і генеральне раз на три місяці. Це дешевше, ніж одне «велике» прибирання раз на рік, коли все вже запущено.</p>""",
  [("Чи є приховані доплати?", "Ні. Ціна фіксується до виїзду; додаткові роботи — лише після вашого «так»."),
   ("Чи входить винос сміття?", "Так, у всі формати.")]),

 ("stattya-yak-vybraty-klininhovu-kompaniyu.html",
  "Як вибрати клінінгову компанію: 10 питань",
  "Як вибрати клінінгову компанію: 10 питань, які варто поставити",
  "10 питань, які варто поставити клінінговій компанії перед замовленням: ціна, інвентар, хімія, відповідальність.",
  """<p class="lead">Десять питань — і ви зрозумієте, чи варто мати справу з компанією.</p>
<h2>Питання</h2>
<ul><li>Чи фіксується ціна до виїзду? Якщо «подивимося на місці» — це ризик.</li><li>Скільки людей приїде? Один клінер на 3-кімнатну — це 6 годин.</li><li>Свій пилосос і хімія чи розраховують на ваші?</li><li>Що входить у ціну: вікна, техніка, санвузол?</li><li>Що роблять, якщо щось зіпсують?</li><li>Чи є відгуки не тільки в Instagram?</li><li>Чи можна подивитися приклад саме вашої ніші?</li><li>Хто приїде — співробітник чи підрядник?</li><li>Чи можна записатись на конкретний час?</li><li>Чи повертаються, якщо щось пропустили?</li></ul>
<h2>Висновок</h2><p>Хороша компанія відповідає коротко й конкретно, без «залежить».</p>""",
  [("Чи потрібно укладати договір?", "Для разового прибирання — ні, для абонемента — так."),
   ("Яка ціна — нормальна?", "У Вінниці 2026: 1 900–2 500 ₴ за 1-кімнатну.")]),

 ("stattya-prybyrannya-pislya-remontu.html",
  "Прибирання після ремонту: з чого починати",
  "Прибирання після ремонту: з чого починати і як не переробити",
  "Порядок прибирання після ремонту: сухе збирання пилу, потім миття. Скільки коштує та які помилки коштують повторної роботи.",
  """<p class="lead">Головне правило: спочатку сухо, потім мокро. І ніколи не змішувати.</p>
<div class="hook"><p>Будівельний пил — це дрібна цементна фракція. Якщо змочити її відразу, вона перетворюється на плівку, яку потім знімають скребком.</p></div>
<h2>Порядок дій</h2>
<ul><li>Пилосос з фільтром: стелі, стіни, підвіконня, підлога</li><li>Сухе зняття залишків фарби та шпаклівки зі скла</li><li>Миття плитки й швів від цементу</li><li>Два-три проходи підлоги</li><li>Чистка техніки й фільтрів</li></ul>
<h2>Скільки коштує</h2><p>Від 4 500 ₴ за 1-кімнатну. Точна сума — після фото або огляду.</p>""",
  [("Скільки триває?", "6–10 годин залежно від площі."),
   ("Коли замовляти?", "Через 1–2 дні після останнього «пильного» етапу.")]),

 ("stattya-khimchystka-dyvana.html",
  "Хімчистка дивана: ціна, час висихання, що важливо знати",
  "Хімчистка дивана: 900 ₴ і 4 години до «можна сідати»",
  "Хімчистка дивана у Вінниці: ціни, скільки сохне, чи вбиває пилових кліщів, що робити перед приїздом майстра.",
  """<p class="lead">Екстрактор витягує воду разом із брудом — оббивка не мокне до ранку.</p>
<table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>
<tr><td>Диван двомісний</td><td>900 ₴</td></tr>
<tr><td>Диван кутовий</td><td>від 1 400 ₴</td></tr>
<tr><td>Матрац</td><td>1 400 ₴</td></tr>
<tr><td>Килим до 3 м²</td><td>800 ₴</td></tr></tbody></table>
<h2>Як працює</h2>
<p>Насадка подає розчин під тиском і тут же витягує його разом із брудом. Сохне 3–4 години, запаху немає.</p>
<h2>Пилові кліщі</h2>
<p>Так, екстрактор витягує більшість алергенів. Повторювати раз на 6–9 місяців.</p>""",
  [("Чи можна чистити шкіру?", "Тільки спеціальним молочком, без води."),
   ("Скільки сохне?", "Диван — 3–4 години, кутовий — до 6.")]),
]

for fn, title, h1, desc, body, faq in ARTICLES:
    page(title + " | Чисто", desc, h1, [("Головна", "index.html"), ("Стаття", None)], body, fn,
         faq=faq, article=True, active="")
    print("стаття:", fn)



# ---------- про нас ----------
pronas_body = """
<div class="book" style="margin-top:22px">
  <div>
    <p class="lead">«Чисто» — невелика клінінгова команда з Вінниці. Двоє клінерів, своя хімія, своє обладнання. Прибираємо квартири, будинки й офіси з 2021 року.</p>
    <p>Нас можна попросити про одну й ту саму людину — ми не підміняємо клінерів на випадкових. Якщо клінер захворів, попереджаємо за день, а не за годину.</p>
  </div>
  <img src="../img/clean/team.webp" alt="Команда клінерів" style="width:100%;height:340px;object-fit:cover;border-radius:18px">
</div>
<h2>Що в нас є</h2>
<div class="cards">
  <div class="card"><h3>Своя хімія</h3><p>Тільки сертифіковані засоби: для санвузлів, кухні й дитячих — різні. Без хлорного «вбити все».</p></div>
  <div class="card"><h3>Своє обладнання</h3><p>Пилосос з фільтром, екстрактор для меблів, пароочисник. Не просимо «чи є в вас пилосос».</p></div>
  <div class="card"><h3>Фіксована ціна</h3><p>Суму називаємо до виїзду й пишемо в переписці. Доплати — тільки якщо ви попросили ще щось.</p></div>
</div>
<h2>Цифри</h2>
<table><tbody>
<tr><td>Працюємо у Вінниці</td><td>з 2021</td></tr>
<tr><td>Прибирань за цей час</td><td>2 100+</td></tr>
<tr><td>Клінерів у бригаді</td><td>2</td></tr>
<tr><td>Постійних клієнтів</td><td>60+</td></tr>
<tr><td>Повертаємося, якщо щось не так</td><td>24 год</td></tr>
</tbody></table>
<h2>Як починаємо</h2>
<ul>
<li>Приїжджаємо один раз разом, щоб показати, як працюємо.</li>
<li>Після першого прибирання — ваші побажання письмово, щоб наступні клінери їх бачили.</li>
<li>Далі — один і той самий графік, ті самі люди.</li>
</ul>
<p class="mono">Виїзд по Вінниці безкоштовний. За місто — за домовленістю.</p>
"""
page("Хто ми — клінінгова команда «Чисто» у Вінниці",
     "«Чисто» — клінінгова команда з Вінниці: двоє клінерів, своя хімія й обладнання, фіксована ціна. Працюємо з 2021 року.",
     "Хто ми", [("Головна", "index.html"), ("Хто ми", None)], pronas_body, "pro-nas.html", active="pronas",
     faq=[("Хто приїде прибирати?", "Наші клінери, закріплені за вашою адресою."),
          ("Чи можна познайомитись до замовлення?", "Так, перший раз можна бути вдома й подивитись, як ми працюємо.")])
print("pro-nas.html")

# ---------- sitemap ----------
urls = ["index.html", "tsiny.html", "kontakty.html", "pro-nas.html"] + [s[0] for s in SERVICES] + [a[0] for a in ARTICLES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{BASE}{u}</loc><changefreq>monthly</changefreq></url>")
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "sitemap.xml\n", encoding="utf-8")
print("всього сторінок:", len(urls))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генерує багатосторінковий демо-сайт клінінгу: головна, 5 послуг, блог і 6 SEO-статей."""
import json
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites/clean")
OUT.mkdir(parents=True, exist_ok=True)
BASE = "https://koskokos-art.github.io/sites/clean/"

CSS = """
:root{--bg:#eef1ef;--card:#f8faf9;--ink:#0f1f1c;--muted:#5f7169;--line:rgba(15,31,28,.13);--line2:rgba(15,31,28,.4);
--acc:#1f5c4a;--sans:"Manrope",-apple-system,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.6;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{width:min(1100px,100% - 40px);margin:0 auto}
header{position:sticky;top:0;z-index:20;background:rgba(238,241,239,.93);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:13px 0}
.logo{display:flex;align-items:center;gap:9px;font-weight:800;font-size:21px}
.logo i{width:20px;height:20px;border-radius:50%;background:var(--acc);position:relative}
.logo i::after{content:"";position:absolute;inset:5px;border-radius:50%;background:var(--bg)}
nav{display:flex;gap:20px;flex-wrap:wrap}
nav a{font-size:14px;color:var(--muted)}
nav a:hover{color:var(--ink)}
.tel{font-family:var(--mono);font-size:13px;white-space:nowrap}
@media (max-width:820px){nav{display:none}}
h1{font-size:clamp(34px,5vw,54px);font-weight:800;letter-spacing:-.02em;line-height:1.05;margin:14px 0 0}
h2{font-size:clamp(26px,3.4vw,36px);font-weight:800;letter-spacing:-.02em;line-height:1.1;margin:40px 0 12px}
h3{font-size:20px;margin:22px 0 6px}
p{margin:0 0 14px}
.mono{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.crumbs{padding-top:24px;font-size:13px;color:var(--muted)}
.crumbs a:hover{color:var(--ink)}
.lead{font-size:19px;color:var(--muted);margin-top:14px;max-width:46ch}
.hook{background:var(--card);border-left:2px solid var(--acc);padding:18px 22px;margin:26px 0}
table{width:100%;border-collapse:collapse;margin:14px 0 20px;font-size:16px}
td,th{padding:11px 0;border-bottom:1px solid var(--line);text-align:left}
th{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400}
td:last-child,th:last-child{text-align:right;font-family:var(--mono);font-size:14px;white-space:nowrap}
ul{margin:0 0 16px;padding-left:22px}li{margin-bottom:7px}
.cta{background:var(--ink);color:#f3efe6;padding:30px 28px;margin:40px 0;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}
.cta h3{margin:0;color:#f3efe6;font-size:26px}
.cta p{margin:6px 0 0;color:rgba(243,239,230,.7);font-size:14.5px}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:13px 22px;font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;white-space:nowrap}
.btn:hover{background:#2d7a63}
.faq{border-top:1px solid var(--line2);margin-top:10px}
.faq details{border-bottom:1px solid var(--line);padding:14px 0}
.faq summary{cursor:pointer;font-size:19px;font-weight:600;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq p{margin:8px 0 0;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:20px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 22px;display:block}
.card:hover{border-color:var(--acc)}
.card h3{margin:0 0 6px;font-size:21px}
.card p{margin:0;color:var(--muted);font-size:15px}
.card .mono{display:block;margin-top:14px}
@media (max-width:820px){.cards{grid-template-columns:1fr 1fr}}
@media (max-width:540px){.cards{grid-template-columns:1fr}}
.hero{padding:34px 0 30px;display:grid;grid-template-columns:1.1fr .9fr;gap:44px;align-items:center}
.hero img{border-radius:18px;width:100%;height:420px;object-fit:cover;display:block}
@media (max-width:860px){.hero img{height:300px}}
@media (max-width:860px){.hero{grid-template-columns:1fr}}
.facts{display:flex;gap:30px;flex-wrap:wrap;margin-top:26px}
.facts b{display:block;font-family:var(--mono);font-size:20px}
.facts span{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
footer{border-top:1px solid var(--line2);margin-top:50px;padding:26px 0 42px;font-size:13.5px;color:var(--muted)}
.frow{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.note{margin-top:16px;font-family:var(--mono);font-size:10px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.list a{display:block;border-bottom:1px solid var(--line);padding:14px 0;font-size:20px;font-weight:600}
.list a:hover{color:var(--acc)}
.list span{display:block;font-weight:400;font-size:14.5px;color:var(--muted);margin-top:4px}
"""


def page(title, desc, h1, crumbs, body, faq=None, canonical="", ld_type="WebPage", img="img-cleaning/hero.webp"):
    faq = faq or []
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "LocalBusiness", "name": "Чисто", "image": BASE + img,
             "address": {"@type": "PostalAddress", "addressLocality": "Вінниця", "addressCountry": "UA"},
             "priceRange": "від 500 ₴"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n,
                 ("item" if i < len(crumbs) - 1 else "item"): (u or BASE)}
                for i, (n, u) in enumerate(crumbs)]},
        ]
    }
    if ld_type == "Article":
        ld["@graph"].append({"@type": "Article", "headline": h1, "description": desc,
                             "inLanguage": "uk", "mainEntityOfPage": canonical or BASE})
    if faq:
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})

    crumbs_html = " / ".join(
        f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in crumbs)
    faq_html = ""
    if faq:
        faq_html = "<h2>Питання, які ставлять часто</h2><div class='faq'>" + "".join(
            f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</div>"
    html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical or BASE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{BASE}{img}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="logo" href="index.html"><i></i>Чисто</a>
    <nav>
      <a href="index.html#services">Послуги</a>
      <a href="blog.html">Блог</a>
      <a href="index.html#price">Ціни</a>
      <a href="index.html#contact">Контакти</a>
    </nav>
    <span class="tel">+380 __ ___ __ __</span>
  </div>
</header>
<main class="wrap">
  <p class="crumbs">{crumbs_html}</p>
  <h1>{h1}</h1>
  {body}
  {faq_html}
  <div class="cta">
    <div><h3>Порахуємо вашу квартиру за 2 хвилини</h3><p>Питаємо площу й день — називаємо суму. Без виїзду й передоплати.</p></div>
    <a class="btn" href="index.html#contact">Замовити прибирання</a>
  </div>
</main>
<footer>
  <div class="wrap">
    <div class="frow"><span>Чисто · клінінг · Вінниця</span><span>8:00–21:00 щодня</span><span>+380 __ ___ __ __</span></div>
    <p class="note">Демонстраційний макет. Не є офіційним сайтом — назва, ціни, телефони підставляються під конкретну компанію.</p>
  </div>
</footer>
</body>
</html>"""
    return html


# ---------- послуги ----------
SERVICES = [
 ("kvartyry.html", "Прибирання квартир у Вінниці — ціни від 1 900 ₴", "Прибирання квартир: фіксована ціна до виїзду",
  "Прибирання квартир у Вінниці: підтримуюче від 1 900 ₴, генеральне від 3 100 ₴. Перелік робіт, час, що входить у ціну.",
  """<p class="lead">Фіксована сума до виїзду, бригада з двох людей, свій інвентар. Ось з чого складається ціна.</p>
<div class="hook"><p>Найпоширеніша скарга на клінінг — «назвали одну ціну, на місці виявилось іншу». У нас ціна фіксується до виїзду.</p></div>
<h2>Ціни на прибирання квартир</h2>
<table><thead><tr><th>Квартира</th><th>Підтримуюче</th><th>Генеральне</th></tr></thead><tbody>
<tr><td>1-кімнатна, до 45 м²</td><td>1 900 ₴</td><td>3 100 ₴</td></tr>
<tr><td>2-кімнатна, до 65 м²</td><td>2 500 ₴</td><td>3 900 ₴</td></tr>
<tr><td>3-кімнатна, до 90 м²</td><td>3 400 ₴</td><td>4 900 ₴</td></tr>
<tr><td>Будинок, до 150 м²</td><td>від 4 200 ₴</td><td>від 6 500 ₴</td></tr></tbody></table>
<h2>Що входить</h2>
<ul><li>Пил з усіх відкритих поверхонь</li><li>Пилосос: килими, дивани, щілини</li><li>Миття підлоги у два проходи</li><li>Санвузол: сантехніка, кахель, дзеркала</li><li>Кухня: фасади, стільниця, мийка</li><li>Плінтуси, ручки, вимикачі</li><li>Винос сміття</li></ul>
<h2>Скільки триває</h2><p>Підтримуюче — 2–3 години, генеральне — 5–6 годин. Час погоджуємо заздалегідь.</p>""",
  [("Чи потрібно бути вдома?", "Ні. Перший раз краще показати, де що лежить; далі залишаєте ключ або погоджуємо час."),
   ("Що робите, якщо щось зіпсували?", "Компенсуємо вартість речі. Таких випадків було два за весь час."),
   ("Можна замовити лише санвузол?", "Так: санвузол від 700 ₴, вікна 120 ₴/стулка.")]),

 ("pislya-remontu.html", "Прибирання після ремонту у Вінниці — від 4 500 ₴", "Прибирання після ремонту: 4 помилки, через які переробляють",
  "Прибирання після ремонту у Вінниці: будівельний пил, сліди фарби та шпаклівки. Ціни від 4 500 ₴, що входить.",
  """<p class="lead">Будівельний пил осідає ще тижнями після того, як ви прибрали «начисто». Ось чотири помилки, які ми бачимо на об'єктах.</p>
<h2>Помилка 1. Мити пил водою одразу</h2><p>Сухий будівельний пил спочатку збирають пилососом з фільтром, і лише потім миють. Інакше він перетворюється на шар, який присихає до плитки й скла.</p>
<h2>Помилка 2. Не міняти воду</h2><p>Одна ганчірка на всю квартиру розвозить бруд. На 2-кімнатну треба 6–8 змін води — це норма.</p>
<h2>Помилка 3. Чистити фарбу розчинником</h2><p>Сліди фарби зі скла знімаються скребком і спеціальним засобом. Розчинник зіпсує раму й пластик.</p>
<h2>Помилка 4. Забути про витяжку й фільтри</h2><p>Фільтри пральної машини, витяжка, щітки пилососа — у них забивається пил. Не прочистите — за кілька днів знову «в пилу».</p>
<h2>Ціни</h2>
<table><thead><tr><th>Об'єкт</th><th>Ціна</th></tr></thead><tbody>
<tr><td>1-кімнатна, до 45 м²</td><td>від 4 500 ₴</td></tr>
<tr><td>2-кімнатна, до 65 м²</td><td>від 5 800 ₴</td></tr>
<tr><td>3-кімнатна, до 90 м²</td><td>від 7 200 ₴</td></tr>
<tr><td>Будинок, до 150 м²</td><td>від 9 500 ₴</td></tr></tbody></table>""",
  [("Коли замовляти прибирання після ремонту?", "Через 1–2 дні після останнього «пильного» етапу."),
   ("Чи ви прибираєте будівельне сміття?", "Виносимо, якщо воно спаковане; демонтаж і вивіз великого обсягу — окремо."),
   ("Чи можна прибрати частину квартири?", "Так, рахуємо за площами. Мінімальний виїзд — 2 000 ₴.")]),

 ("ofisy.html", "Прибирання офісів у Вінниці — 70 ₴/м²", "Прибирання офісів: щодня або за графіком",
  "Прибирання офісів у Вінниці: разове, щоденне, тричі на тиждень. 70 ₴/м². Приходимо до або після робочого дня.",
  """<p class="lead">Приходимо до або після робочого дня. Одна бригада, свій інвентар, ніяких простих домовленостей.</p>
<h2>Формати</h2>
<table><thead><tr><th>Формат</th><th>Ціна</th></tr></thead><tbody>
<tr><td>Разове прибирання</td><td>70 ₴/м²</td></tr>
<tr><td>Щодня (абонемент)</td><td>50 ₴/м²</td></tr>
<tr><td>Тричі на тиждень</td><td>58 ₴/м²</td></tr>
<tr><td>Після ремонту офісу</td><td>від 6 000 ₴</td></tr></tbody></table>
<h2>Що входить</h2>
<ul><li>Пил на столах, підвіконнях, техніці</li><li>Миття підлоги, плінтусів</li><li>Санвузли, кухня або зона кави</li><li>Миття скла перегородок</li><li>Винос сміття</li></ul>
<h2>Чому це працює</h2><p>Регулярне прибирання дешевше за разове «запущення»: підтримувати чистоту простіше, ніж відмивати накопичене.</p>""",
  [("Чи можна прибирати після 18:00?", "Так, більшість офісів ми обслуговуємо ввечері або вранці до 9:00."),
   ("Чи потрібно підписувати договір?", "Для абонемента — так, простий договір на 1 сторінку.")]),

 ("vikna.html", "Миття вікон у Вінниці — 120 ₴/стулка", "Миття вікон у Вінниці: склопакети, рами, підвіконня",
  "Миття вікон у Вінниці: склопакети, рами, підвіконня — 120 ₴ за стулку. Висотні роботи за домовленістю.",
  """<p class="lead">Склопакети, рами, підвіконня. Висотні роботи — окремо, зі страховкою.</p>
<h2>Ціни</h2>
<table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>
<tr><td>Склопакет, 1 стулка</td><td>120 ₴</td></tr>
<tr><td>Балконний блок</td><td>від 400 ₴</td></tr>
<tr><td>Миємо рами й підвіконня</td><td>+50 ₴</td></tr>
<tr><td>Вітрина / комерційне скло</td><td>від 80 ₴/м²</td></tr></tbody></table>
<h2>Як миємо</h2>
<ul><li>Знімаємо бруд з рам і підвіконь</li><li>Миємо скло у два проходи, гумовим скребком</li><li>Протираємо насухо, щоб не було розводів</li></ul>""",
  [("Чи можна мити вікна взимку?", "Так, поки температура вище −5°C і без вітру."),
   ("Ви миєте висотні вікна?", "Так, за домовленістю — обговорюємо безпеку й часу.")]),

 ("himchystka.html", "Хімчистка дивана у Вінниці — 900 ₴", "Хімчистка меблів: диван 900 ₴, матрац 1 400 ₴",
  "Хімчистка дивана, матраца, килима у Вінниці: екстрактор, висихає за 4 години. Ціни та що робити перед приїздом.",
  """<p class="lead">Екстрактор витягує воду разом із брудом — оббивка не мокне до ранку.</p>
<h2>Ціни</h2>
<table><thead><tr><th>Послуга</th><th>Ціна</th></tr></thead><tbody>
<tr><td>Диван двомісний</td><td>900 ₴</td></tr>
<tr><td>Диван кутовий</td><td>від 1 400 ₴</td></tr>
<tr><td>Крісло</td><td>400 ₴</td></tr>
<tr><td>Матрац 160×200</td><td>1 400 ₴</td></tr>
<tr><td>Килим, до 3 м²</td><td>800 ₴</td></tr></tbody></table>
<h2>Що важливо знати</h2>
<ul><li>Тканина: велюр, рогожка, шкіра — для кожної свій засіб</li><li>Плями від кави, вина, крові, сечі — кажіть одразу</li><li>Шкіру не миємо водою — чистимо спеціальним молочком</li><li>Сохне 3–4 години</li></ul>""",
  [("Чи можна хімчистити диван з дітьми вдома?", "Так, засоби сертифіковані, після роботи провітрюємо 20–30 хвилин."),
   ("Чи виводить хімчистка запах сечі?", "У 9 випадках з 10 — так. Якщо ні, скажемо до початку роботи.")]),
]

for fn, title, h1, desc, body, faq in SERVICES:
    crumbs = [("Головна", "index.html"), ("Послуги", None)]
    html = page(title + " | Чисто", desc, h1, crumbs, body, faq=faq, canonical=BASE + fn)
    (OUT / fn).write_text(html, encoding="utf-8")
    print("услуга:", fn)

# ---------- статьи ----------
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
<p>Просто беріть підтримуюче раз на тиждень і генеральне раз на три місяці. Це дешевше, ніж одне «велике» прибирання раз на рік, коли все вже запущено.</p>""",
  [("Чи є приховані доплати?", "Ні. Ціна фіксується до виїзду; додаткові роботи — лише після вашого «так»."),
   ("Чи входить винос сміття?", "Так, у всі формати.")]),

 ("stattya-hneralne-prybyrannya.html",
  "Генеральне прибирання квартири: що входить і скільки триває",
  "Генеральне прибирання: що входить у перелік робіт",
  "Що входить у генеральне прибирання квартири, скільки триває і як часто його робити. Перелік робіт і ціни.",
  """<p class="lead">Генеральне — це не «те саме, але довше». Це інший список робіт.</p>
<h2>Що додається до звичайного прибирання</h2>
<ul><li>Вікна зсередини й підвіконня</li><li>Шафи, полиці, двері, рами</li><li>Техніка: духовка, холодильник, витяжка</li><li>Важкодоступні місця: за меблями, плінтуси, радіатори</li><li>Люстри, світильники, дзеркала</li><li>Хімчистка м'яких меблів за бажанням</li></ul>
<h2>Скільки триває</h2><p>1-кімнатна — 4 години, 2-кімнатна — 5–6, 3-кімнатна — до 7. Двоє клінерів.</p>
<h2>Як часто</h2><p>Раз на 3 місяці — оптимально. Якщо є тварини або діти — раз на 2 місяці.</p>""",
  [("Чи можна генеральне без вікон?", "Так, тоді ціна менша на 15%."),
   ("Скільки коштує 3-кімнатна генеральне?", "4 900 ₴.")]),

 ("stattya-pislya-remontu.html",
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

 ("stattya-yak-vybraty-kompaniyu.html",
  "Як вибрати клінінгову компанію: 10 питань",
  "Як вибрати клінінгову компанію: 10 питань, які варто поставити",
  "10 питань, які варто поставити клінінговій компанії перед замовленням: ціна, інвентар, хімія, відповідальність.",
  """<p class="lead">Десять питань — і ви зрозумієте, чи варто мати справу з компанією.</p>
<h2>Питання</h2>
<ul><li>Чи фіксується ціна до виїзду? Якщо «подивимося на місці» — це ризик.</li><li>Скільки людей приїде? Один клінер на 3-кімнатні — це 6 годин.</li><li>Свій пилосос і хімія чи розраховують на ваші?</li><li>Що входить у ціну: вікна, техніка, санвузол?</li><li>Що роблять, якщо щось зіпсують?</li><li>Чи є відгуки не тільки в Instagram?</li><li>Чи можна подивитися приклад саме вашої ніші?</li><li>Хто приїде — співробітник чи підрядник?</li><li>Чи можна записатись на конкретний час?</li><li>Чи повертаються, якщо щось пропустили?</li></ul>
<h2>Висновок</h2><p>Хороша компанія відповідає коротко й конкретно, без «залежить».</p>""",
  [("Чи потрібно укладати договір?", "Для разового прибирання — ні, для абонемента — так."),
   ("Яка ціна - нормальна?", "У Вінниці 2026: 1 900–2 500 ₴ за 1-комнатную.")]),

 ("stattya-himchystka-dyvana.html",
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

 ("stattya-yak-chasto-prybyraty.html",
  "Як часто потрібно робити генеральне прибирання",
  "Як часто робити генеральне прибирання: графік на рік",
  "Графік прибирання квартири: що робити щотижня, щомісяця і раз на сезон. Простий план, який реально виконувати.",
  """<p class="lead">Головна помилка — «прибрати все і одразу». Краще ритм.</p>
<h2>План</h2>
<ul><li>Щотижня: підтримуюче прибирання</li><li>Щомісяця: техніка, холодильник, витяжка</li><li>Щосезону: вікна й генеральне</li><li>Раз на рік: хімчистка дивана й матраців</li></ul>
<h2>Чому це працює</h2>
<p>Регулярність коштує менше, ніж одне велике прибирання запущеної квартири.</p>""",
  [("А якщо є тварина?", "Прибирання кожні 3–4 дні або придбати робота-пилососа."),
   ("Чи можна самостійно?", "Можна, але генеральне зазвичай займає цілий день.")]),
]

posts = []
for fn, title, h1, desc, body, faq in ARTICLES:
    crumbs = [("Головна", "index.html"), ("Блог", "blog.html"), ("Стаття", None)]
    html = page(title + " | Чисто", desc, h1, crumbs, body, faq=faq, canonical=BASE + fn, ld_type="Article")
    (OUT / fn).write_text(html, encoding="utf-8")
    posts.append((fn, title, desc[:110]))
    print("статья:", fn)

# ---------- блог ----------
blog_cards = "".join(
    f'<a class="card" href="{fn}"><h3>{title}</h3><p>{d}</p><span class="mono">Читати →</span></a>'
    for fn, title, d in posts)
blog_body = f"""<p class="lead">Статті про ціни, роботи й типові помилки — з прикладами наших об'єктів.</p>
<div class="cards">{blog_cards}</div>"""
(OUT / "blog.html").write_text(page(
    "Блог про прибирання | Чисто", "Статті про прибирання: ціни, що входить у роботу, як вибрати компанію.",
    "Блог", [("Головна", "index.html"), ("Блог", None)], blog_body, canonical=BASE + "blog.html"), encoding="utf-8")
print("blog.html")

# ---------- главная ----------
svc_cards = "".join(
    f'<a class="card" href="{fn}"><h3>{h1}</h3><p>{desc}</p><span class="mono">Детальніше →</span></a>'
    for fn, t, h1, desc, *_ in SERVICES)

home_body = f"""
<div class="hero">
  <div>
    <p class="mono">Вінниця · виїзд щодня 8:00–21:00</p>
    <p class="lead" style="font-size:20px">Прибираємо квартири, будинки й офіси. Своя хімія, своє обладнання, фіксована ціна до виходу.</p>
    <div class="facts">
      <div><b>від 1 900 ₴</b><span>квартира під ключ</span></div>
      <div><b>2–4 год</b><span>звичайне прибирання</span></div>
      <div><b>2 клінери</b><span>виїжджають разом</span></div>
    </div>
  </div>
  <img src="../img/clean/hero.webp" alt="Клінер з пилососом">
</div>

<h2>Послуги</h2>
<div class="cards">{svc_cards}</div>

<h2>Як працюємо</h2>
<ul>
  <li><b>Заявка.</b> Пишете в Telegram або дзвоните — площа й що важливо прибрати.</li>
  <li><b>Ціна й час.</b> Називаємо суму, обираємо день, фіксуємо в переписці.</li>
  <li><b>Приїзд.</b> Клінери приходять зі своєю хімією та обладнанням.</li>
  <li><b>Приймання.</b> Проходите по квартирі; якщо щось не так — повертаємося.</li>
</ul>

<h2>Блог</h2>
<div class="cards">
  {''.join(f'<a class="card" href="{fn}"><h3>{t}</h3><span class="mono">Читати →</span></a>' for fn, t, _ in posts[:3])}
  <a class="card" href="blog.html"><h3>Всі статті →</h3><p>Ціни, роботи, типові помилки</p></a>
</div>
"""
(OUT / "index.html").write_text(page(
    "Чисто — клінінг у Вінниці: прибирання квартир від 1 900 ₴",
    "Клінінг у Вінниці: прибирання квартир від 1 900 ₴, будинків, офісів. Хімчистка меблів, миття вікон. Фіксована ціна до виїзду.",
    "Порядок, який видно з порога", [("Головна", None)], home_body,
    faq=[("Чи потрібно бути вдома?", "Ні, перший раз краще показати де що лежить."),
         ("Скільки коштує прибирання?", "1-кімнатна — 1 900 ₴, 2-кімнатна — 2 500 ₴."),
         ("Чи є виїзд за місто?", "Так, по Вінницькій області — за домовленістю.")],
    canonical=BASE + "index.html"), encoding="utf-8")
print("index.html")

# ---------- sitemap + robots ----------
urls = ["index.html", "blog.html"] + [s[0] for s in SERVICES] + [a[0] for a in ARTICLES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{BASE}{u}</loc><changefreq>monthly</changefreq></url>")
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "sitemap.xml\n", encoding="utf-8")
print("sitemap.xml, robots.txt | страниц:", len(urls))

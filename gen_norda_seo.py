#!/usr/bin/env python3
"""Генерит 3 SEO-страницы для демо NORDA (структура норда + Article/FAQ JSON-LD)."""
import json
from pathlib import Path

OUT = Path("/home/ubuntu/.hermes/profiles/site/workspace/public-sites")

CSS = """
:root{--paper:#f2efe8;--ink:#10202e;--muted:#5d6a75;--acc:#b9693f;--line:rgba(16,32,46,.14);--line2:rgba(16,32,46,.38);
--serif:"Playfair Display",Georgia,serif;--sans:"Inter",-apple-system,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.62;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{width:min(760px,100% - 40px);margin:0 auto}
header{border-bottom:1px solid var(--line);background:rgba(242,239,232,.94);position:sticky;top:0;z-index:5;backdrop-filter:blur(8px)}
.bar{display:flex;justify-content:space-between;align-items:center;padding:12px 0}
.bar img{height:38px;width:auto;display:block}
.bar a.tel{font-family:var(--mono);font-size:12.5px;text-decoration:none}
.mono{font-family:var(--mono);font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:var(--muted)}
.crumbs{padding-top:26px}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--ink)}
h1{font-family:var(--serif);font-weight:500;font-size:clamp(34px,5vw,52px);line-height:1.06;letter-spacing:-.01em;margin:14px 0 0}
h2{font-family:var(--serif);font-weight:500;font-size:clamp(26px,3.4vw,34px);line-height:1.15;margin:38px 0 12px}
h3{font-size:19px;margin:22px 0 6px}
p{margin:0 0 14px}
.lead{font-size:20px;color:var(--muted);margin-top:16px;max-width:44ch}
.hook{background:#fbf9f5;border-left:2px solid var(--acc);padding:18px 22px;margin:26px 0;font-size:18px}
table{width:100%;border-collapse:collapse;margin:14px 0 20px;font-size:16px}
td,th{padding:11px 0;border-bottom:1px solid var(--line);text-align:left}
th{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400}
td:last-child,th:last-child{text-align:right;font-family:var(--mono);font-size:14px;white-space:nowrap}
ul{margin:0 0 16px;padding-left:22px}
li{margin-bottom:7px}
.cta{background:var(--ink);color:#f3efe6;padding:30px 28px;margin:38px 0;display:flex;justify-content:space-between;gap:22px;flex-wrap:wrap;align-items:center}
.cta h3{margin:0;color:#f3efe6;font-family:var(--serif);font-weight:500;font-size:26px}
.cta p{margin:6px 0 0;color:rgba(243,239,230,.7);font-size:14.5px}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:13px 22px;font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;white-space:nowrap}
.btn:hover{background:#a55a33}
.faq{border-top:1px solid var(--line2);margin-top:10px}
.faq details{border-bottom:1px solid var(--line);padding:14px 0}
.faq summary{cursor:pointer;font-family:var(--serif);font-size:20px;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq p{margin:8px 0 0;color:var(--muted)}
footer{border-top:1px solid var(--line2);padding:26px 0 40px;margin-top:46px;font-size:13px;color:var(--muted);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.more{border-top:1px solid var(--line2);margin-top:44px;padding-top:22px}
.more a{display:block;padding:13px 0;border-bottom:1px solid var(--line);text-decoration:none;font-family:var(--serif);font-size:21px}
.more a:hover{color:var(--acc)}
"""

PAGES = [
{
 "file": "norda-prybyrannya-kvartyry.html",
 "title": "Прибирання квартир у Львові: ціна від 1 900 ₴ — що входить у роботу | Nodra Cleaning",
 "desc": "Прибирання квартир у Львові: фіксована ціна до виїзду, перелік робіт, скільки триває і чому не варто доплачувати за «генеральне». Ціни Nodra Cleaning 2026.",
 "h1": "Прибирання квартир у Львові: ціна від 1 900 ₴ і що саме за неї роблять",
 "lead": "Фіксована сума до виїзду, бригада з двох людей, свій інвентар. Ось з чого складається ціна і де компанії часто дозволяють собі зайве.",
 "intro": """<p>Найпоширеніша скарга на клінінгові компанії — «назвали одну ціну, на місці виявилось іншу». У Nodra Cleaning ціна фіксується до виїзду: ми питаємо площу й тип прибирання телефоном, називаємо суму, і вона не змінюється.</p>
<p>Нижче — що входить у підтримуюче і генеральне прибирання, скільки триває кожне і за що ми не беремо грошей.</p>""",
 "sections": [
  ("h2", "Скільки коштує прибирання квартири у Львові"),
  ("table", [["Квартира", "Підтримуюче", "Генеральне"], ["1-кімнатна, до 45 м²", "1 900 ₴", "3 100 ₴"], ["2-кімнатна, до 65 м²", "2 500 ₴", "3 900 ₴"], ["3-кімнатна, до 90 м²", "3 400 ₴", "4 900 ₴"], ["Будинок, до 150 м²", "від 4 200 ₴", "від 6 500 ₴"]]),
  ("p", "Додаткові роботи — окремо: вікна 120 ₴ за стулку, хімчистка дивана 900 ₴, холодильник зсередини 500 ₴. Ми не додаємо їх у чек без попередження."),
  ("h2", "Що входить у підтримуюче прибирання"),
  ("ul", ["Пил з усіх відкритих поверхонь", "Пилосос: килими, дивани, щілини", "Миття підлоги у два проходи", "Санвузол: сантехніка, кахель, дзеркала", "Кухня: фасади, стільниця, мийка", "Дзеркала й скло без розводів", "Плінтуси, ручки, вимикачі", "Винос сміття"]),
  ("p", "Цього достатньо, щоб квартира була чистою щотижня. Генеральне додає вікна зсередини, шафи, техніку, важкодоступні місця — і його роблять раз на 3 місяці, а не щотижня."),
  ("h2", "Скільки триває і коли чекати результат"),
  ("p", "Підтримуюче — 2–3 години, генеральне — 5–6 годин, після ремонту — від 6 до 10. Якщо прибираємо перед приходом гостей, час погоджуємо заздалегідь, а не «як вийде»."),
  ("h2", "Чому «дешевше» часто означає дорожче"),
  ("p", "Компанії, які беруть 1 200 ₴ за квартиру, зазвичай приїжджають однією людиною, без пилососа й засобів для санвузла. Ви доплачуєте за все окремо або переробляєте самі. Ми працюємо бригадою з двох і привозимо своє обладнання."),
 ],
 "faq": [
  ("Чи потрібно бути вдома?", "Ні. Перший раз краще показати, де що лежить; далі залишаєте ключ або погоджуємо час."),
  ("Що робите, якщо щось зіпсували?", "Компенсуємо вартість речі. Таких випадків було два за весь час, обидва закрили того ж дня."),
  ("Можна замовити лише санвузол?", "Так, окремі роботи — за прайсом: санвузол від 700 ₴, вікна 120 ₴/стулка."),
 ],
},
{
 "file": "norda-prybyrannya-pislya-remontu.html",
 "title": "Прибирання після ремонту у Львові: 4 помилки, які коштують повторного прибирання | Nodra",
 "desc": "Як прибрати квартиру після ремонту так, щоб не повертатися: будівельний пил, сліди фарби, шпаклівки, клею. Ціни прибирання після ремонту у Львові від 4 500 ₴.",
 "h1": "Прибирання після ремонту: 4 помилки, через які доводиться переробляти",
 "lead": "Будівельний пил осідає ще тижнями після того, як ви прибрали «начисто». Ось що роблять не так і як прибрати один раз.",
 "intro": """<p>Після ремонту пил у квартирі інший, ніж побутовий: дрібна цементна й гіпсова фракція, яка не збирається звичайним пилососом із мішком. Якщо її кілька разів протерти мокрою ганчіркою — вийде цементна «плівка» на плитці.</p>
<p>Ось чотири помилки, які ми бачимо на післяремонтних об'єктах, і як їх уникнути.</p>""",
 "sections": [
  ("h2", "Помилка 1. Мити пил водою одразу"),
  ("p", "Сухий будівельний пил спочатку збирають пилососом з фільтром, і лише потім миють. Інакше він перетворюється на шар, який присихає до плитки й скла."),
  ("h2", "Помилка 2. Не міняти воду"),
  ("p", "Одна ганчірка на всю квартиру розвозить бруд по всіх кімнатах. Нам потрібно 6–8 змін води на 2-кімнатну після ремонту — це норма, а не «перевитрата»."),
  ("h2", "Помилка 3. Чистити фарбу розчинником"),
  ("p", "Сліди фарби зі скла знімаються спеціальним скребком і засобом. Розчинник зіпсує раму, а якщо потрапить на пластик — залишить пляму назавжди."),
  ("h2", "Помилка 4. Забути про витяжку й фільтри"),
  ("p", "Фільтри пральної машини, витяжка, щітки пилососа — у них забивається будівельний пил. Якщо їх не прочистити, за кілька днів усе знову буде «в пилу»."),
  ("h2", "Скільки коштує прибирання після ремонту у Львові"),
  ("table", [["Об'єкт", "Ціна"], ["1-кімнатна, до 45 м²", "від 4 500 ₴"], ["2-кімнатна, до 65 м²", "від 5 800 ₴"], ["3-кімнатна, до 90 м²", "від 7 200 ₴"], ["Будинок, до 150 м²", "від 9 500 ₴"]]),
  ("p", "Точну суму називаємо після фото або огляду: важлива площа й тип забруднення (шпаклівка, плитка, фарба, натяжні стелі)."),
  ("h2", "Що входить у роботу"),
  ("ul", ["Сухе збирання пилу зі стель і стін", "Миття плитки та швів від цементу", "Видалення слідів фарби, клею, шпаклівки зі скла", "Миття підвіконь і рам", "Два-три проходи підлоги", "Чистка техніки й фільтрів", "Винос будівельного сміття"]),
 ],
 "faq": [
  ("Коли замовляти прибирання після ремонту?", "Через 1–2 дні після останнього «пильного» етапу — коли більше нічого не ріжуть і не шліфують."),
  ("Чи ви прибираєте будівельне сміття?", "Виносимо, якщо воно вже спаковане; демонтаж і вивезення великим обсягом — окремою домовленістю."),
  ("Чи можна прибрати частину квартири?", "Так, рахуємо за площами кімнат. Мінімальний виїзд — 2 000 ₴."),
 ],
},
{
 "file": "norda-himchystka-dyvana.html",
 "title": "Хімчистка дивана у Львові: ціна 900 ₴, висихає за 4 години | Nodra Cleaning",
 "desc": "Хімчистка дивана, матраца та килима у Львові з екстрактором: ціни, скільки сохне, що робити перед приїздом майстра. Виїзд того ж дня.",
 "h1": "Хімчистка дивана: 900 ₴ і 4 години до «можна сідати»",
 "lead": "Екстрактор витягує воду разом із брудом, тому оббивка не мокне до ранку. Ось як це працює і скільки коштує.",
 "intro": """<p>Диван накопичує пилотих кліщів, шерсть, залишки їжі й піт — і поверхове протирання це не прибирає. Ми працюємо екстрактором: насадка подає розчин під тиском і тут же витягує його разом із брудом у бак.</p>
<p>Після цього оббивка сохне 3–4 години, а не «до завтра», і запаху немає.</p>""",
 "sections": [
  ("h2", "Ціни на хімчистку у Львові"),
  ("table", [["Послуга", "Ціна"], ["Диван двомісний", "900 ₴"], ["Диван кутовий", "від 1 400 ₴"], ["Крісло", "400 ₴"], ["Матрац 160×200", "1 400 ₴"], ["Килим, до 3 м²", "800 ₴"]]),
  ("h2", "Що важливо знати перед замовленням"),
  ("ul", ["Тканина: велюр, рогожка, шкіра — для кожної свій засіб", "Плями від кави, вина, крові, сечі тварин — кажіть одразу, вони потребують іншого розчину", "Дитячі матраци й меблі для алергіків — працюємо гіпоалергенною лінійкою", "Шкіру не миємо водою — чистимо спеціальним молочком"]),
  ("h2", "Скільки триває"),
  ("p", "Диван — 1–1,5 години, матрац — до години, килим — 40–60 хвилин. Виїзд того ж дня, якщо замовити до 15:00."),
  ("h2", "Чи виводить хімчистка запах"),
  ("p", "Запах сечі тварин виводиться у 9 випадках із 10, якщо він не в старих рештках тканини. Якщо не вийде — скажемо до початку роботи, а не після."),
 ],
 "faq": [
  ("Чи можна хімчистити диван з дітьми вдома?", "Так, засоби сертифіковані, а після роботи кімнату провітрюють 20–30 хвилин."),
  ("Скільки сохне?", "Кутовий — до 5–6 годин, двомісний — 3–4. Узимку трохи довше, якщо холодно."),
  ("Що робити перед приїздом майстра?", "Звільнити підхід до меблів і прибрати з неї дрібні речі."),
 ],
},
]

for P in PAGES:
    blocks = []
    for kind, val in P["sections"]:
        if kind == "h2": blocks.append(f"<h2>{val}</h2>")
        elif kind == "p": blocks.append(f"<p>{val}</p>")
        elif kind == "ul": blocks.append("<ul>" + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
        elif kind == "table":
            head = "".join(f"<th>{c}</th>" for c in val[0])
            body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in val[1:])
            blocks.append(f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>")
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in P["faq"])
    more = [x for x in PAGES if x["file"] != P["file"]]
    more_html = "".join(f'<a href="{m["file"]}">{m["h1"]}</a>' for m in more)
    ld = {
      "@context": "https://schema.org",
      "@graph": [
        {"@type": "Article", "headline": P["h1"], "description": P["desc"], "inLanguage": "uk",
         "author": {"@type": "Organization", "name": "Nodra Cleaning"},
         "publisher": {"@type": "Organization", "name": "Nodra Cleaning"},
         "mainEntityOfPage": f"https://koskokos-art.github.io/sites/{P['file']}"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in P["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Nodra Cleaning", "item": "https://koskokos-art.github.io/sites/norda.html"},
          {"@type": "ListItem", "position": 2, "name": P["h1"], "item": f"https://koskokos-art.github.io/sites/{P['file']}"}]}
      ]
    }
    html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{P["title"]}</title>
<meta name="description" content="{P["desc"]}">
<link rel="icon" type="image/png" href="img/norda/logo.png">
<meta property="og:type" content="article">
<meta property="og:title" content="{P["title"]}">
<meta property="og:description" content="{P["desc"]}">
<meta property="og:image" content="img/norda/hero.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&family=Inter:wght@300;400;500&family=IBM+Plex+Mono:wght@400&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap bar">
  <a href="norda.html"><img src="img/norda/logo.png" alt="Nodra Cleaning"></a>
  <a class="tel" href="tel:+380000000000">+380 __ ___ __ __</a>
</div></header>
<main class="wrap">
  <p class="crumbs mono"><a href="norda.html">Головна</a> / Стаття</p>
  <h1>{P["h1"]}</h1>
  <p class="lead">{P["lead"]}</p>
  <div class="hook">{P["intro"]}</div>
  {''.join(blocks)}
  <div class="cta">
    <div><h3>Порахуємо вашу квартиру за 2 хвилини</h3><p>Питаємо площу й день — називаємо суму. Без виїзду й без передоплати.</p></div>
    <a class="btn" href="norda.html#cta">Залишити заявку</a>
  </div>
  <h2>Питання, які ставлять часто</h2>
  <div class="faq">{faq_html}</div>
  <div class="more"><p class="mono">Читайте також</p>{more_html}</div>
</main>
<footer class="wrap">
  <span>Nodra Cleaning · Львів</span><span>8:00–21:00 щодня</span>
</footer>
</body>
</html>
"""
    (OUT / P["file"]).write_text(html, encoding="utf-8")
    print("готово:", P["file"], len(html))

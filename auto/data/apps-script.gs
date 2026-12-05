/**
 * Apps Script для Google-таблицы «Ціни» (одна вкладка, 3 колонки).
 *
 * ЯК ПІДКЛЮЧИТИ (один раз, 5 хвилин):
 * 1. Google Drive → Створити → Google Таблиці → Файл → Імпорт → demo.csv → «Замінити поточний аркуш»
 * 2. Аркуш перейменувати на: Ціни
 * 3. Розширення → Apps Script → видалити шаблон → вставити цей код → зберегти
 * 4. Розгорнути → Новий розгорток → тип: Веб-додаток
 *    - Виконувати від імені: Я
 *    - Доступ: Усі, у кого є посилання
 * 5. Розгорнути → дозволити → скопіювати URL, що закінчується на /exec
 * 6. Цей URL вставити в файл auto/data/source.js (один рядок) — і все.
 */

var SETTINGS = {
  'БРЕНД': 'brand',
  'ПІДПИС': 'subtitle_small',
  'ТЕЛЕФОН': 'phone',
  'АДРЕСА': 'address',
  'ГОДИНИ': 'hours',
  'ЗАГОЛОВОК': 'h1',
  'ПІДЗАГОЛОВОК': 'lead'
};

function doGet() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  var values = sheet.getDataRange().getValues();

  var out = {
    updated: Utilities.formatDate(new Date(), 'Europe/Kyiv', 'dd.MM, HH:mm'),
    source: 'Google-таблиця',
    settings: {},
    season: {},
    rows: [],
    notes: ''
  };

  for (var i = 0; i < values.length; i++) {
    var a = String(values[i][0] || '').trim();
    var b = String(values[i][1] || '').trim();
    var c = String(values[i][2] || '').trim();
    if (!a) continue;

    var key = a.toUpperCase();
    if (i === 0 && /КЛЮЧ|РОЗДІЛ|НАЗВА|ПОСЛУГА/.test(key)) continue;

    if (SETTINGS[key]) { out.settings[SETTINGS[key]] = b || c; continue; }
    if (key === 'ЗИМА' || key === 'WINTER') { out.season.winter = { price: c, note: 'за колесо R16–R17 · сезон зими' }; continue; }
    if (key === 'ЛІТО' || key === 'ЛИТО' || key === 'SUMMER') { out.season.summer = { price: c, note: 'за колесо R16–R17 · сезон літа' }; continue; }
    if (key.indexOf('ПРИМІТК') === 0 || key.indexOf('NOTE') === 0) { out.notes = b || c; continue; }

    out.rows.push({ radius: a, desc: (b === '-' ? '' : b), price: c });
  }

  return ContentService
    .createTextOutput(JSON.stringify(out))
    .setMimeType(ContentService.MimeType.JSON);
}

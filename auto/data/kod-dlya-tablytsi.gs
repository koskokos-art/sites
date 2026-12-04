// Вставляється в Google-таблицю: Розширення → Apps Script
// Потім: Розгорнути → Новий розгорток → Веб-додаток → Доступ: усі → Розгорнути
// Отримана URL ставиться в сайт: const DATA_URL = '<URL>';

function doGet() {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Прайс');
  const rows = sh.getRange(2, 1, sh.getLastRow() - 1, 3).getValues()
    .filter(r => String(r[0]).trim() !== '')
    .map(r => ({ radius: String(r[0]), desc: String(r[1]), price: String(r[2]) }));

  const cfg = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Налаштування');
  const get = (a) => cfg ? String(cfg.getRange(a).getValue()) : '';

  const out = {
    updated: Utilities.formatDate(new Date(), 'Europe/Kyiv', 'yyyy-MM-dd HH:mm'),
    source: 'Google-таблиця власника',
    season: {
      winter: { price: get('B2'), note: get('B3') },
      summer: { price: get('B4'), note: get('B5') }
    },
    rows: rows,
    notes: get('B6')
  };

  return ContentService.createTextOutput(JSON.stringify(out))
    .setMimeType(ContentService.MimeType.JSON);
}

# NISOC Nearest Assets Mini Map

دومین مینی‌اپ عملیاتی برای **NISOC** — متمایز از استعلام INTERSECTS.

## داستان کاربری

مهندس برنامه‌ریزی می‌خواهد محل حفر **چاه جدید** (یا تأسیسات جدید) را ارزیابی کند:

1. نقطه محل پیشنهادی را روی نقشه می‌زند  
2. شعاع جستجو را تنظیم می‌کند (مثلاً ۲۰۰۰ متر)  
3. لایه‌های دارایی موجود را انتخاب می‌کند  
4. نزدیک‌ترین دارایی‌ها را **به‌ترتیب فاصله** می‌بیند  

## تفاوت با Inquiry

| | استعلام حادثه (`nisoc-minimap`) | نزدیک‌ترین دارایی‌ها (این اپ) |
| --- | --- | --- |
| هدف | دارایی داخل محدوده ایمنی | رتبه‌بندی فاصله تا محل پیشنهادی |
| هندسه ورودی | نقطه حادثه / پلیگون | فقط نقطه محل پیشنهادی |
| منطق SQL | `INTERSECTS` | `ST_DWithin` + `ST_Distance` |
| خروجی | هم‌پوشانی | لیست مرتب‌شده بر اساس متر |

## کوئری

```sql
SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT 20;
```

## اجرا

```bash
cd d:\geo\presentations\nisoc-nearest-assets
npx serve .
```

- فارسی: `index.html`  
- English: `index.en.html`  

`config.js` را برای توکن/`mapId` تنظیم کنید.

## Course decks (English)

- `../NISOC-Course-Overview-EN.pptx` — goals, path, and outcomes  
- `../NISOC-SQL-PostgreSQL-EN.pptx` — SQL / PostgreSQL / PostGIS  
- `../NISOC-HTML-CSS-JS-EN.pptx` — HTML / CSS / JS + Geobox mini-apps  

Descriptions are on each slide for reading in class (no separate speaker-hint files).

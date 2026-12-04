# NISOC Asset Inquiry Mini Map

نقشه کوچک عملیاتی برای **شرکت ملی مناطق نفت‌خیز جنوب (NISOC)**  
استعلام مکانی دارایی‌های نفت و گاز با Geobox GL.

## داستان کاربری

کارشناس HSE پس از گزارش نشتی احتمالی:

1. نقطه حادثه را روی نقشه مشخص می‌کند  
2. شعاع ایمنی (مثلاً ۱۰۰۰ متر) را تنظیم می‌کند  
3. لایه‌های چاه / خط لوله / تأسیسات را انتخاب می‌کند  
4. استعلام `INTERSECTS` را اجرا می‌کند  
5. دارایی‌های در معرض خطر را روی نقشه می‌بیند و در صورت نیاز ذخیره می‌کند  

## صفحات

| فایل | زبان |
| --- | --- |
| `index.html` | فارسی RTL (پیش‌فرض) |
| `index.en.html` | English LTR |

## اجرا

```bash
cd d:\geo\presentations\nisoc-minimap
npx serve .
```

توکن و `mapId` را در `config.js` تنظیم کنید.

## Course decks (English)

| File | Topic |
| --- | --- |
| `../NISOC-Course-Overview-EN.pptx` | Goals, path, and outcomes |
| `../NISOC-SQL-PostgreSQL-EN.pptx` | SQL / PostgreSQL / PostGIS |
| `../NISOC-HTML-CSS-JS-EN.pptx` | HTML / CSS / JS + Geobox mini-apps |

Descriptions are written on each slide for reading in class (no separate speaker-hint files).

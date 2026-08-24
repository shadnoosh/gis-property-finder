# GIS Property Finder

اپلیکیشن جستجوی ملک مبتنی بر نقشه، با Django (GeoDjango + PostGIS) و Vue 3.

## ویژگی‌ها

- نمایش ملک‌ها روی نقشه‌ی تعاملی (Leaflet)
- جستجو بر اساس قیمت، نوع ملک، محدوده‌ی نقشه، یا شعاع دلخواه
- افزودن ملک با انتخاب موقعیت روی نقشه + آپلود گالری عکس
- احراز هویت JWT برای عملیات نوشتن
- کوئری‌های مکانی واقعی با PostGIS

## پیش‌نیازها

- Python 3.12+
- Node.js 20+
- PostgreSQL 18 + PostGIS
- Conda (برای GDAL/GEOS/PROJ)

## راه‌اندازی بک‌اند

\`\`\`bash
cd backend
conda activate gis_env
pip install -r requirements.txt
copy .env.example .env
REM مقادیر واقعی رو تو .env پر کنید
python manage.py migrate
python manage.py runserver
\`\`\`

## راه‌اندازی فرانت‌اند

\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`

## ساختار پروژه

\`\`\`
backend/    - پروژه‌ی Django (API، مدل‌ها، کوئری‌های مکانی)
frontend/   - پروژه‌ی Vue3 (نقشه، فرم‌ها، جستجو)
\`\`\`
# پروژه ابزارلند - فروشگاه آنلاین ابزار‌آلات

این پروژه یک وبسایت فروش ابزارآلات با استفاده از فریمورک Django است.

## ویژگی‌های پروژه

- ✅ سیستم مدیریت محصولات و دسته‌بندی‌ها
- ✅ سبد خرید کامل
- ✅ سیستم ثبت سفارش
- ✅ احراز هویت و پروفایل کاربری
- ✅ پنل مدیریت پیشرفته
- ✅ پشتیبانی از PostgreSQL و SQLite
- ✅ مدیریت فایل‌های رسانه (تصاویر محصولات)

## نصب و راه‌اندازی

### پیش‌نیازها
- Python 3.10+
- PostgreSQL (اختیاری - می‌توانید از SQLite استفاده کنید)

### مراحل نصب

1. کلون کردن پروژه:
```bash
git clone <repository-url>
cd abzarland
```

2. ایجاد و فعال‌سازی محیط مجازی:
```bash
python -m venv .venv
# در Windows:
.venv\\Scripts\\activate
# در Linux/Mac:
source .venv/bin/activate
```

3. نصب پکیج‌های مورد نیاز:
```bash
pip install -r requirements.txt
```

4. تنظیم فایل `.env`:
فایل `.env` در ریشه پروژه با محتوای زیر ایجاد کنید:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
# برای PostgreSQL:
# DATABASE_URL=postgres://username:password@localhost:5432/dbname
```

5. اجرای Migration‌ها:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. ایجاد کاربر مدیر (سوپریوزر):
```bash
python manage.py createsuperuser
```

7. اجرای سرور توسعه:
```bash
python manage.py runserver
```

اکنون می‌توانید به آدرس `http://127.0.0.1:8000` مراجعه کنید.

## ساختار پروژه

```
abzarland/
├── abzarland/          # تنظیمات اصلی پروژه
│   ├── settings.py     # تنظیمات Django
│   ├── urls.py         # URL های اصلی
│   └── wsgi.py
├── products/           # اپلیکیشن محصولات
│   ├── models.py       # مدل‌های Product و Category
│   ├── views.py        # View های لیست و جزئیات محصولات
│   ├── urls.py
│   └── admin.py
├── cart/              # اپلیکیشن سبد خرید
│   ├── models.py       # مدل‌های Cart و CartItem
│   ├── views.py        # عملیات سبد خرید
│   └── urls.py
├── orders/            # اپلیکیشن سفارشات
│   ├── models.py       # مدل‌های Order و OrderItem
│   ├── views.py        # مدیریت سفارشات
│   └── urls.py
├── accounts/          # اپلیکیشن کاربران
│   ├── models.py       # مدل CustomUser
│   ├── views.py        # ثبت‌نام و پروفایل
│   └── urls.py
└── static/            # فایل‌های استاتیک (CSS, JS, Images)
```

## URL های پروژه

- `/admin/` - پنل مدیریت Django
- `/products/` - لیست محصولات
- `/products/<id>/` - جزئیات محصول
- `/cart/` - سبد خرید
- `/cart/add/<product_id>/` - افزودن به سبد
- `/orders/` - لیست سفارشات
- `/orders/create/` - ثبت سفارش جدید
- `/accounts/register/` - ثبت‌نام
- `/accounts/login/` - ورود
- `/accounts/profile/` - پروفایل کاربری

## توسعه

### تغییرات در مدل‌ها
بعد از هر تغییر در مدل‌ها، حتما دستورات زیر را اجرا کنید:
```bash
python manage.py makemigrations
python manage.py migrate
```

### جمع‌آوری فایل‌های استاتیک
برای محیط production:
```bash
python manage.py collectstatic
```

## تکنولوژی‌های استفاده شده

- Django 5.2.9
- PostgreSQL/SQLite
- django-environ (مدیریت متغیرهای محیطی)
- Pillow (پردازش تصاویر)
- WhiteNoise (سرو فایل‌های استاتیک)

## لایسنس

این پروژه تحت لایسنس MIT منتشر شده است.

# راهنمای نصب و راه‌اندازی سریع ابزارلند

## مراحل سریع نصب

### 1. فعال‌سازی محیط مجازی
```bash
# در Windows PowerShell:
.venv\Scripts\activate

# در Windows CMD:
.venv\Scripts\activate.bat

# در Linux/Mac:
source .venv/bin/activate
```

### 2. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### 3. اجرای Migration‌ها
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. ایجاد سوپریوزر
```bash
python manage.py createsuperuser
```

مشخصات پیشنهادی:
- نام کاربری: admin
- ایمیل: admin@abzarland.ir
- رمز عبور: (رمز دلخواه)

### 5. ایجاد داده‌های تستی (اختیاری)
```bash
python manage.py create_sample_data
```

این دستور 4 دسته‌بندی و 8 محصول نمونه ایجاد می‌کند.

### 6. اجرای سرور
```bash
python manage.py runserver
```

سایت در آدرس http://127.0.0.1:8000 در دسترس خواهد بود.

## دسترسی به پنل مدیریت

پس از اجرای سرور، به آدرس زیر بروید:
```
http://127.0.0.1:8000/admin/
```

با نام کاربری و رمز عبور سوپریوزری که ایجاد کردید وارد شوید.

## ساختار URL‌های پروژه

| آدرس | توضیحات |
|------|---------|
| `/` | صفحه اصلی (Redirect به محصولات) |
| `/admin/` | پنل مدیریت Django |
| `/products/` | لیست تمام محصولات |
| `/products/1/` | جزئیات محصول با ID=1 |
| `/cart/` | سبد خرید |
| `/cart/add/1/` | افزودن محصول با ID=1 به سبد |
| `/accounts/register/` | ثبت‌نام کاربر جدید |
| `/accounts/login/` | ورود به سیستم |
| `/accounts/logout/` | خروج از سیستم |
| `/accounts/profile/` | پروفایل کاربر |
| `/orders/` | لیست سفارشات |
| `/orders/create/` | ثبت سفارش جدید از سبد خرید |
| `/orders/1/` | جزئیات سفارش با ID=1 |

## نکات مهم

### تغییر پایگاه داده به PostgreSQL
اگر می‌خواهید از PostgreSQL استفاده کنید، فایل `.env` را ویرایش کنید:

```env
DATABASE_URL=postgres://username:password@localhost:5432/abzarland
```

### جمع‌آوری فایل‌های استاتیک
برای محیط production:
```bash
python manage.py collectstatic --no-input
```

### مشاهده لاگ‌ها
تمام لاگ‌های سیستم در کنسول نمایش داده می‌شوند.

### تنظیمات امنیتی
برای محیط production:
1. `DEBUG=False` را در فایل `.env` تنظیم کنید
2. یک `SECRET_KEY` قوی تولید کنید
3. `ALLOWED_HOSTS` را به درستی تنظیم کنید

## رفع مشکلات رایج

### خطای "No module named 'PIL'"
```bash
pip install Pillow
```

### خطای "psycopg2 not found"
```bash
pip install psycopg2-binary
```

### خطای Migration
```bash
python manage.py migrate --run-syncdb
```

## دستورات مفید

```bash
# مشاهده لیست تمام دستورات مدیریتی
python manage.py help

# ایجاد یک اپلیکیشن جدید
python manage.py startapp app_name

# باز کردن shell Django
python manage.py shell

# پاک کردن تمام session‌ها
python manage.py clearsessions

# تست پروژه
python manage.py test

# بررسی مشکلات پروژه
python manage.py check
```

## پشتیبانی

برای گزارش مشکلات یا پیشنهادات، لطفاً یک Issue ایجاد کنید.

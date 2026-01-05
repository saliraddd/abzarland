from django.core.management.base import BaseCommand
from products.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'ایجاد داده‌های تستی برای محصولات'

    def handle(self, *args, **kwargs):
        self.stdout.write('در حال ایجاد دسته‌بندی‌ها...')
        
        # ایجاد دسته‌بندی‌ها
        categories_data = [
            {'name': 'ابزار دستی', 'slug': 'hand-tools'},
            {'name': 'ابزار برقی', 'slug': 'power-tools'},
            {'name': 'ابزار اندازه‌گیری', 'slug': 'measuring-tools'},
            {'name': 'لوازم ایمنی', 'slug': 'safety-equipment'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name']}
            )
            categories[cat_data['slug']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ دسته‌بندی "{category.name}" ایجاد شد'))
        
        self.stdout.write('\\nدر حال ایجاد محصولات...')
        
        # ایجاد محصولات نمونه
        products_data = [
            {
                'name': 'انبردست 10 پارچه',
                'description': 'مجموعه انبردست 10 پارچه با کیفیت بالا و بدنه فولادی',
                'price': Decimal('350000'),
                'stock': 25,
                'category': 'hand-tools',
            },
            {
                'name': 'دریل برقی 650 وات',
                'description': 'دریل برقی قدرتمند با قابلیت تنظیم سرعت',
                'price': Decimal('1250000'),
                'stock': 15,
                'category': 'power-tools',
            },
            {
                'name': 'متر لیزری دیجیتال',
                'description': 'متر لیزری با دقت بالا و برد 40 متر',
                'price': Decimal('780000'),
                'stock': 30,
                'category': 'measuring-tools',
            },
            {
                'name': 'عینک ایمنی',
                'description': 'عینک ایمنی ضد ضربه با استاندارد بین‌المللی',
                'price': Decimal('85000'),
                'stock': 50,
                'category': 'safety-equipment',
            },
            {
                'name': 'پیچ گوشتی 6 پارچه',
                'description': 'ست پیچ گوشتی 6 پارچه با سر مغناطیسی',
                'price': Decimal('180000'),
                'stock': 40,
                'category': 'hand-tools',
            },
            {
                'name': 'فرز انگشتی',
                'description': 'فرز انگشتی 750 وات با تنظیم سرعت متغیر',
                'price': Decimal('2100000'),
                'stock': 10,
                'category': 'power-tools',
            },
            {
                'name': 'تراز لیزری',
                'description': 'تراز لیزری سه خطه با پایه سه پایه',
                'price': Decimal('950000'),
                'stock': 20,
                'category': 'measuring-tools',
            },
            {
                'name': 'دستکش کار ضد برش',
                'description': 'دستکش کار ضد برش سطح 5 با روکش لاستیکی',
                'price': Decimal('120000'),
                'stock': 60,
                'category': 'safety-equipment',
            },
        ]
        
        for prod_data in products_data:
            category = categories[prod_data.pop('category')]
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={**prod_data, 'category': category}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ محصول "{product.name}" ایجاد شد'))
        
        self.stdout.write(self.style.SUCCESS('\\n✅ داده‌های تستی با موفقیت ایجاد شدند!'))
        self.stdout.write(f'   - {Category.objects.count()} دسته‌بندی')
        self.stdout.write(f'   - {Product.objects.count()} محصول')

import csv
from django.core.management.base import BaseCommand
from accounts.models import Product, Category, Supplier, Manufacturer


class Command(BaseCommand):
    help = 'Импорт товаров из CSV'

    def handle(self, *args, **kwargs):

        with open('Tovar.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            for row in reader:

                category, _ = Category.objects.get_or_create(
                    name=row['Категория товара']
                )

                supplier, _ = Supplier.objects.get_or_create(
                    name=row['Поставщик']
                )

                manufacturer, _ = Manufacturer.objects.get_or_create(
                    name=row['Производитель']
                )

                photo = row['Фото']
                if not photo or photo.strip() == '':
                    photo = '12.jpg' 

                Product.objects.update_or_create(
                    article=row['Артикул'],
                    defaults={
                        'name': row['Наименование товара'],
                        'unit': row['Единица измерения'],
                        'price': float(row['Цена']),
                        'supplier': supplier,
                        'manufacturer': manufacturer,
                        'category': category,
                        'discount': int(row['Действующая скидка']),
                        'stock': int(row['Кол-во на складе']),
                        'description': row['Описание товара'],
                        'image': f"products/{photo}" 
                    }
                )

        self.stdout.write(self.style.SUCCESS('Импорт завершён успешно!'))
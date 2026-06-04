import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from sales.models import Product, Region, SaleRecord


class Command(BaseCommand):
    help = 'Import sample sales data'

    def handle(self, *args, **options):
        self.stdout.write('Importing sample data...')

        products_data = [
            ('西红柿', '蔬菜', '公斤', 4.5, 8.5),
            ('黄瓜', '蔬菜', '公斤', 3.0, 7.0),
            ('白菜', '蔬菜', '公斤', 1.5, 4.0),
            ('萝卜', '蔬菜', '公斤', 2.0, 5.0),
            ('土豆', '蔬菜', '公斤', 2.5, 6.0),
            ('苹果', '水果', '公斤', 6.0, 15.0),
            ('香蕉', '水果', '公斤', 4.0, 10.0),
            ('橙子', '水果', '公斤', 5.0, 12.0),
            ('葡萄', '水果', '公斤', 10.0, 25.0),
            ('西瓜', '水果', '公斤', 2.0, 6.0),
            ('水稻', '粮食', '吨', 2800, 3500),
            ('小麦', '粮食', '吨', 2500, 3200),
            ('玉米', '粮食', '吨', 2200, 2800),
            ('大豆', '粮食', '吨', 4000, 5500),
            ('猪肉', '畜牧', '公斤', 20.0, 35.0),
            ('牛肉', '畜牧', '公斤', 60.0, 90.0),
            ('鸡肉', '畜牧', '公斤', 12.0, 20.0),
            ('鸡蛋', '畜牧', '公斤', 8.0, 14.0),
            ('草鱼', '水产', '公斤', 15.0, 25.0),
            ('鲤鱼', '水产', '公斤', 12.0, 20.0),
        ]

        regions_data = [
            ('北京市', '北京'),
            ('上海市', '上海'),
            ('广州市', '广东'),
            ('深圳市', '广东'),
            ('杭州市', '浙江'),
            ('南京市', '江苏'),
            ('成都市', '四川'),
            ('武汉市', '湖北'),
            ('西安市', '陕西'),
            ('郑州市', '河南'),
        ]

        customer_types = ['批发', '零售', '团购', '电商']

        products = []
        for name, category, unit, min_price, max_price in products_data:
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={'category': category, 'unit': unit}
            )
            products.append((product, min_price, max_price))
            if created:
                self.stdout.write(f'Created product: {name}')

        regions = []
        for name, province in regions_data:
            region, created = Region.objects.get_or_create(
                name=name,
                defaults={'province': province}
            )
            regions.append(region)
            if created:
                self.stdout.write(f'Created region: {name}')

        start_date = date(2023, 1, 1)
        end_date = date(2024, 12, 31)

        if SaleRecord.objects.exists():
            self.stdout.write('Sale records already exist. Skipping generation.')
        else:
            self.stdout.write('Generating sale records...')
            sale_records = []
            current_date = start_date
            while current_date <= end_date:
                for product, min_price, max_price in products:
                    if random.random() < 0.6:
                        region = random.choice(regions)
                        if product.category == '粮食':
                            quantity = random.uniform(5, 50)
                        else:
                            quantity = random.uniform(50, 500)

                        unit_price = random.uniform(min_price, max_price)
                        customer_type = random.choice(customer_types)

                        quantity_rounded = round(quantity, 2)
                        unit_price_rounded = round(unit_price, 2)
                        total_amount = round(quantity_rounded * unit_price_rounded, 2)
                        
                        sale_records.append(SaleRecord(
                            product=product,
                            region=region,
                            sale_date=current_date,
                            quantity=quantity_rounded,
                            unit_price=unit_price_rounded,
                            total_amount=total_amount,
                            customer_type=customer_type
                        ))

                if len(sale_records) >= 1000:
                    SaleRecord.objects.bulk_create(sale_records)
                    self.stdout.write(f'Created {len(sale_records)} records...')
                    sale_records = []

                current_date += timedelta(days=1)

            if sale_records:
                SaleRecord.objects.bulk_create(sale_records)
                self.stdout.write(f'Created {len(sale_records)} records...')

        self.stdout.write(self.style.SUCCESS('Sample data imported successfully!'))

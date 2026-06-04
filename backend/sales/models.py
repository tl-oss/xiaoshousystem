from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('蔬菜', '蔬菜'),
        ('水果', '水果'),
        ('粮食', '粮食'),
        ('畜牧', '畜牧'),
        ('水产', '水产'),
        ('其他', '其他'),
    ]

    name = models.CharField(max_length=100, verbose_name='产品名称')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='产品类别')
    unit = models.CharField(max_length=20, verbose_name='计量单位')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '农产品'
        verbose_name_plural = '农产品'

    def __str__(self):
        return self.name


class Region(models.Model):
    name = models.CharField(max_length=100, verbose_name='地区名称')
    province = models.CharField(max_length=50, verbose_name='省份')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '销售地区'
        verbose_name_plural = '销售地区'

    def __str__(self):
        return self.name


class SaleRecord(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='产品')
    region = models.ForeignKey(Region, on_delete=models.CASCADE, verbose_name='销售地区')
    sale_date = models.DateField(verbose_name='销售日期')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='销售数量')
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='单价')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='销售总额')
    customer_type = models.CharField(max_length=50, verbose_name='客户类型', default='批发')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '销售记录'
        verbose_name_plural = '销售记录'

    def __str__(self):
        return f'{self.product.name} - {self.sale_date}'

    def save(self, *args, **kwargs):
        self.total_amount = self.quantity * self.unit_price
        super().save(*args, **kwargs)

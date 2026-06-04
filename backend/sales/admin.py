from django.contrib import admin
from .models import Product, Region, SaleRecord


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'unit', 'created_at')
    list_filter = ('category',)
    search_fields = ('name',)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'province', 'created_at')
    list_filter = ('province',)
    search_fields = ('name',)


@admin.register(SaleRecord)
class SaleRecordAdmin(admin.ModelAdmin):
    list_display = ('product', 'region', 'sale_date', 'quantity', 'unit_price', 'total_amount', 'customer_type')
    list_filter = ('sale_date', 'product', 'region', 'customer_type')
    search_fields = ('product__name', 'region__name')

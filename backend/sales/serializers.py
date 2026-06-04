from rest_framework import serializers
from .models import Product, Region, SaleRecord


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = '__all__'


class SaleRecordSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    region_name = serializers.CharField(source='region.name', read_only=True)
    category = serializers.CharField(source='product.category', read_only=True)

    class Meta:
        model = SaleRecord
        fields = '__all__'

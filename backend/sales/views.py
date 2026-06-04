from datetime import datetime, date as date_type
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth, TruncDate
from .models import Product, Region, SaleRecord
from .serializers import ProductSerializer, RegionSerializer, SaleRecordSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer


class SaleRecordViewSet(viewsets.ModelViewSet):
    queryset = SaleRecord.objects.all()
    serializer_class = SaleRecordSerializer


@api_view(['GET'])
def overview_stats(request):
    total_sales = SaleRecord.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    total_quantity = SaleRecord.objects.aggregate(total=Sum('quantity'))['total'] or 0
    total_products = Product.objects.count()
    total_regions = Region.objects.count()
    total_records = SaleRecord.objects.count()

    return Response({
        'total_sales': float(total_sales),
        'total_quantity': float(total_quantity),
        'total_products': total_products,
        'total_regions': total_regions,
        'total_records': total_records,
    })


@api_view(['GET'])
def sales_by_product(request):
    sales_data = SaleRecord.objects.values('product__name', 'product__category') \
        .annotate(total_amount=Sum('total_amount'), total_quantity=Sum('quantity')) \
        .order_by('-total_amount')

    return Response(list(sales_data))


@api_view(['GET'])
def sales_by_category(request):
    sales_data = SaleRecord.objects.values('product__category') \
        .annotate(total_amount=Sum('total_amount'), total_quantity=Sum('quantity')) \
        .order_by('-total_amount')

    return Response(list(sales_data))


@api_view(['GET'])
def sales_by_region(request):
    sales_data = SaleRecord.objects.values('region__name', 'region__province') \
        .annotate(total_amount=Sum('total_amount'), total_quantity=Sum('quantity')) \
        .order_by('-total_amount')

    return Response(list(sales_data))


@api_view(['GET'])
def sales_by_month(request):
    sales_data = SaleRecord.objects.annotate(month=TruncMonth('sale_date')) \
        .values('month') \
        .annotate(total_amount=Sum('total_amount'), total_quantity=Sum('quantity')) \
        .order_by('month')

    result = []
    for item in sales_data:
        result.append({
            'month': item['month'].strftime('%Y-%m'),
            'total_amount': float(item['total_amount']),
            'total_quantity': float(item['total_quantity'])
        })

    return Response(result)


@api_view(['GET'])
def sales_by_date(request):
    sales_data = SaleRecord.objects.annotate(date=TruncDate('sale_date')) \
        .values('date') \
        .annotate(total_amount=Sum('total_amount')) \
        .order_by('date')

    result = []
    for item in sales_data:
        result.append({
            'date': item['date'].strftime('%Y-%m-%d'),
            'total_amount': float(item['total_amount'])
        })

    return Response(result)


@api_view(['GET'])
def top_products(request):
    top = request.GET.get('top', 10)
    sales_data = SaleRecord.objects.values('product__name') \
        .annotate(total_amount=Sum('total_amount')) \
        .order_by('-total_amount')[:int(top)]

    return Response(list(sales_data))


@api_view(['GET'])
def report_data(request):
    total_sales = SaleRecord.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    total_quantity = SaleRecord.objects.aggregate(total=Sum('quantity'))['total'] or 0

    by_category = list(SaleRecord.objects.values('product__category')
                       .annotate(total=Sum('total_amount'))
                       .order_by('-total'))

    by_region = list(SaleRecord.objects.values('region__name')
                     .annotate(total=Sum('total_amount'))
                     .order_by('-total')[:10])

    by_month = []
    monthly_data = SaleRecord.objects.annotate(month=TruncMonth('sale_date')) \
        .values('month') \
        .annotate(total=Sum('total_amount')) \
        .order_by('month')

    for item in monthly_data:
        by_month.append({
            'month': item['month'].strftime('%Y-%m'),
            'total': float(item['total'])
        })

    return Response({
        'total_sales': float(total_sales),
        'total_quantity': float(total_quantity),
        'by_category': by_category,
        'by_region': by_region,
        'by_month': by_month,
    })


@api_view(['POST'])
def import_sales_data(request):
    try:
        data = request.data.get('data', [])
        count = 0

        for item in data:
            product_name = item.get('product_name', '').strip()
            category = item.get('category', '其他').strip()
            region_name = item.get('region_name', '').strip()
            province = item.get('province', '未知').strip()
            sale_date_raw = item.get('sale_date', '')
            quantity = item.get('quantity', 0)
            unit_price = item.get('unit_price', 0)
            customer_type = item.get('customer_type', '批发')

            if not product_name:
                return Response({'success': False, 'error': '产品名称不能为空'}, status=status.HTTP_400_BAD_REQUEST)
            if not region_name:
                return Response({'success': False, 'error': '销售地区不能为空'}, status=status.HTTP_400_BAD_REQUEST)

            if isinstance(sale_date_raw, str):
                sale_date_raw = sale_date_raw.strip()
                for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%Y年%m月%d日'):
                    try:
                        sale_date = datetime.strptime(sale_date_raw, fmt).date()
                        break
                    except ValueError:
                        continue
                else:
                    return Response({'success': False, 'error': f'日期格式错误: {sale_date_raw}，请使用 YYYY-MM-DD 格式'}, status=status.HTTP_400_BAD_REQUEST)
            elif isinstance(sale_date_raw, date_type):
                sale_date = sale_date_raw
            else:
                return Response({'success': False, 'error': f'日期格式错误: {sale_date_raw}'}, status=status.HTTP_400_BAD_REQUEST)

            quantity = float(quantity) if quantity else 0
            unit_price = float(unit_price) if unit_price else 0

            if quantity <= 0:
                return Response({'success': False, 'error': '销售数量必须大于0'}, status=status.HTTP_400_BAD_REQUEST)
            if unit_price <= 0:
                return Response({'success': False, 'error': '单价必须大于0'}, status=status.HTTP_400_BAD_REQUEST)

            product, _ = Product.objects.get_or_create(
                name=product_name,
                defaults={'category': category, 'unit': '公斤'}
            )

            region, _ = Region.objects.get_or_create(
                name=region_name,
                defaults={'province': province}
            )

            SaleRecord.objects.create(
                product=product,
                region=region,
                sale_date=sale_date,
                quantity=quantity,
                unit_price=unit_price,
                customer_type=customer_type
            )
            count += 1

        return Response({'success': True, 'imported_count': count})
    except Exception as e:
        return Response({'success': False, 'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

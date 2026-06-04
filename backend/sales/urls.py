from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet)
router.register(r'regions', views.RegionViewSet)
router.register(r'sales', views.SaleRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('overview/', views.overview_stats, name='overview-stats'),
    path('sales-by-product/', views.sales_by_product, name='sales-by-product'),
    path('sales-by-category/', views.sales_by_category, name='sales-by-category'),
    path('sales-by-region/', views.sales_by_region, name='sales-by-region'),
    path('sales-by-month/', views.sales_by_month, name='sales-by-month'),
    path('sales-by-date/', views.sales_by_date, name='sales-by-date'),
    path('top-products/', views.top_products, name='top-products'),
    path('report-data/', views.report_data, name='report-data'),
    path('import-data/', views.import_sales_data, name='import-data'),
]

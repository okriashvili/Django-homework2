from django.urls import path
from catalog.views import home, category_product, product_detail, discounted_items

urlpatterns = [
    path('', home, name='index'),
    path('category/<int:category_id>/', category_product, name='category_products'),
    path('product/<int:product_id>/', product_detail, name='products_detail'),

    path('discounted_items', discounted_items, name='discounted_items'),

]




from django.urls import path
from catalog.views import home, category_product, product_detail, discounted_items

app_name = 'catalog'

urlpatterns = [
    path('', home, name='index'),
    path('category/<int:category_id>/', category_product, name='category_product'),
    path('product/<int:product_id>/', product_detail, name='product_detail'),
    path('discounted_items/', discounted_items, name='discounted_item'),

]




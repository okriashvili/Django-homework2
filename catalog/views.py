from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from catalog.models import Category, Product


# მთავარი გვერდი
def home(request):
    all_category = Category.objects.all()
    quantity = Product.objects.count()
    return render(request, 'index.html', {'all_category': all_category , 'quantity': quantity})


# კატეგორიაში არსებული მონაცემების გვერდი
def category_product(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = category.products.all()
    return render(request, 'product.html', {'category': category, 'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})


# ფასდაკლებული პროდუქცია
def discounted_items(request):
    discounted_items = Product.objects.filter(discount=True)
    return render(request, 'discounted_item.html', {'discounted_items': discounted_items})



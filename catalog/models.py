from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Logical: Unique category name
    description = models.TextField(blank=True)  # Optional description
    created_at = models.DateTimeField(auto_now_add=True)  # Logical: Timestamp
    def __str__(self):
        return self.name

    def product_count(self):
        return self.products.count()


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2,)  # Logical: Positive price
    quantity = models.PositiveIntegerField(default=0)  # Logical: Non-negative stock
    description = models.TextField(null=True, blank=True)
    discount = models.BooleanField(default=False)  # True if on discount, False otherwise
    created_at = models.DateTimeField(auto_now_add=True)  # Logical: Timestamp
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')  # ForeignKey to Category

    def __str__(self):
        return self.name



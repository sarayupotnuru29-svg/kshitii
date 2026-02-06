from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(
        max_length=100,
        default="🍎"   # default icon (can be anything)
    )

    def __str__(self):
        return self.name



class Product(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)  # matches frontend string
    price_per_kg = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    price_per_unit = models.CharField(
        max_length=50, null=True, blank=True
    )
    image = models.ImageField(upload_to="products/")
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

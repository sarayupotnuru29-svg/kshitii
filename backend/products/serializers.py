from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "icon"]


class ProductSerializer(serializers.ModelSerializer):
    pricePerKg = serializers.DecimalField(
        source="price_per_kg",
        max_digits=10,
        decimal_places=2,
        allow_null=True
    )
    pricePerUnit = serializers.CharField(
        source="price_per_unit",
        allow_null=True,
        required=False
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "category",
            "pricePerKg",
            "pricePerUnit",
            "image",
            "description",
        ]

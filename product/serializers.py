from unicodedata import category

from rest_framework import  serializers
from .models import Category, Product, Review


class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'products_count']

    def get_products_count(self, category):
        return category.products.count()


class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title', 'price', 'category']


class ReviewDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'text', 'product', 'stars']


class ProductReviewSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True)
    rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'title', 'reviews', 'rating']

    def get_rating(self, product):
        reviews = product.reviews.all()
        if len(reviews) == 0:
            return None

        total = 0
        for review in reviews:
            total += review.stars

        return round(total / len(reviews), 1)


class CategoryValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["name"]

    def validate_name(self, category):
        value = category.strip()
        if not value:
            raise serializers.ValidationError("Поле не может быть пустым ")
        return value



class ProductValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["title", "description", "price", "category"]




    def validate_price(self, price):
        if price <= 0:
            raise serializers.ValidationError("Цена должна быть больше нуля")
        return price




class ReviewValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["text", "stars", "product"]







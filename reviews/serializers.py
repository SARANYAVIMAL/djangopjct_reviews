from rest_framework import serializers
from .models import Product, Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'product', 'rating', 'text']


class ProductSerializer(serializers.ModelSerializer):
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'average_rating']

    def get_average_rating(self, obj):
        reviews = obj.reviews.all()

        if reviews.exists():
            total = sum(review.rating for review in reviews)
            return round(total / reviews.count(), 2)

        return 0
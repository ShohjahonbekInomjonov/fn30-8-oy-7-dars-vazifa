from rest_framework import serializers
from .models import (User, Restaurant, Customer, Delivery, Dish, Driver, Menu, Order, Payment, Review,
                     Like, Comment)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"
        read_only_fields = ['id']


class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = "__all__"


class MenuSerializer(serializers.ModelSerializer):
    dishes = DishSerializer(many=True, read_only=True)
    restaurant_id = serializers.PrimaryKeyRelatedField(
        queryset=Restaurant.objects.all(),
        source="restaurant",
        required=True
    )

    class Meta:
        model = Menu
        fields = "__all__"
        # depth = 2


class RestaurantSerializer(serializers.ModelSerializer):
    likes = serializers.SerializerMethodField()
    dislikes = serializers.SerializerMethodField()
    comments = serializers.SerializerMethodField()

    menus = MenuSerializer(many=True, read_only=True)

    class Meta:
        model = Restaurant
        fields = "__all__"
        read_only_fields = ['id']
        depth = 2
    
    def get_likes(self, instance):
        return instance.likes.filter(like=True).count()
    
    def get_dislikes(self, instance):
        return instance.likes.filter(like=False).count()
    
    def get_comments(self, instance):
        return instance.comments.all().count()


class CustomerSerializer(serializers.ModelSerializer):
    fullname = serializers.SerializerMethodField()

    class Meta:
        model = Customer
        fields = "__all__"
        read_only_fields = ['id']

    def get_fullname(self, obj: Customer):
        return f"{obj.firstname} {obj.lastname}"


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"
        read_only_fields = ['id']


class OrderSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset = Customer.objects.all(),
        source = "customer",
        write_only=True
    )

    dish = DishSerializer(read_only=True)
    dish_id = serializers.PrimaryKeyRelatedField(
        queryset = Dish.objects.all(),
        source = "dish",
        write_only=True
    )

    payment = PaymentSerializer(read_only=True)
    payment_id = serializers.PrimaryKeyRelatedField(
        queryset = Payment.objects.all(),
        source = "payment",
        write_only=True
    )

    class Meta:
        model = Order
        fields = "__all__"
        read_only_fields = ['id']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
        read_only_fields = ['id']


class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = "__all__"
        read_only_fields = ['id']


class DeliverySerializer(serializers.ModelSerializer):
    duration = serializers.SerializerMethodField()
    
    class Meta:
        model = Delivery
        fields = "__all__"
        read_only_fields = ['id']

    def get_duration(self, obj: Delivery):
        return (obj.estimated_delivery_time - obj.created_at).total_seconds() / 60
    

class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = "__all__"
        read_only_fields = ['id']


class CommentSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = "__all__"
        read_only_fields = ['id']

    def get_replies(self, obj):
        replies = obj.replies.all()
        return CommentSerializer(replies, many=True).data
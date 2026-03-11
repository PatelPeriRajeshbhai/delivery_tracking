from rest_framework import serializers
from .models import Customer, DeliveryPerson, Order, TrackingHistory


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


class DeliveryPersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryPerson
        fields = '__all__'


class TrackingHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = TrackingHistory
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    tracking_history = TrackingHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = '__all__'
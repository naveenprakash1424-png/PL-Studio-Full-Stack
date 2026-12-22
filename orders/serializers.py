from rest_framework import serializers

from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ['product_name', 'unit_price', 'quantity', 'subtotal']


class OrderPaymentMethodSerializer(serializers.Serializer):
    payment_method = serializers.ChoiceField(
        choices=Order.PAYMENT_METHOD_CHOICES,
        required=False,
        default=Order.PAYMENT_METHOD_COD,
    )


class OrderDetailSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'order_number',
            'customer_name',
            'customer_email',
            'customer_phone',
            'shipping_address',
            'payment_method',
            'status',
            'total',
            'created_at',
            'items',
        ]

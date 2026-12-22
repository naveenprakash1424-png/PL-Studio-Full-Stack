from decimal import Decimal

from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import DecimalField, OuterRef, Subquery, Value
from django.db.models.functions import Coalesce

from .models import Category, ContactMessage, NewsletterSubscriber, Product, TagDiscount
from .serializers import (
    CategorySerializer,
    ContactMessageSerializer,
    NewsletterSubscriberSerializer,
    ProductSerializer,
)

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(active=True)
    serializer_class = ProductSerializer

    def get_queryset(self):
        discount = TagDiscount.objects.filter(tag__iexact=OuterRef('tag')).values('percentage')[:1]
        queryset = super().get_queryset().annotate(
            discount=Coalesce(
                Subquery(discount, output_field=DecimalField(max_digits=5, decimal_places=2)),
                Value(Decimal('0.00'), output_field=DecimalField(max_digits=5, decimal_places=2)),
            )
        )
        category = self.request.query_params.get('category')
        search = self.request.query_params.get('search')
        if category:
            queryset = queryset.filter(category__slug=category)
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


@api_view(['POST'])
def subscribe_newsletter(request):
    serializer = NewsletterSubscriberSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'detail': 'Subscribed successfully.'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def submit_contact(request):
    serializer = ContactMessageSerializer(data=request.data)
    if serializer.is_valid():
        ContactMessage.objects.create(**serializer.validated_data)
        return Response({'detail': 'Message received.'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import OrderViewSet, place_order, update_order_status


router = DefaultRouter()
router.register('orders', OrderViewSet, basename='order')

urlpatterns = [
    path('orders/place/', place_order),
    path('orders/<str:order_number>/status/', update_order_status),
    path('', include(router.urls)),
]

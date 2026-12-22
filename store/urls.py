from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    ProductViewSet,
    submit_contact,
    subscribe_newsletter,
)


router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('products', ProductViewSet)

urlpatterns = [
    path('newsletter/', subscribe_newsletter),
    path('contact/', submit_contact),
    path('', include(router.urls)),
]

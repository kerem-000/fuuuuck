from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BrandViewSet, MaterialViewSet, ItemViewSet

router = DefaultRouter()
router.register(r'brands', BrandViewSet, basename='brands')
router.register(r'materials', MaterialViewSet, basename='materials')
router.register(r'items', ItemViewSet, basename='items')

urlpatterns = [
    path('', include(router.urls)),
]
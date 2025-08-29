from rest_framework import viewsets
from .models import Brand, Material, Item
from .serializers import BrandSerializer, MaterialSerializer, ItemSerializer

class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

class MaterialViewSet(viewsets.ModelViewSet):
    serializer_class = MaterialSerializer

    def get_queryset(self):
        queryset = Material.objects.all()
        # Добавляем фильтр по ID бренда
        brand_id = self.request.query_params.get('brand_id', None)
        if brand_id is not None:
            queryset = queryset.filter(brand_id=brand_id)
        
        # Добавляем фильтр по имени материала
        name = self.request.query_params.get('name', None)
        if name is not None:
            queryset = queryset.filter(name__icontains=name)
            
        return queryset.order_by('name')

class ItemViewSet(viewsets.ModelViewSet):
    serializer_class = ItemSerializer

    def get_queryset(self):
        queryset = Item.objects.all()
        material_id = self.request.query_params.get('material_id', None)
        if material_id is not None:
            queryset = queryset.filter(material_id=material_id)
        return queryset.order_by('name')
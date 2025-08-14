from rest_framework import generics
from .models import Item
from .serializers import ItemSerializer

# For listing and creating items
class ItemListCreate(generics.ListCreateAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

# For retrieving, updating, deleting a single item
class ItemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

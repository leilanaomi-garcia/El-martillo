from django.urls import path
from .views import (
    ProductoListView, 
    ProductoCreateView, 
    ProductoUpdateView, 
    ProductoDeleteView
)

urlpatterns = [
    path('', ProductoListView.as_view(), name='lista_productos'),
    path('inventario/nuevo/', ProductoCreateView.as_view(), name='crear_producto'),
    path('inventario/editar/<int:pk>/', ProductoUpdateView.as_view(), name='editar_producto'),
    path('inventario/eliminar/<int:pk>/', ProductoDeleteView.as_view(), name='eliminar_producto'),
]
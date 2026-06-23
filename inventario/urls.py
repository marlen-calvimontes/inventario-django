from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [

    path('', views.lista_productos, name='lista_productos'),
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('proveedores/', views.lista_proveedores, name='lista_proveedores'),


    path('categoria/nueva/', views.crear_categoria, name='crear_categoria'),
    path('proveedor/nuevo/', views.crear_proveedor, name='crear_proveedor'),
    path('producto/nuevo/', views.crear_producto, name='crear_producto'),


    path('categoria/editar/<int:pk>/', views.editar_categoria, name='editar_categoria'),
    path('proveedor/editar/<int:pk>/', views.editar_proveedor, name='editar_proveedor'),
    path('producto/editar/<int:pk>/', views.editar_producto, name='editar_producto'),


    path('categoria/eliminar/<int:pk>/', views.eliminar_categoria, name='eliminar_categoria'),
    path('proveedor/eliminar/<int:pk>/', views.eliminar_proveedor, name='eliminar_proveedor'),
    path('producto/eliminar/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),
]
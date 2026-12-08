from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('agregar/', views.agregar_juguete, name='agregar_juguete'),
    path('editar/<int:id>/', views.editar_juguete, name='editar_juguete'),
    path('eliminar/<int:id>/', views.eliminar_juguete, name='eliminar_juguete'),
]
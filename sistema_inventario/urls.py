from django.urls import path
from .views import listar_crear_departamentos, obtener_departamento, editar_apartamento, eliminar_departamento, eliminar_objeto

urlpatterns = [
    path('', listar_crear_departamentos, name='index'),
    path('departamento/<int:pk>', obtener_departamento, name="departamento"),
    path('departamento/editar/<int:pk>', editar_apartamento, name="editar_departamento"),
    path('departamento/eliminar/<int:pk>', eliminar_departamento, name="eliminar_departamento"),
    path('departamento/objeto/<int:pk>', eliminar_objeto, name="eliminar_objeto")
]
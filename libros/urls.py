from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('libro/<int:libro_id>/', views.detalle_libro, name='detalle_libro'),
    path('buscar/', views.buscar, name='buscar'),
    path('categorias/', views.lista_categorias, name='categorias'),
    path('autores/', views.lista_autores, name='autores'),
    path('perfil/', views.perfil, name='perfil'),
    path('favorito/<int:libro_id>/', views.agregar_favorito, name='agregar_favorito'),
    path('admin-panel/', views.panel_administracion, name='admin_panel'),
    path('eliminar-libro/<int:libro_id>/', views.eliminar_libro, name='eliminar_libro'),
    path('eliminar-autor/<int:autor_id>/', views.eliminar_autor, name='eliminar_autor'),
    path('eliminar-categoria/<int:categoria_id>/', views.eliminar_categoria, name='eliminar_categoria'),
]
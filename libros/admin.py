from django.contrib import admin
from .models import Libro, Autor, Categoria, Resena, PerfilUsuario

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'categoria', 'rating', 'fecha_publicacion']
    list_filter = ['categoria', 'rating', 'fecha_publicacion']
    search_fields = ['titulo', 'autor__nombre', 'descripcion']
    readonly_fields = ['fecha_agregado']

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'nacionalidad']
    search_fields = ['nombre']

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']

@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    list_display = ['libro', 'usuario', 'rating', 'fecha_creacion']
    list_filter = ['rating', 'fecha_creacion']
    readonly_fields = ['fecha_creacion']

@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'fecha_nacimiento']
    search_fields = ['usuario__username']
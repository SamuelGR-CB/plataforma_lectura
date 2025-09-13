from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Libro, Autor, Categoria

def index(request):
    libros = Libro.objects.all()
    categorias = Categoria.objects.all()
    autores = Autor.objects.all()[:6]
    
    categoria_filtro = request.GET.get('categoria', '')
    rating_filtro = request.GET.get('rating', '')
    orden = request.GET.get('orden', 'titulo')
    
    if categoria_filtro:
        libros = libros.filter(categoria__nombre=categoria_filtro)
    
    if rating_filtro:
        libros = libros.filter(rating__gte=float(rating_filtro))
    
    if orden == 'titulo':
        libros = libros.order_by('titulo')
    elif orden == 'rating':
        libros = libros.order_by('-rating')
    elif orden == 'fecha':
        libros = libros.order_by('-fecha_publicacion')
    else:
        libros = libros.order_by('-fecha_agregado')
    
    # ✅ El slice siempre al final
    libros = libros[:10]
    
    context = {
        'libros': libros,
        'categorias': categorias,
        'autores': autores,
        'categoria_filtro': categoria_filtro,
        'rating_filtro': rating_filtro,
        'orden': orden,
    }
    return render(request, 'libros/index.html', context)


def detalle_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    return render(request, 'libros/detalle_libro.html', {'libro': libro})


def buscar(request):
    query = request.GET.get('q')
    resultados = Libro.objects.filter(titulo__icontains=query) if query else []
    return render(request, 'libros/buscar.html', {'resultados': resultados, 'query': query})


def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'libros/categorias.html', {'categorias': categorias})


def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'libros/autores.html', {'autores': autores})


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "¡Registro exitoso! Bienvenido.")
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})


@login_required
def perfil(request):
    return render(request, 'libros/perfil.html')


@login_required
def panel_administracion(request):
    libros = Libro.objects.all()
    autores = Autor.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'libros/admin_panel.html', {
        'libros': libros,
        'autores': autores,
        'categorias': categorias
    })


@login_required
def agregar_favorito(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    request.user.profile.favoritos.add(libro)
    messages.success(request, f"{libro.titulo} agregado a favoritos.")
    return redirect('detalle_libro', libro_id=libro.id)


@login_required
def eliminar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    libro.delete()
    messages.success(request, f"{libro.titulo} eliminado correctamente.")
    return redirect('admin_panel')


@login_required
def eliminar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    autor.delete()
    messages.success(request, f"Autor eliminado correctamente.")
    return redirect('admin_panel')


@login_required
def eliminar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    categoria.delete()
    messages.success(request, f"Categoría eliminada correctamente.")
    return redirect('admin_panel')

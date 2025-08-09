from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria
from django.contrib.auth.decorators import login_required

@login_required
def lista_categorias(request):
    categorias = Categoria.objects.filter(usuario=request.user)
    return render(request, 'categorias/lista.html', {'categorias': categorias})

@login_required
def crear_categoria(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        Categoria.objects.create(nombre=nombre, usuario=request.user)
        return redirect('lista_categorias')
    return render(request, 'categorias/crear.html')

@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id, usuario=request.user)
    if request.method == 'POST':
        categoria.nombre = request.POST['nombre']
        categoria.save()
        return redirect('lista_categorias')
    return render(request, 'categorias/editar.html', {'categoria': categoria})

@login_required
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id, usuario=request.user)
    categoria.delete()
    return redirect('lista_categorias')

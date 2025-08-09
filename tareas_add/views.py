from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from categorias_app.models import Categoria
from django.contrib.auth.decorators import login_required

@login_required
def lista_tareas(request):
    tareas = Tarea.objects.filter(usuario=request.user)
    return render(request, 'tareas/lista.html', {'tareas': tareas})

@login_required
def crear_tarea(request):
    categorias = Categoria.objects.filter(usuario=request.user)
    if request.method == 'POST':
        titulo = request.POST['titulo']
        descripcion = request.POST['descripcion']
        fecha_vencimiento = request.POST['fecha_vencimiento']
        estado = request.POST['estado']
        categoria_id = request.POST['categoria']
        categoria = Categoria.objects.get(id=categoria_id)
        Tarea.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            fecha_vencimiento=fecha_vencimiento,
            estado=estado,
            categoria=categoria,
            usuario=request.user
        )
        return redirect('lista_tareas')
    return render(request, 'tareas/crear.html', {'categorias': categorias})

@login_required
def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id, usuario=request.user)
    categorias = Categoria.objects.filter(usuario=request.user)
    if request.method == 'POST':
        tarea.titulo = request.POST['titulo']
        tarea.descripcion = request.POST['descripcion']
        tarea.fecha_vencimiento = request.POST['fecha_vencimiento']
        tarea.estado = request.POST['estado']
        tarea.categoria_id = request.POST['categoria']
        tarea.save()
        return redirect('lista_tareas')
    return render(request, 'tareas/editar.html', {'tarea': tarea, 'categorias': categorias})

@login_required
def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id, usuario=request.user)
    tarea.delete()
    return redirect('lista_tareas')

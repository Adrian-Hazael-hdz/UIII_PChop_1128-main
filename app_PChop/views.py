from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria

def inicio_PChop(request):
    return render(request, 'inicio.html')

def agregar_categoria(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        slug = request.POST.get('slug')
        prioridad = request.POST.get('prioridad')
        
        # Manejar la imagen - ESTA LÍNEA ES IMPORTANTE
        imagen = request.FILES.get('imagen')  # Usar FILES en lugar de POST
        
        categoria = Categoria(
            nombre=nombre,
            descripcion=descripcion,
            slug=slug,
            prioridad=prioridad
        )
        
        if imagen:
            categoria.imagen = imagen
            
        categoria.save()
        return redirect('ver_categorias')
    
    return render(request, 'categoria/agregar_categoria.html')

def ver_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categoria/ver_categorias.html', {'categorias': categorias})

def actualizar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        categoria.nombre = request.POST.get('nombre')
        categoria.descripcion = request.POST.get('descripcion')
        categoria.slug = request.POST.get('slug')
        categoria.prioridad = request.POST.get('prioridad')
        
        # MANEJAR LA NUEVA IMAGEN - ESTO ES IMPORTANTE
        nueva_imagen = request.FILES.get('imagen')  # Usar FILES, no POST
        if nueva_imagen:
            # Eliminar la imagen anterior si existe
            if categoria.imagen:
                categoria.imagen.delete(save=False)
            categoria.imagen = nueva_imagen
            
        categoria.save()
        return redirect('ver_categorias')
    
    return render(request, 'categoria/actualizar_categoria.html', {'categoria': categoria})

def borrar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        categoria.delete()
        return redirect('ver_categorias')
    
    return render(request, 'categoria/borrar_categoria.html', {'categoria': categoria})
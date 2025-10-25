import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Articulo, GrupoArticulo, LineaArticulo, ListaPrecio
from .forms import ArticuloForm, ListaPrecioForm


# --- Home ---
@login_required
def home(request):
    total_articulos = Articulo.objects.count()
    bajo_stock = Articulo.objects.filter(stock__lt=10).count()
    context = {
        'total_articulos': total_articulos,
        'bajo_stock': bajo_stock,
        'ventas_hoy': 0
    }
    return render(request, 'core/index.html', context)


# --- Listado de artículos ---
@login_required
def articulos_list(request):
    search = request.GET.get('q', '')
    articulos = Articulo.objects.all()

    if search:
        articulos = articulos.filter(nombre__icontains=search)

    paginator = Paginator(articulos, 10)
    page = request.GET.get('page')
    articulos = paginator.get_page(page)

    context = {'articulos': articulos, 'search': search}
    return render(request, 'core/articulos/list.html', context)


# --- Crear artículo ---
@login_required
def articulo_create(request):
    if request.method == 'POST':
        form = ArticuloForm(request.POST, request.FILES)
        if form.is_valid():
            articulo = form.save(commit=False)
            articulo.articulo_id = uuid.uuid4()
            articulo.usuario_creacion = request.user
            articulo.save()
            messages.success(request, "Artículo creado correctamente.")
            return redirect('articulos_list')
    else:
        form = ArticuloForm()

    return render(request, 'core/articulos/form.html', {'form': form, 'titulo': 'Nuevo Artículo'})


# --- Editar artículo ---
@login_required
def articulo_edit(request, articulo_id):
    articulo = get_object_or_404(Articulo, articulo_id=articulo_id)

    if request.method == 'POST':
        form = ArticuloForm(request.POST, request.FILES, instance=articulo)
        if form.is_valid():
            form.save()
            messages.success(request, "Artículo actualizado correctamente.")
            return redirect('articulos_list')
    else:
        form = ArticuloForm(instance=articulo)

    return render(request, 'core/articulos/form.html', {'form': form, 'titulo': 'Editar Artículo'})


# --- Eliminar artículo ---
@login_required
def articulo_delete(request, articulo_id):
    articulo = get_object_or_404(Articulo, articulo_id=articulo_id)
    articulo.delete()
    messages.warning(request, "Artículo eliminado correctamente.")
    return redirect('articulos_list')


# --- Detalle de artículo ---
@login_required
def articulo_detail(request, articulo_id):
    articulo = get_object_or_404(Articulo, articulo_id=articulo_id)
    listas_precios = articulo.listas_precios.all()
    return render(request, 'core/articulos/detail.html', {
        'articulo': articulo,
        'listas_precios': listas_precios
    })


# --- API AJAX para cargar líneas por grupo ---
@login_required
def get_lineas_por_grupo(request, grupo_id):
    lineas = LineaArticulo.objects.filter(grupo_id=grupo_id).values('linea_id', 'nombre')
    return JsonResponse(list(lineas), safe=False)

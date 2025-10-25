from django.contrib import admin
from .models import GrupoArticulo, LineaArticulo, Articulo, ListaPrecio

@admin.register(GrupoArticulo)
class GrupoArticuloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')

@admin.register(LineaArticulo)
class LineaArticuloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'grupo', 'descripcion')

@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'grupo', 'linea', 'stock', 'precio_unitario')
    list_filter = ('grupo', 'linea')
    search_fields = ('nombre',)

@admin.register(ListaPrecio)
class ListaPrecioAdmin(admin.ModelAdmin):
    list_display = ('nombre_lista', 'articulo', 'precio', 'fecha_inicio', 'fecha_fin')
    list_filter = ('nombre_lista',)


import uuid
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


# --- 1. Grupo de Artículos ---
class GrupoArticulo(models.Model):
    grupo_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Grupo de artículo"
        verbose_name_plural = "Grupos de artículos"


# --- 2. Línea de Artículos ---
class LineaArticulo(models.Model):
    linea_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    grupo = models.ForeignKey(GrupoArticulo, on_delete=models.CASCADE, related_name="lineas")
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.grupo.nombre} - {self.nombre}"

    class Meta:
        verbose_name = "Línea de artículo"
        verbose_name_plural = "Líneas de artículos"


# --- 3. Artículo ---
class Articulo(models.Model):
    articulo_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    grupo = models.ForeignKey(GrupoArticulo, on_delete=models.SET_NULL, null=True, related_name="articulos")
    linea = models.ForeignKey(LineaArticulo, on_delete=models.SET_NULL, null=True, related_name="articulos")
    stock = models.IntegerField(default=0)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    imagen = models.ImageField(upload_to='articulos/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    usuario_creacion = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"


# --- 4. Lista de precios ---
class ListaPrecio(models.Model):
    lista_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    articulo = models.ForeignKey(Articulo, on_delete=models.CASCADE, related_name="listas_precios")
    nombre_lista = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_inicio = models.DateField(default=timezone.now)
    fecha_fin = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre_lista} - {self.articulo.nombre}"

    class Meta:
        verbose_name = "Lista de precio"
        verbose_name_plural = "Listas de precios"

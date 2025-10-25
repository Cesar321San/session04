from django import forms
from .models import Articulo, ListaPrecio, LineaArticulo


# --- Formulario para Artículos ---
class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = [
            'nombre', 'descripcion', 'grupo', 'linea',
            'stock', 'precio_unitario', 'imagen'
        ]
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'grupo': forms.Select(attrs={'class': 'form-select', 'id': 'grupoSelect'}),
            'linea': forms.Select(attrs={'class': 'form-select', 'id': 'lineaSelect'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'precio_unitario': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Al principio, si no hay grupo seleccionado, el queryset de líneas está vacío
        self.fields['linea'].queryset = LineaArticulo.objects.none()

        if 'grupo' in self.data:
            try:
                grupo_id = self.data.get('grupo')
                self.fields['linea'].queryset = LineaArticulo.objects.filter(grupo_id=grupo_id)
            except Exception:
                pass
        elif self.instance.pk:
            self.fields['linea'].queryset = self.instance.grupo.lineas.all()


# --- Formulario para Lista de precios ---
class ListaPrecioForm(forms.ModelForm):
    class Meta:
        model = ListaPrecio
        fields = ['nombre_lista', 'precio', 'fecha_inicio', 'fecha_fin']
        widgets = {
            'nombre_lista': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'fecha_inicio': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

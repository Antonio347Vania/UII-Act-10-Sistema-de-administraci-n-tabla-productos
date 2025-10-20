from django import forms
from .models import producto

class ProductoForm(forms.ModelForm):
        # override para usar un date picker HTML y aceptar vacío
    fecha_caducidad = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        input_formats=['%Y-%m-%d']
    )
    class Meta:
        model = producto
        fields = ['nombre', 'departamento', 'precio', 'stock', 'descripcion', 'fecha_caducidad']
        labels = {
            'nombre': 'Nombre del Producto',
            'departamento': 'Departamento',
            'precio': 'Precio',
            'stock': 'Cantidad en Stock',
            'descripcion': 'Descripción',
            'fecha_caducidad': 'Fecha de Caducidad',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'departamento': forms.Select(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control'}),
        }
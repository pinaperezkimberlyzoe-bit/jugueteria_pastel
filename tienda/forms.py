from django import forms
from .models import Juguete

class JugueteForm(forms.ModelForm):
    class Meta:
        model = Juguete
        fields = ['nombre', 'categoria', 'precio', 'stock', 'edad_recomendada', 'descripcion', 'imagen']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Osito de peluche'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Cantidad disponible'}),
            'edad_recomendada': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. 3-6 años'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción del juguete...'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
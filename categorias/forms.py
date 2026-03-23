from django import forms
from .models import Categoria


class CategoriaForm(forms.ModelForm):

    class Meta:
        model = Categoria
        fields = ['titulo']
        labels = {
            "titulo": "Titulo",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
        }
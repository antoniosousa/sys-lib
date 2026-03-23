from django import forms
from .models import Emprestimo, Livro


class EmprestimoForm(forms.ModelForm):

    class Meta:
        model = Emprestimo
        fields = [
            "livro",
            "cliente",
        ]

        widgets = {
            "livro": forms.Select(attrs={"class": "form-control"}),
            "cliente": forms.Select(attrs={"class": "form-control"}),
        }


class LivroForm(forms.ModelForm):

    class Meta:
        model = Livro
        fields = [
            "titulo",
            "descricao",
            "data_publicacao",
            "categoria",
            "estoque",
            "autor",
        ]

        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.Textarea(attrs={"class": "form-control"}),
            "data_publicacao": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "categoria": forms.Select(attrs={"class": "form-control"}),
            "estoque": forms.NumberInput(attrs={"class": "form-control"}),
        }
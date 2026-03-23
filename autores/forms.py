from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Autor
from django.utils.text import slugify
from django import forms


class CadastroForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Autor
        fields = ["username", "first_name", "last_name", "email", "password"]


class AutorCreateForm(UserCreationForm):
    class Meta:
        model = Autor
        fields = (
            'first_name',
            'last_name',
            'email',
            'telefone',
            'data_nascimento',
            'tipo_usuario',
            'password1',
            'password2',
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        # Geração automática do username
        first = slugify(self.cleaned_data['first_name'])
        last = slugify(self.cleaned_data['last_name'])
        base_username = f"{first}.{last}"
        username = base_username
        counter = 1
        while Autor.objects.filter(username=username).exists():
            username = f"{base_username}{counter}"
            counter += 1
        user.username = username
        if commit:
            user.save()
        return user


class AutorUpdateForm(UserChangeForm):
    password = None  # remove o campo de senha da edição
    class Meta:
        model = Autor
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "telefone",
            "data_nascimento",
            "tipo_usuario",
        )

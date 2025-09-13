from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Resena, PerfilUsuario, Libro, Autor, Categoria

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class ResenaForm(forms.ModelForm):
    class Meta:
        model = Resena
        fields = ['rating', 'comentario']
        widgets = {
            'comentario': forms.Textarea(attrs={'rows': 4}),
            'rating': forms.Select(choices=[(i, i) for i in range(1, 6)])
        }

class PerfilForm(forms.ModelForm):
    class Meta:
        model = PerfilUsuario
        fields = ['biografia', 'fecha_nacimiento', 'avatar']
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'biografia': forms.Textarea(attrs={'rows': 4}),
        }

class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        exclude = ['fecha_agregado']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'fecha_publicacion': forms.NumberInput(attrs={'min': 1000, 'max': 2025}),
            'rating': forms.NumberInput(attrs={'min': 0, 'max': 5, 'step': 0.1}),
        }

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'
        widgets = {
            'biografia': forms.Textarea(attrs={'rows': 4}),
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = '__all__'
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }
from django.forms import ModelForm
from django import forms
from .models import Livro

class PostForm(ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'genero', 'descricao']

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro  # Substitua por seu modelo de Livro
        fields = ['titulo', 'genero']  # Adicione outros campos conforme necessário
        widgets = {
            'titulo': forms.Textarea(attrs={'rows': 5, 'cols': 60}),
            'genero': forms.Textarea(attrs={'rows': 5, 'cols': 60}),
        }
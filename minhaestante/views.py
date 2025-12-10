from django.shortcuts import render, redirect
from . import models
from .forms import LivroForm, PostForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


def lista_livros(request):
    livros = models.Livro.objects.all()
    return render(request, "listar.html", {"livros": livros})


def postar_view(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_livros")
    else:
        form = PostForm()
    return render(request, "postar.html", {"form": form})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("lista_livros")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


from django.views.generic import UpdateView
from django.urls import reverse_lazy


class AtualizarView(UpdateView):
    model = models.Livro
    template_name = 'atualizar.html'
    
    form_class = LivroForm
    success_url = reverse_lazy('lista_livros')

    
from django.shortcuts import render, get_object_or_404, redirect
from .models import Livro  
from .forms import LivroForm

def lista_livros(request):
    livros = Livro.objects.all()  
    return render(request, 'listar.html', {'livros': livros})


def atualizar_view(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)

    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save() 
            return redirect('lista_livros') 
        form = LivroForm(instance=livro) 

    return render(request, 'livros/atualizar.html', {'form': form, 'livro': livro})


def apagar_view(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)  
    livro.delete() 
    return redirect('lista_livros')
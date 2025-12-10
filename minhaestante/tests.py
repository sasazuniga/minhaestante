from django.test import TestCase
from .models import Livro
import pytest

@pytest.mark.django_db
def test_livro():
    Livro = Livro.objects.create(titulo = ' 1', autor = '1', genero = 'Romance', descricao = 'Livro sobre duas familias')
    assert hasattr(livro, 'titulo')
    assert hasattr(livro, 'autor')
    assert hasattr(livro, 'genero')
    assert hasattr(livro, 'descricao') 


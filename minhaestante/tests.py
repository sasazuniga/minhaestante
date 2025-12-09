from re import L
from .models import Livro
import pytest

@pytest.mark.django_db
def test_post():
    livro = Livro.objects.create(título='Gabi')
    assert hasattr(livro, 'título')
    assert hasattr(livro, 'autor')
    assert hasattr(livro, 'genero')
    assert hasattr(livro, 'descrição')


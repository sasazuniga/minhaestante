from django.urls import path, include
from . import views

urlpatterns = [
    path('', include('django.contrib.auth.urls')),
    path('', views.lista_livros, name='lista_livros'),
    path('postar/', views.postar_view, name='postar'),
    path('signup/', views.signup, name='signup'),
    path('atualizar/<int:pk>', views.AtualizarView.as_view(), name='atualizar'),
    path('livro/apagar/<int:livro_id>/', views.apagar_view, name='apagar_livro'),
]
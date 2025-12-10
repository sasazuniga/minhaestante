from django.db import models

class Livro(models.Model):
    descricao = models.TextField()
    autor = models.CharField(max_length=200, blank=True, null=True)
    genero = models.CharField(max_length=100, blank=True, null=True)
    titulo = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.titulo

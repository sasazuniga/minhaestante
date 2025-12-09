from django.db import models

class Livro(models.Model):
    título = models.TextField()
    autor = models.CharField(max_length=200, blank=True, null=True)
    genero = models.CharField(max_length=100, blank=True, null=True)
    descrição = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.título

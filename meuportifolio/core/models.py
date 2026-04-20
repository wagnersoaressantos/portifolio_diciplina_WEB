from django.db import models

class Banco(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    curso = models.CharField(max_length=100)
    periodo = models.CharField(max_length=10)
    email = models.EmailField()
    git = models.URLField()
    linkedin = models.URLField()
    # foto_url = models.URLField()
    foto = models.ImageField(upload_to='fotos/')
    
    def __str__(self):
        return self.nome

# Create your models here.

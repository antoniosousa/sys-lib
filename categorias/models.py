from django.db import models

# Create your models here.
class Categoria(models.Model):
    titulo = models.CharField(
        verbose_name='título da categoria',
        max_length=200
    )

    def __str__(self):
        return self.titulo
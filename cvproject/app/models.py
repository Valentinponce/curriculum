from django.db import models

# Create your models here.
from django.db import models

# Modelo simple de usuario
class Usuario(models.Model):
    nombre = models.CharField(max_length=50)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre
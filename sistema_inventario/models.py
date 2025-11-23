from django.db import models

# Create your models here.
class Departamento(models.Model):
    nombre = models.CharField(unique=True, max_length=100)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.nombre

class Objeto(models.Model):
    nombre = models.CharField(max_length=200)
    codigo = models.CharField(max_length=100, unique=True)
    cantidad = models.IntegerField(default=1)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.CASCADE,
        related_name='objetos'
    )
    def __str__(self):
        return self.nombre

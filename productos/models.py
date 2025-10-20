from django.db import models

# Create your models here.
class producto(models.Model):
    departamentos = [
        ('ELECTRONICA', 'Electrónica'),
        ('ROPA', 'Ropa'),
        ('ALACENA', 'Alacena'),
        ('REFRIGERADOS', 'Refrigerados'),
        ('HIGIENE, SALUD, Y BELLEZA', 'Higiene, salud, y belleza'),
        ('HOGAR', 'Hogar'),
        ('DEPORTES', 'Deportes'),
        ('OTROS', 'Otros'),
    ]

    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, unique=True, null=True, blank=True)
    departamento = models.CharField(max_length=100, choices=departamentos, default='OTROS')
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.IntegerField(default=0)
    descripcion = models.TextField(null=True, blank=True)
    fecha_caducidad = models.DateField(null=True, blank=True)
    def __str__(self):
        return f'producto: {self.nombre} - {self.departamento} - ${self.precio} - {self.fecha_caducidad}'
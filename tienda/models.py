from django.db import models

class Juguete(models.Model):
    CATEGORIAS = [
        ('EDUCATIVO', 'Educativo / Montessori'),
        ('MESA', 'Juegos de Mesa'),
        ('ACCION', 'Figuras de Acción'),
        ('CONSTRUCCION', 'Construcción y Bloques'),
        ('PELUCHES', 'Peluches'),
    ]

    nombre = models.CharField(max_length=100, verbose_name="Nombre del Juguete")
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='EDUCATIVO')
    edad_recomendada = models.CharField(max_length=30, help_text="Ej. 3+ años")
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to='juguetes/', null=True, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} (${self.precio})"
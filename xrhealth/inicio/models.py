from django.db import models
from django.utils import timezone

class Servicio(models.Model):
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField()
    requisitos  = models.TextField()  
    costo       = models.DecimalField(max_digits=8, decimal_places=2)
    imagen      = models.ImageField(upload_to='fotos/', blank=True, null=True)

    def get_requisitos_lista(self):
        return [r.strip() for r in self.requisitos.splitlines() if r.strip()]

    def __str__(self):
        return self.nombre

class Evento(models.Model):
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha       = models.DateField()
    lugar       = models.CharField(max_length=200)
    imagen      = models.ImageField(upload_to='fotos/', blank=True, null=True)

    def __str__(self):
        return self.nombre

    def es_proximo(self):#fecha actual
        return self.fecha >= timezone.now().date()

    def es_realizado(self):#fecha pasada
        return self.fecha < timezone.now().date()
    
class EventoRealizado(models.Model):
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha       = models.DateField()
    lugar       = models.CharField(max_length=200)
    imagen      = models.ImageField(upload_to='fotos/', blank=True, null=True)
 
    def __str__(self):
        return self.nombre
    
class Inscripcion(models.Model):
    evento   = models.ForeignKey(
                    Evento, on_delete=models.CASCADE,
                    blank=True, null=True,
                    related_name='inscripciones'
                )
    servicio = models.ForeignKey(
                    Servicio, on_delete=models.CASCADE,
                    blank=True, null=True,
                    related_name='inscripciones'
                )
    nombre         = models.CharField(max_length=200)
    correo         = models.EmailField()
    telefono       = models.CharField(max_length=15)
    ciudad         = models.CharField(max_length=100)
    estado         = models.CharField(max_length=100)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Inscripcion"
        verbose_name_plural = "Inscripciones"

    def __str__(self):
        if self.evento:
            return f"{self.nombre} — {self.evento.nombre}"
        elif self.servicio:
            return f"{self.nombre} — {self.servicio.nombre}"
        return self.nombre

class Contacto(models.Model):
    nombre   = models.CharField(max_length=200)
    correo   = models.EmailField()
    telefono = models.CharField(max_length=15)
    mensaje  = models.TextField()
    fecha    = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} — {self.correo}"

class GuiaInteractiva(models.Model):
    titulo      = models.CharField(max_length=200)
    descripcion = models.TextField()

    servicio = models.OneToOneField(Servicio, on_delete=models.CASCADE,
                                    blank=True, null=True, related_name='guia')
    evento   = models.OneToOneField(Evento, on_delete=models.CASCADE,
                                    blank=True, null=True, related_name='guia')
    
    def __str__(self):
        return self.titulo


class PasoGuia(models.Model):
    guia        = models.ForeignKey(GuiaInteractiva, on_delete=models.CASCADE, related_name='pasos')
    orden       = models.PositiveIntegerField(default=1)  
    titulo      = models.CharField(max_length=200)
    descripcion = models.TextField(null=True, blank=True)
    imagen      = models.ImageField(upload_to='fotos/', blank=True, null=True)
    video = models.FileField(upload_to='videos/', blank=True, null=True)


    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"Paso {self.orden}: {self.titulo}"
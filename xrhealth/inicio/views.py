from django.shortcuts import render, redirect, get_object_or_404
from .models import Servicio, Evento, Inscripcion, Contacto, GuiaInteractiva
from django.utils import timezone

def index(request):
    hoy        = timezone.now().date()
    servicios  = Servicio.objects.all()
    proximos   = Evento.objects.filter(fecha__gte=hoy)[:3]
    realizados = Evento.objects.filter(fecha__lt=hoy)[:3]
    return render(request, 'inicio/index.html', {
        'servicios' : servicios,
        'proximos'  : proximos,
        'realizados': realizados
    })


#view servicos
def servicios(request):
    servicios = Servicio.objects.all()
    return render(request, 'inicio/servicios.html', {
        'servicios': servicios
    })

def detalle_servicio(request, id):
    servicio  = get_object_or_404(Servicio, id=id)
    inscritos = Inscripcion.objects.filter(servicio=servicio)
    return render(request, 'inicio/detalle_servicio.html', {
        'servicio' : servicio,
    })

def inscripcion_servicio(request, id):
    servicio = get_object_or_404(Servicio, id=id)
    inscripcion_exitosa = False

    if request.method == 'POST':
        Inscripcion.objects.create(
            servicio = servicio,
            evento   = None,
            nombre   = request.POST['nombre'],
            correo   = request.POST['correo'],
            telefono = request.POST['telefono'],
            ciudad   = request.POST['ciudad'],
            estado   = request.POST['estado']
        )
        inscripcion_exitosa = True  # ← activa el mensaje

    return render(request, 'inicio/formulario_servicio.html', {
        'servicio'           : servicio,
        'inscripcion_exitosa': inscripcion_exitosa
    })

#view eventos proximos
def eventos_proximos(request):
    hoy     = timezone.now().date()
    eventos = Evento.objects.filter(fecha__gte=hoy).order_by('fecha')
    return render(request, 'inicio/eventos_proximos.html', {
        'eventos': eventos
    })

def detalle_evento(request, id):
    hoy      = timezone.now().date()
    evento   = get_object_or_404(Evento, id=id, fecha__gte=hoy)
    inscritos = Inscripcion.objects.filter(evento=evento)
    return render(request, 'inicio/detalle_evento.html', {
        'evento'   : evento,
        'inscritos': inscritos
    })

def inscripcion(request, id):
    hoy    = timezone.now().date()
    evento = get_object_or_404(Evento, id=id, fecha__gte=hoy)
    if request.method == 'POST':
        Inscripcion.objects.create(
            evento   = evento,
            nombre   = request.POST['nombre'],
            correo   = request.POST['correo'],
            telefono = request.POST['telefono'],
            ciudad   = request.POST['ciudad'],
            estado   = request.POST['estado']
        )
        return redirect('detalle_evento', id=id)
    return render(request, 'inicio/formulario.html', {
        'evento': evento
    })

#view eventos realizados
def eventos_realizados(request):
    hoy     = timezone.now().date()
    eventos = Evento.objects.filter(fecha__lt=hoy).order_by('-fecha')
    return render(request, 'inicio/eventos_realizados.html', {
        'eventos': eventos
    })

def detalle_realizado(request, id):
    hoy      = timezone.now().date()
    evento   = get_object_or_404(Evento, id=id, fecha__lt=hoy)
    inscritos = Inscripcion.objects.filter(evento=evento)
    return render(request, 'inicio/detalle_realizado.html', {
        'evento'   : evento,
        'inscritos': inscritos
    })
# view guia
def guia(request, id):
    guia  = get_object_or_404(GuiaInteractiva, id=id)
    pasos = guia.pasos.all()
    return render(request, 'inicio/guia.html', {
        'guia' : guia,
        'pasos': pasos
    })

#view contacto
def contacto(request):
    mensaje_enviado = False
    if request.method == 'POST':
        Contacto.objects.create(
            nombre   = request.POST['nombre'],
            correo   = request.POST['correo'],
            telefono = request.POST['telefono'],
            mensaje  = request.POST['mensaje']
        )
        mensaje_enviado = True
    return render(request, 'inicio/contacto.html', {
        'mensaje_enviado': mensaje_enviado
    })
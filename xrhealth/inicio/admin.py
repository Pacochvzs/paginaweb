from django.contrib import admin
from .models import Servicio, Evento, Inscripcion, Contacto
from .models import GuiaInteractiva, PasoGuia
 
admin.site.site_header = "XR-Health Training — Administracion"
admin.site.site_title  = "XR-Health Admin"
admin.site.index_title = "Panel de Control"
 
#servicios
@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'costo')
    search_fields = ('nombre',)
    ordering      = ('nombre',)

#eventos 
@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'fecha', 'lugar', 'es_proximo')
    search_fields = ('nombre', 'lugar')
    ordering      = ('fecha',)
    #muestra si es próximo o realizado
    def es_proximo(self, obj):
        from django.utils import timezone
        if obj.fecha >= timezone.now().date():
            return '🟢 Próximo'
        return '🔴 Realizado'

    es_proximo.short_description = 'Estado'
 
#inscripciones
@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'get_tipo', 'ciudad', 'estado', 'fecha_registro')
    search_fields = ('nombre', 'correo', 'ciudad')
    list_filter   = ('evento', 'servicio', 'estado')
    ordering      = ('-fecha_registro',)

    def get_tipo(self, obj):
        if obj.evento:
            return f"Evento: {obj.evento.nombre}"
        elif obj.servicio:
            return f"Servicio: {obj.servicio.nombre}"
        return "Sin asignar"

    get_tipo.short_description = 'Inscrito en'
 
#contacto
@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'correo', 'telefono', 'fecha')
    search_fields = ('nombre', 'correo')
    ordering      = ('-fecha',)
 

#pasos de guia
class PasoGuiaInline(admin.TabularInline):
    model    = PasoGuia
    extra    = 1
    ordering = ('orden',)
 
#guias intereactivas
@admin.register(GuiaInteractiva)
class GuiaInteractivaAdmin(admin.ModelAdmin):
    list_display  = ('titulo', 'servicio', 'evento')  
    search_fields = ('titulo',)
    inlines       = [PasoGuiaInline]
    fieldsets = (
        ('Información de la Guía', {
            'fields': ('titulo', 'descripcion')
        }),
        ('Vincular a:', {
            'description': 'Selecciona el catálogo al que pertenece esta guía.',
            'fields': ('servicio', 'evento') 
        }),
    )
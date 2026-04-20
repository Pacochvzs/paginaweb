"""
URL configuration for xrhealth project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from inicio import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('servicios/', views.servicios, name='servicios'),
    path('eventos-proximos/', views.eventos_proximos, name='eventos_proximos'),
    path('eventos-proximos/<int:id>/', views.detalle_evento, name='detalle_evento'),
    path('inscripcion/<int:id>/', views.inscripcion, name='inscripcion'),
    path('eventos-realizados/', views.eventos_realizados, name='eventos_realizados'),
    path('eventos-realizados/<int:id>/', views.detalle_realizado, name='detalle_realizado'),
    path('contacto/', views.contacto, name='contacto'),
    path('guia/<int:id>/', views.guia, name='guia'),
    path('servicios/<int:id>/', views.detalle_servicio, name='detalle_servicio'),
    path('servicios/<int:id>/inscripcion/', views.inscripcion_servicio, name='inscripcion_servicio'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
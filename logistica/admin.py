from django.contrib import admin
from .models import (
    Ruta, Cliente, Carga, TipoAeronave, Aeronave, Certificado,
    Piloto, PilotoCertificado, Conductor, Vehiculo, Despacho
)

# Register your models here.
admin.site.register(Ruta)
admin.site.register(Cliente)
admin.site.register(Carga)
admin.site.register(TipoAeronave)
admin.site.register(Aeronave)
admin.site.register(Certificado)
admin.site.register(Piloto)
admin.site.register(PilotoCertificado)
admin.site.register(Conductor)
admin.site.register(Vehiculo)
admin.site.register(Despacho)

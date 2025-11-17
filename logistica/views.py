from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .models import (
    Ruta, Cliente, Carga, TipoAeronave, Aeronave, Certificado,
    Piloto, PilotoCertificado, Conductor, Vehiculo, Despacho
)
from .serializers import (
    RutaSerializer, ClienteSerializer, CargaSerializer, TipoAeronaveSerializer,
    AeronaveSerializer, CertificadoSerializer, PilotoSerializer,
    PilotoCertificadoSerializer, ConductorSerializer, VehiculoSerializer,
    DespachoSerializer
)

class LoginView(TokenObtainPairView):
    """
    API endpoint para obtener tokens JWT.

    Recibe credenciales de usuario y devuelve access_token y refresh_token.
    """

class RefreshTokenView(TokenRefreshView):
    """
    API endpoint para refrescar tokens JWT.

    Recibe un refresh_token válido y devuelve un nuevo access_token.
    """

def index(request):
    return render(request, 'index.html')

class RutaViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar rutas de transporte.

    Permite listar, crear, actualizar y eliminar rutas.
    Incluye filtros por tipo de transporte, origen y destino.
    """
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    filterset_fields = ['tipo_transporte', 'origen', 'destino']
    search_fields = ['origen', 'destino']
    ordering_fields = ['distancia_km', 'origen', 'destino']

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    search_fields = ['nombre', 'contacto']
    ordering_fields = ['nombre']

class TipoAeronaveViewSet(viewsets.ModelViewSet):
    queryset = TipoAeronave.objects.all()
    serializer_class = TipoAeronaveSerializer
    filterset_fields = ['marca', 'modelo']
    search_fields = ['nombre', 'marca', 'modelo']
    ordering_fields = ['capacidad_pasajeros', 'capacidad_carga_kg']

class AeronaveViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar aeronaves.

    Requiere autenticación JWT.
    Permite filtrar por estado, actividad y tipo de aeronave.
    """
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['estado', 'activo', 'tipo_aeronave']
    search_fields = ['matricula']
    ordering_fields = ['anio_fabricacion', 'horas_vuelo', 'fecha_ultimo_mantenimiento']

class CertificadoViewSet(viewsets.ModelViewSet):
    queryset = Certificado.objects.all()
    serializer_class = CertificadoSerializer
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre']

class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['activo']
    search_fields = ['nombre', 'apellido', 'rut']
    ordering_fields = ['nombre', 'apellido']

class PilotoCertificadoViewSet(viewsets.ModelViewSet):
    queryset = PilotoCertificado.objects.all()
    serializer_class = PilotoCertificadoSerializer
    filterset_fields = ['piloto', 'certificado', 'fecha_obtencion']
    ordering_fields = ['fecha_obtencion']

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['activo']
    search_fields = ['nombre', 'apellido', 'rut']
    ordering_fields = ['nombre', 'apellido']

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['tipo', 'activo']
    search_fields = ['patente']
    ordering_fields = ['capacidad_carga_kg']

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.all()
    serializer_class = DespachoSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['estado', 'conductor', 'piloto', 'aeronave', 'vehiculo', 'ruta']
    search_fields = ['notas']
    ordering_fields = ['fecha_despacho', 'costo_estimado', 'hora_estimada_llegada']

class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.all()
    serializer_class = CargaSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['tipo', 'cliente', 'despacho']
    search_fields = ['descripcion', 'tipo']
    ordering_fields = ['peso_kg', 'valor']

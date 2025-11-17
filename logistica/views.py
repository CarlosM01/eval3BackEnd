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
    pass

class RefreshTokenView(TokenRefreshView):
    pass

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class TipoAeronaveViewSet(viewsets.ModelViewSet):
    queryset = TipoAeronave.objects.all()
    serializer_class = TipoAeronaveSerializer

class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [IsAuthenticated]

class CertificadoViewSet(viewsets.ModelViewSet):
    queryset = Certificado.objects.all()
    serializer_class = CertificadoSerializer

class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [IsAuthenticated]

class PilotoCertificadoViewSet(viewsets.ModelViewSet):
    queryset = PilotoCertificado.objects.all()
    serializer_class = PilotoCertificadoSerializer

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [IsAuthenticated]

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsAuthenticated]

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.all()
    serializer_class = DespachoSerializer
    permission_classes = [IsAuthenticated]

class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.all()
    serializer_class = CargaSerializer
    permission_classes = [IsAuthenticated]

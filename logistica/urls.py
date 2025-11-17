from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'rutas', views.RutaViewSet)
router.register(r'clientes', views.ClienteViewSet)
router.register(r'tipos-aeronave', views.TipoAeronaveViewSet)
router.register(r'aeronaves', views.AeronaveViewSet)
router.register(r'certificados', views.CertificadoViewSet)
router.register(r'pilotos', views.PilotoViewSet)
router.register(r'piloto-certificados', views.PilotoCertificadoViewSet)
router.register(r'conductores', views.ConductorViewSet)
router.register(r'vehiculos', views.VehiculoViewSet)
router.register(r'despachos', views.DespachoViewSet)
router.register(r'cargas', views.CargaViewSet)

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.LoginView.as_view(), name='token_obtain_pair'),
    path('refresh/', views.RefreshTokenView.as_view(), name='token_refresh'),
] + router.urls
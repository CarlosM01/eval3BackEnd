from rest_framework import serializers
from .models import (
    Ruta, Cliente, Carga, TipoAeronave, Aeronave, Certificado,
    Piloto, PilotoCertificado, Conductor, Vehiculo, Despacho
)

class RutaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ruta
        fields = '__all__'

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

class TipoAeronaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoAeronave
        fields = '__all__'

class AeronaveSerializer(serializers.ModelSerializer):
    tipo_aeronave = TipoAeronaveSerializer(read_only=True)
    tipo_aeronave_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Aeronave
        fields = '__all__'

class CertificadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificado
        fields = '__all__'

class PilotoCertificadoSerializer(serializers.ModelSerializer):
    piloto = serializers.StringRelatedField(read_only=True)
    certificado = serializers.StringRelatedField(read_only=True)
    piloto_id = serializers.IntegerField(write_only=True)
    certificado_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = PilotoCertificado
        fields = '__all__'

class PilotoSerializer(serializers.ModelSerializer):
    certificados = CertificadoSerializer(many=True, read_only=True)

    class Meta:
        model = Piloto
        fields = '__all__'

class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = '__all__'

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = '__all__'

class DespachoSerializer(serializers.ModelSerializer):
    ruta = RutaSerializer(read_only=True)
    conductor = ConductorSerializer(read_only=True)
    piloto = PilotoSerializer(read_only=True)
    aeronave = AeronaveSerializer(read_only=True)
    vehiculo = VehiculoSerializer(read_only=True)
    ruta_id = serializers.IntegerField(write_only=True)
    conductor_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    piloto_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    aeronave_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    vehiculo_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = Despacho
        fields = '__all__'

class CargaSerializer(serializers.ModelSerializer):
    cliente = ClienteSerializer(read_only=True)
    despacho = DespachoSerializer(read_only=True)
    cliente_id = serializers.IntegerField(write_only=True)
    despacho_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Carga
        fields = '__all__'
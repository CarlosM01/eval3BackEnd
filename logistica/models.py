from django.db import models

# Choices for enums
TIPO_TRANSPORTE_CHOICES = [
    ('aereo', 'Aéreo'),
    ('terrestre', 'Terrestre'),
    ('maritimo', 'Marítimo'),
]

ESTADO_AERONAVE_CHOICES = [
    ('disponible', 'Disponible'),
    ('en_mantenimiento', 'En Mantenimiento'),
    ('en_vuelo', 'En Vuelo'),
    ('fuera_de_servicio', 'Fuera de Servicio'),
]

ACTIVO_CHOICES = [
    ('activo', 'Activo'),
    ('inactivo', 'Inactivo'),
]

TIPO_VEHICULO_CHOICES = [
    ('camion', 'Camión'),
    ('furgon', 'Furgón'),
    ('bus', 'Bus'),
]

ESTADO_DESPACHO_CHOICES = [
    ('pending', 'Pendiente'),
    ('in_progress', 'En Progreso'),
    ('completed', 'Completado'),
]

class Ruta(models.Model):
    origen = models.CharField(max_length=255)
    destino = models.CharField(max_length=255)
    tipo_transporte = models.CharField(max_length=20, choices=TIPO_TRANSPORTE_CHOICES)
    distancia_km = models.FloatField()

    def __str__(self):
        return f"{self.origen} - {self.destino}"

class Cliente(models.Model):
    nombre = models.CharField(max_length=255)
    contacto = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre

class TipoAeronave(models.Model):
    nombre = models.CharField(max_length=255, unique=True)
    marca = models.CharField(max_length=255)
    modelo = models.CharField(max_length=255)
    capacidad_pasajeros = models.IntegerField()
    capacidad_carga_kg = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

class Aeronave(models.Model):
    matricula = models.CharField(max_length=255, unique=True)
    estado = models.CharField(max_length=20, choices=ESTADO_AERONAVE_CHOICES)
    tripulacion = models.IntegerField()
    anio_fabricacion = models.IntegerField()
    horas_vuelo = models.IntegerField()
    fecha_ultimo_mantenimiento = models.DateField()
    tipo_aeronave = models.ForeignKey(TipoAeronave, on_delete=models.CASCADE)
    activo = models.CharField(max_length=10, choices=ACTIVO_CHOICES)

    def __str__(self):
        return self.matricula

class Certificado(models.Model):
    nombre = models.CharField(max_length=255, unique=True)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre

class Piloto(models.Model):
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    rut = models.CharField(max_length=20, unique=True)
    activo = models.CharField(max_length=10, choices=ACTIVO_CHOICES)
    certificados = models.ManyToManyField(Certificado, through='PilotoCertificado')

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class PilotoCertificado(models.Model):
    piloto = models.ForeignKey(Piloto, on_delete=models.CASCADE)
    certificado = models.ForeignKey(Certificado, on_delete=models.CASCADE)
    fecha_obtencion = models.DateField()

    class Meta:
        unique_together = ('piloto', 'certificado')

    def __str__(self):
        return f"{self.piloto} - {self.certificado}"

class Conductor(models.Model):
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    rut = models.CharField(max_length=20, unique=True)
    activo = models.CharField(max_length=10, choices=ACTIVO_CHOICES)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Vehiculo(models.Model):
    patente = models.CharField(max_length=20, unique=True)
    tipo = models.CharField(max_length=20, choices=TIPO_VEHICULO_CHOICES)
    capacidad_carga_kg = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.CharField(max_length=10, choices=ACTIVO_CHOICES)

    def __str__(self):
        return self.patente

class Despacho(models.Model):
    fecha_despacho = models.DateTimeField()
    estado = models.CharField(max_length=20, choices=ESTADO_DESPACHO_CHOICES)
    costo_estimado = models.FloatField()
    hora_estimada_llegada = models.TimeField()
    notas = models.TextField(blank=True)
    conductor = models.ForeignKey(Conductor, on_delete=models.SET_NULL, null=True, blank=True)
    piloto = models.ForeignKey(Piloto, on_delete=models.SET_NULL, null=True, blank=True)
    aeronave = models.ForeignKey(Aeronave, on_delete=models.SET_NULL, null=True, blank=True)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True)
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE)

    def __str__(self):
        return f"Despacho {self.id} - {self.ruta}"

class Carga(models.Model):
    descripcion = models.TextField()
    peso_kg = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    despacho = models.ForeignKey(Despacho, on_delete=models.CASCADE)

    def __str__(self):
        return self.descripcion

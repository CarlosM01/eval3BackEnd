from django.core.management.base import BaseCommand
from django.utils import timezone
from logistica.models import (
    Ruta, Cliente, TipoAeronave, Aeronave, Certificado,
    Piloto, PilotoCertificado, Conductor, Vehiculo, Despacho, Carga
)
from datetime import date, datetime, time


class Command(BaseCommand):
    help = 'Carga datos de prueba en la base de datos'

    def handle(self, *args, **options):
        self.stdout.write('Cargando datos de prueba...')

        # Crear rutas
        rutas_data = [
            {'origen': 'Santiago', 'destino': 'Antofagasta', 'tipo_transporte': 'aereo', 'distancia_km': 1368.0},
            {'origen': 'Santiago', 'destino': 'Puerto Montt', 'tipo_transporte': 'aereo', 'distancia_km': 970.0},
            {'origen': 'Santiago', 'destino': 'Punta Arenas', 'tipo_transporte': 'aereo', 'distancia_km': 2477.0},
            {'origen': 'Santiago', 'destino': 'Iquique', 'tipo_transporte': 'terrestre', 'distancia_km': 1890.0},
            {'origen': 'Santiago', 'destino': 'Valparaíso', 'tipo_transporte': 'terrestre', 'distancia_km': 120.0},
        ]

        rutas = []
        for ruta_data in rutas_data:
            ruta, created = Ruta.objects.get_or_create(**ruta_data)
            rutas.append(ruta)
            if created:
                self.stdout.write(f'  ✓ Ruta creada: {ruta}')

        # Crear clientes
        clientes_data = [
            {'nombre': 'Empresa ABC Ltda.', 'contacto': 'contacto@abc.cl'},
            {'nombre': 'Comercial XYZ S.A.', 'contacto': 'ventas@xyz.cl'},
            {'nombre': 'Importadora Global', 'contacto': 'info@global.cl'},
            {'nombre': 'Distribuidora Nacional', 'contacto': 'admin@nacional.cl'},
            {'nombre': 'Transportes Express', 'contacto': 'logistica@express.cl'},
        ]

        clientes = []
        for cliente_data in clientes_data:
            cliente, created = Cliente.objects.get_or_create(**cliente_data)
            clientes.append(cliente)
            if created:
                self.stdout.write(f'  ✓ Cliente creado: {cliente}')

        # Crear tipos de aeronave
        tipos_aeronave_data = [
            {'nombre': 'Boeing 737-800', 'marca': 'Boeing', 'modelo': '737-800', 'capacidad_pasajeros': 189, 'capacidad_carga_kg': 23000.00},
            {'nombre': 'Airbus A320', 'marca': 'Airbus', 'modelo': 'A320', 'capacidad_pasajeros': 180, 'capacidad_carga_kg': 21000.00},
            {'nombre': 'Embraer E190', 'marca': 'Embraer', 'modelo': 'E190', 'capacidad_pasajeros': 114, 'capacidad_carga_kg': 13000.00},
        ]

        tipos_aeronave = []
        for tipo_data in tipos_aeronave_data:
            tipo, created = TipoAeronave.objects.get_or_create(**tipo_data)
            tipos_aeronave.append(tipo)
            if created:
                self.stdout.write(f'  ✓ Tipo de aeronave creado: {tipo}')

        # Crear aeronaves
        aeronaves_data = [
            {'matricula': 'CC-ABC', 'estado': 'disponible', 'tripulacion': 5, 'anio_fabricacion': 2018, 'horas_vuelo': 12500, 'fecha_ultimo_mantenimiento': date(2024, 10, 15), 'tipo_aeronave': tipos_aeronave[0], 'activo': 'activo'},
            {'matricula': 'CC-DEF', 'estado': 'en_mantenimiento', 'tripulacion': 4, 'anio_fabricacion': 2019, 'horas_vuelo': 9800, 'fecha_ultimo_mantenimiento': date(2024, 11, 1), 'tipo_aeronave': tipos_aeronave[1], 'activo': 'activo'},
            {'matricula': 'CC-GHI', 'estado': 'disponible', 'tripulacion': 3, 'anio_fabricacion': 2020, 'horas_vuelo': 7500, 'fecha_ultimo_mantenimiento': date(2024, 9, 20), 'tipo_aeronave': tipos_aeronave[2], 'activo': 'activo'},
        ]

        aeronaves = []
        for aeronave_data in aeronaves_data:
            aeronave, created = Aeronave.objects.get_or_create(**aeronave_data)
            aeronaves.append(aeronave)
            if created:
                self.stdout.write(f'  ✓ Aeronave creada: {aeronave}')

        # Crear certificados
        certificados_data = [
            {'nombre': 'Certificado de Piloto Comercial', 'descripcion': 'Certificación básica para pilotos comerciales'},
            {'nombre': 'Certificado de Seguridad Aérea', 'descripcion': 'Certificación de procedimientos de seguridad'},
            {'nombre': 'Certificado de Transporte de Carga', 'descripcion': 'Especialización en transporte de carga aérea'},
            {'nombre': 'Licencia de Conductor Profesional', 'descripcion': 'Licencia para conductores de vehículos pesados'},
            {'nombre': 'Certificado de Manejo Defensivo', 'descripcion': 'Entrenamiento en conducción defensiva'},
        ]

        certificados = []
        for cert_data in certificados_data:
            cert, created = Certificado.objects.get_or_create(**cert_data)
            certificados.append(cert)
            if created:
                self.stdout.write(f'  ✓ Certificado creado: {cert}')

        # Crear pilotos
        pilotos_data = [
            {'nombre': 'Juan', 'apellido': 'Pérez', 'rut': '12.345.678-9', 'activo': 'activo'},
            {'nombre': 'María', 'apellido': 'González', 'rut': '15.234.567-8', 'activo': 'activo'},
            {'nombre': 'Carlos', 'apellido': 'Rodríguez', 'rut': '18.765.432-1', 'activo': 'activo'},
        ]

        pilotos = []
        for piloto_data in pilotos_data:
            piloto, created = Piloto.objects.get_or_create(**piloto_data)
            pilotos.append(piloto)
            if created:
                self.stdout.write(f'  ✓ Piloto creado: {piloto}')

        # Crear certificados de pilotos
        piloto_certificados_data = [
            {'piloto': pilotos[0], 'certificado': certificados[0], 'fecha_obtencion': date(2020, 5, 15)},
            {'piloto': pilotos[0], 'certificado': certificados[1], 'fecha_obtencion': date(2021, 3, 10)},
            {'piloto': pilotos[1], 'certificado': certificados[0], 'fecha_obtencion': date(2019, 8, 22)},
            {'piloto': pilotos[1], 'certificado': certificados[2], 'fecha_obtencion': date(2022, 1, 5)},
            {'piloto': pilotos[2], 'certificado': certificados[0], 'fecha_obtencion': date(2021, 11, 30)},
        ]

        for pc_data in piloto_certificados_data:
            pc, created = PilotoCertificado.objects.get_or_create(**pc_data)
            if created:
                self.stdout.write(f'  ✓ Certificado de piloto creado: {pc}')

        # Crear conductores
        conductores_data = [
            {'nombre': 'Pedro', 'apellido': 'Martínez', 'rut': '11.111.111-1', 'activo': 'activo'},
            {'nombre': 'Ana', 'apellido': 'López', 'rut': '22.222.222-2', 'activo': 'activo'},
            {'nombre': 'Luis', 'apellido': 'Hernández', 'rut': '33.333.333-3', 'activo': 'activo'},
        ]

        conductores = []
        for conductor_data in conductores_data:
            conductor, created = Conductor.objects.get_or_create(**conductor_data)
            conductores.append(conductor)
            if created:
                self.stdout.write(f'  ✓ Conductor creado: {conductor}')

        # Crear vehículos
        vehiculos_data = [
            {'patente': 'AB-CD-12', 'tipo': 'camion', 'capacidad_carga_kg': 15000.00, 'activo': 'activo'},
            {'patente': 'EF-GH-34', 'tipo': 'furgon', 'capacidad_carga_kg': 3000.00, 'activo': 'activo'},
            {'patente': 'IJ-KL-56', 'tipo': 'bus', 'capacidad_carga_kg': 5000.00, 'activo': 'activo'},
        ]

        vehiculos = []
        for vehiculo_data in vehiculos_data:
            vehiculo, created = Vehiculo.objects.get_or_create(**vehiculo_data)
            vehiculos.append(vehiculo)
            if created:
                self.stdout.write(f'  ✓ Vehículo creado: {vehiculo}')

        # Crear despachos
        despachos_data = [
            {'fecha_despacho': timezone.now(), 'estado': 'completed', 'costo_estimado': 2500.00, 'hora_estimada_llegada': time(14, 30), 'notas': 'Entrega exitosa', 'conductor': conductores[0], 'piloto': pilotos[0], 'aeronave': aeronaves[0], 'vehiculo': None, 'ruta': rutas[0]},
            {'fecha_despacho': timezone.now(), 'estado': 'in_progress', 'costo_estimado': 1800.00, 'hora_estimada_llegada': time(16, 45), 'notas': 'En tránsito', 'conductor': conductores[1], 'piloto': None, 'aeronave': None, 'vehiculo': vehiculos[0], 'ruta': rutas[3]},
            {'fecha_despacho': timezone.now(), 'estado': 'pending', 'costo_estimado': 3200.00, 'hora_estimada_llegada': time(12, 15), 'notas': 'Pendiente de asignación', 'conductor': None, 'piloto': pilotos[1], 'aeronave': aeronaves[1], 'vehiculo': None, 'ruta': rutas[1]},
        ]

        despachos = []
        for despacho_data in despachos_data:
            despacho, created = Despacho.objects.get_or_create(**despacho_data)
            despachos.append(despacho)
            if created:
                self.stdout.write(f'  ✓ Despacho creado: {despacho}')

        # Crear cargas
        cargas_data = [
            {'descripcion': 'Electrónicos y componentes', 'peso_kg': 500.00, 'tipo': 'Electrónica', 'valor': 15000.00, 'cliente': clientes[0], 'despacho': despachos[0]},
            {'descripcion': 'Ropa y textiles', 'peso_kg': 200.00, 'tipo': 'Textil', 'valor': 8000.00, 'cliente': clientes[1], 'despacho': despachos[1]},
            {'descripcion': 'Alimentos perecederos', 'peso_kg': 300.00, 'tipo': 'Alimentos', 'valor': 12000.00, 'cliente': clientes[2], 'despacho': despachos[2]},
            {'descripcion': 'Maquinaria industrial', 'peso_kg': 1500.00, 'tipo': 'Maquinaria', 'valor': 45000.00, 'cliente': clientes[3], 'despacho': despachos[0]},
            {'descripcion': 'Productos farmacéuticos', 'peso_kg': 100.00, 'tipo': 'Farmacéutico', 'valor': 25000.00, 'cliente': clientes[4], 'despacho': despachos[1]},
        ]

        for carga_data in cargas_data:
            carga, created = Carga.objects.get_or_create(**carga_data)
            if created:
                self.stdout.write(f'  ✓ Carga creada: {carga}')

        self.stdout.write(self.style.SUCCESS('¡Datos de prueba cargados exitosamente!'))
        self.stdout.write('Resumen:')
        self.stdout.write(f'  - Rutas: {Ruta.objects.count()}')
        self.stdout.write(f'  - Clientes: {Cliente.objects.count()}')
        self.stdout.write(f'  - Tipos de aeronave: {TipoAeronave.objects.count()}')
        self.stdout.write(f'  - Aeronaves: {Aeronave.objects.count()}')
        self.stdout.write(f'  - Certificados: {Certificado.objects.count()}')
        self.stdout.write(f'  - Pilotos: {Piloto.objects.count()}')
        self.stdout.write(f'  - Certificados de pilotos: {PilotoCertificado.objects.count()}')
        self.stdout.write(f'  - Conductores: {Conductor.objects.count()}')
        self.stdout.write(f'  - Vehículos: {Vehiculo.objects.count()}')
        self.stdout.write(f'  - Despachos: {Despacho.objects.count()}')
        self.stdout.write(f'  - Cargas: {Carga.objects.count()}')
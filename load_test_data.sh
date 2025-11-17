#!/bin/bash

# Script para cargar datos de prueba
echo "Cargando datos de prueba en la base de datos..."

# Activar entorno virtual
source venv/bin/activate

# Ejecutar comando de Django
./venv/bin/python manage.py load_test_data

echo "¡Datos de prueba cargados exitosamente!"
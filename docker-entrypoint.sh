#!/bin/bash

# Esperar a que la base de datos esté lista
if [ "$DATABASE_URL" ]; then
    echo "Verificando conexión a base de datos..."
    echo "DATABASE_URL: $DATABASE_URL"

    # Extraer información de conexión de DATABASE_URL
    # Formato esperado: postgresql://user:pass@host:port/db
    DB_HOST=$(echo $DATABASE_URL | sed -n 's|.*@\([^:]*\):\([0-9]*\)/.*|\1|p')
    DB_PORT=$(echo $DATABASE_URL | sed -n 's|.*@\([^:]*\):\([0-9]*\)/.*|\2|p')

    echo "Host detectado: $DB_HOST"
    echo "Puerto detectado: $DB_PORT"

    if [ -n "$DB_HOST" ] && [ -n "$DB_PORT" ]; then
        echo "Esperando conexión de red a $DB_HOST:$DB_PORT..."

        # Intentar conexión de red con timeout
        timeout=60
        counter=0
        while ! nc -z $DB_HOST $DB_PORT 2>/dev/null; do
            counter=$((counter + 1))
            if [ $counter -ge $timeout ]; then
                echo "Timeout esperando conexión de red a PostgreSQL"
                break
            fi
            echo "Base de datos no responde en red (intento $counter/$timeout), esperando..."
            sleep 2
        done

        if nc -z $DB_HOST $DB_PORT 2>/dev/null; then
            echo "✓ Conexión de red a PostgreSQL establecida!"
        else
            echo "⚠ No se pudo establecer conexión de red, pero continuando..."
        fi

        # Verificar que PostgreSQL esté listo para consultas
        echo "Verificando que PostgreSQL esté listo para consultas..."
        max_attempts=30
        attempt=1
        while ! python manage.py dbshell --command="SELECT 1;" >/dev/null 2>&1; do
            if [ $attempt -ge $max_attempts ]; then
                echo "Error: No se pudo conectar a PostgreSQL después de $max_attempts intentos"
                echo "Continuando de todas formas..."
                break
            fi
            echo "PostgreSQL no está listo para consultas (intento $attempt/$max_attempts), esperando..."
            sleep 2
            attempt=$((attempt + 1))
        done

        if [ $attempt -lt $max_attempts ]; then
            echo "✓ Base de datos PostgreSQL está lista y funcionando!"
        fi
    else
        echo "No se pudo extraer host/port de DATABASE_URL, omitiendo verificación de conectividad"
        echo "Verificando directamente con Django..."
        if python manage.py dbshell --command="SELECT 1;" >/dev/null 2>&1; then
            echo "✓ Conexión a base de datos exitosa"
        else
            echo "⚠ No se pudo verificar conexión a base de datos"
        fi
    fi
else
    echo "No se configuró DATABASE_URL, omitiendo verificación de base de datos"
fi

# Ejecutar migraciones
echo "Ejecutando migraciones..."
python manage.py migrate --noinput

# Crear superusuario si no existe
echo "Verificando superusuario..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superusuario creado: admin/admin123')
else:
    print('Superusuario ya existe')
"

# Cargar datos de prueba si se solicita
if [ "$LOAD_TEST_DATA" = "true" ]; then
    echo "Cargando datos de prueba..."
    python manage.py load_test_data
fi

# Recopilar archivos estáticos
echo "Recopilando archivos estáticos..."
python manage.py collectstatic --noinput --clear

echo "Inicialización completada!"

# Ejecutar el comando original
exec "$@"
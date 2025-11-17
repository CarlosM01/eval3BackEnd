# API de Logística de Transporte

Sistema de gestión logística de transporte con API REST, autenticación JWT y documentación Swagger.

## 🚀 Características

- ✅ API REST completa con Django REST Framework
- ✅ Autenticación JWT con tokens de acceso y refresh
- ✅ Protección de vistas críticas con permisos
- ✅ Filtros y búsquedas avanzadas
- ✅ Documentación interactiva con Swagger UI
- ✅ Frontend de demostración con Bootstrap
- ✅ Servidor de producción con Gunicorn
- ✅ Datos de prueba incluidos

## 📋 Requisitos

- Python 3.12+
- Virtualenv

## 🛠️ Instalación y Configuración

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd api_logistica_transporte
```

### 2. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Aplicar migraciones
```bash
python manage.py migrate
```

### 5. Crear superusuario
```bash
python manage.py createsuperuser
```

### 6. Cargar datos de prueba (opcional)
```bash
./load_test_data.sh
# o
python manage.py load_test_data
```

## 🚀 Ejecución

### Desarrollo Local
```bash
python manage.py runserver
```

### Con Docker (Recomendado)

#### Desarrollo
```bash
# Construir y ejecutar
docker-compose up --build

# Ejecutar en segundo plano
docker-compose up -d --build

# Ver logs
docker-compose logs -f web
```

#### Producción
```bash
# Copiar archivo de variables de entorno
cp .env.example .env

# Editar .env con tus valores reales
nano .env

# Construir y ejecutar
docker-compose -f docker-compose.prod.yml up --build

# Ejecutar en segundo plano
docker-compose -f docker-compose.prod.yml up -d --build

# Ver logs
docker-compose -f docker-compose.prod.yml logs -f
```

#### Comandos Útiles con Docker
```bash
# Ejecutar migraciones
docker-compose exec web python manage.py migrate

# Crear superusuario
docker-compose exec web python manage.py createsuperuser

# Cargar datos de prueba
docker-compose exec web python manage.py load_test_data

# Ejecutar shell de Django
docker-compose exec web python manage.py shell

# Ver logs de Nginx
docker-compose -f docker-compose.prod.yml logs -f nginx

# Detener servicios
docker-compose down
```

### Producción con Gunicorn (sin Docker)
```bash
./run_gunicorn.sh
```

## 📖 Documentación de la API

### Endpoints principales

- **Frontend de demostración**: `http://localhost:8000/`
- **API Base**: `http://localhost:8000/api/`
- **Documentación Swagger**: `http://localhost:8000/api/schema/swagger-ui/`
- **Documentación ReDoc**: `http://localhost:8000/api/schema/redoc/`
- **Panel de administración**: `http://localhost:8000/admin/`

### Autenticación

1. **Login**: `POST /api/login/`
   ```json
   {
     "username": "admin",
     "password": "tu_password"
   }
   ```

2. **Usar token**: Incluir en headers
   ```
   Authorization: Bearer <access_token>
   ```

3. **Refresh token**: `POST /api/refresh/`
   ```json
   {
     "refresh": "<refresh_token>"
   }
   ```

### Endpoints disponibles

#### Públicos (sin autenticación)
- `GET /api/rutas/` - Lista de rutas
- `GET /api/clientes/` - Lista de clientes
- `GET /api/tipos-aeronave/` - Tipos de aeronave
- `GET /api/certificados/` - Certificados disponibles

#### Protegidos (requieren JWT)
- `GET /api/aeronaves/` - Lista de aeronaves
- `GET /api/pilotos/` - Lista de pilotos
- `GET /api/conductores/` - Lista de conductores
- `GET /api/vehiculos/` - Lista de vehículos
- `GET /api/despachos/` - Lista de despachos
- `GET /api/cargas/` - Lista de cargas

### Filtros y búsquedas

Todos los endpoints soportan:
- **Búsqueda**: `?search=query`
- **Ordenamiento**: `?ordering=campo`
- **Filtros específicos** por campo

Ejemplos:
```
GET /api/rutas/?tipo_transporte=aereo
GET /api/aeronaves/?estado=disponible
GET /api/pilotos/?search=Juan
GET /api/despachos/?ordering=fecha_despacho
```

## 🧪 Pruebas

### Con REST Client (VS Code)
Usa el archivo `test_api.http` incluido para probar todos los endpoints.

### Con curl
```bash
# Login
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Usar API con token
curl -H "Authorization: Bearer <token>" \
  http://localhost:8000/api/aeronaves/
```

### Verificar Base de Datos
```bash
# Conectar a PostgreSQL
psql postgresql://usuario:password@host:5432/dbname

# Ver tablas
\dt

# Ver datos de una tabla
SELECT * FROM logistica_ruta LIMIT 5;
```

## 🐳 Docker

### Archivos de Configuración
- **`Dockerfile`** - Imagen de la aplicación Django
- **`docker-compose.yml`** - Configuración para desarrollo
- **`docker-compose.prod.yml`** - Configuración para producción con Nginx
- **`nginx/nginx.conf`** - Configuración del proxy reverso
- **`docker-entrypoint.sh`** - Script de inicialización
- **`.dockerignore`** - Archivos excluidos del build
- **`.env.example`** - Variables de entorno de ejemplo

### Servicios Incluidos
- **Web**: Aplicación Django con Gunicorn
- **Nginx**: Proxy reverso y servidor de archivos estáticos
- **PostgreSQL**: Base de datos (opcional, configurable)
- **Redis**: Cache y sesiones (opcional)

### Variables de Entorno
```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Configurar según tu entorno
DEBUG=False
SECRET_KEY=tu-clave-secreta
ALLOWED_HOSTS=tu-dominio.com
DATABASE_URL=postgresql://usuario_db:password_db@ip_maquina_postgres:5432/nombre_base_datos
LOAD_TEST_DATA=false  # Solo para desarrollo
```

### Configuración de PostgreSQL Externa

#### Opción 1: Usar script automatizado (Recomendado)
```bash
# Copiar script a la máquina PostgreSQL
scp setup_postgres.sh ec2-user@ip-maquina-postgres:/home/ec2-user/

# Ejecutar script (como root)
ssh ec2-user@ip-maquina-postgres
sudo ./setup_postgres.sh
```

#### Opción 2: Configuración manual
```bash
# En la máquina PostgreSQL
sudo yum install postgresql15-server postgresql15-contrib
sudo postgresql-setup initdb
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Crear usuario y base de datos
sudo -u postgres psql
CREATE USER logistica_user WITH PASSWORD 'tu_password_seguro';
CREATE DATABASE logistica_db OWNER logistica_user;
GRANT ALL PRIVILEGES ON DATABASE logistica_db TO logistica_user;
ALTER USER logistica_user CREATEDB;
\q

# Configurar acceso remoto (si es necesario)
# Editar /var/lib/pgsql/15/data/pg_hba.conf y postgresql.conf
sudo systemctl restart postgresql
```

#### Configurar Security Groups en AWS
Asegúrate de que el Security Group de PostgreSQL permita conexiones desde la IP de la máquina Django al puerto 5432.

#### Actualizar variables de entorno
```bash
# En tu archivo .env
DATABASE_URL=postgresql://logistica_user:tu_password_seguro@ip_maquina_postgres:5432/logistica_db
```

## 📁 Estructura del proyecto

```
api_logistica_transporte/
├── api_logistica_transporte/     # Configuración principal
├── logistica/                    # App principal
│   ├── models.py                 # Modelos de datos
│   ├── views.py                  # Vistas API
│   ├── serializers.py            # Serializers
│   ├── urls.py                   # URLs de la app
│   ├── admin.py                  # Configuración admin
│   └── management/commands/      # Comandos personalizados
├── templates/                    # Plantillas HTML
├── static/                       # Archivos estáticos
├── docker/                       # Configuración Docker
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── docker-compose.prod.yml
│   ├── nginx.conf
│   └── docker-entrypoint.sh
├── test_api.http                 # Archivo de pruebas REST
├── run_gunicorn.sh              # Script de producción
├── load_test_data.sh            # Script de datos de prueba
├── setup_postgres.sh            # Script de configuración PostgreSQL
├── .env.example                 # Variables de entorno
├── .dockerignore                # Archivos excluidos de Docker
├── Dockerfile                   # Imagen Docker
├── docker-compose.yml           # Docker desarrollo
├── docker-compose.prod.yml      # Docker producción
├── docker-entrypoint.sh         # Script de inicialización Docker
└── requirements.txt             # Dependencias
```

## 🔧 Tecnologías utilizadas

- **Backend**: Django 5.2 + Django REST Framework
- **Autenticación**: JWT (djangorestframework-simplejwt)
- **Documentación**: DRF Spectacular (Swagger/OpenAPI)
- **Base de datos**: SQLite (desarrollo)
- **Servidor**: Gunicorn (producción)
- **Frontend**: HTML5 + Bootstrap 5 + JavaScript
- **Filtros**: django-filter

## 📝 Notas importantes

- Para producción, cambiar `DEBUG = False` y configurar variables de entorno
- Los tokens JWT expiran, usar refresh tokens para renovar
- El frontend de demostración muestra la diferencia entre endpoints públicos y protegidos
- Los datos de prueba incluyen ejemplos realistas de logística de transporte

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.
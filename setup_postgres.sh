#!/bin/bash

# Script para configurar PostgreSQL en una máquina EC2
# Ejecutar como root o con sudo

echo "Configurando PostgreSQL..."

# Instalar PostgreSQL
yum install -y postgresql15-server postgresql15-contrib

# Inicializar base de datos
postgresql-setup initdb

# Iniciar y habilitar servicio
systemctl start postgresql
systemctl enable postgresql

# Configurar usuario y base de datos
sudo -u postgres psql << EOF
CREATE USER logistica_user WITH PASSWORD 'logistica_password_secure_2024';
CREATE DATABASE logistica_db OWNER logistica_user;
GRANT ALL PRIVILEGES ON DATABASE logistica_db TO logistica_user;
ALTER USER logistica_user CREATEDB;
EOF

# Configurar acceso remoto (opcional - descomentar si necesitas acceso remoto)
# echo "host    all             all             0.0.0.0/0               md5" >> /var/lib/pgsql/15/data/pg_hba.conf
# sed -i "s/#listen_addresses = 'localhost'/listen_addresses = '*'/g" /var/lib/pgsql/15/data/postgresql.conf

# Reiniciar servicio
systemctl restart postgresql

echo "PostgreSQL configurado exitosamente!"
echo "Usuario: logistica_user"
echo "Base de datos: logistica_db"
echo "Contraseña: logistica_password_secure_2024"
echo ""
echo "Para conectar desde otra máquina:"
echo "DATABASE_URL=postgresql://logistica_user:logistica_password_secure_2024@IP_MAQUINA_POSTGRES:5432/logistica_db"
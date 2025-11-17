# Gunicorn configuration file
import multiprocessing

# Server socket
bind = "0.0.0.0:8000"
backlog = 2048

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2

# Restart workers after this many requests, default 0
max_requests = 1000
max_requests_jitter = 50

# Logging
loglevel = 'info'
accesslog = "-"
errorlog = "-"

# Process naming
proc_name = 'api_logistica_transporte'

# Server mechanics
daemon = False
pidfile = '/tmp/gunicorn.pid'
user = None
group = None
tmp_upload_dir = None

# Application
wsgi_module = "api_logistica_transporte.wsgi:application"
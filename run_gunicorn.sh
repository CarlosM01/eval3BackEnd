#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Set environment variables for production
export DJANGO_SETTINGS_MODULE=api_logistica_transporte.settings
export DEBUG=False
export ALLOWED_HOSTS=localhost,127.0.0.1

# Run gunicorn
./venv/bin/gunicorn --config gunicorn.conf.py
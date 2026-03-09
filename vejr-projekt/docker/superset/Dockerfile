FROM python:3.9-slim-bullseye

WORKDIR /app

# Systemafhængigheder (inkl. PostgreSQL og krypto)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    libssl-dev \
    libffi-dev \
    libsasl2-dev \
    libldap2-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Installer Superset 3.0.0
RUN pip install --no-cache-dir apache-superset==3.1.3

# Konfiguration
ENV SUPERSET_CONFIG_PATH=/app/pythonpath/superset_config.py
RUN mkdir -p /app/pythonpath
COPY dockersuperset_config.py /app/pythonpath/superset_config.py

# Init-script (forenklet)
COPY docker-init.sh /app/docker/docker-init.sh
RUN chmod +x /app/docker/docker-init.sh

# Port
EXPOSE 8088

# Standard start
CMD ["gunicorn", "--bind", "0.0.0.0:8088", "--workers", "4", "--worker-class", "gthread", "--threads", "20", "--timeout", "60", "--keep-alive", "60", "superset:app"]
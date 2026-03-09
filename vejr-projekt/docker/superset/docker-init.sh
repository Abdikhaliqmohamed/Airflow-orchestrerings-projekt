#!/bin/bash
set -e

# Opret admin-bruger (fejler ikke hvis den allerede findes)
superset fab create-admin \
    --username admin \
    --firstname Superset \
    --lastname Admin \
    --email admin@superset.com \
    --password admin || true

# Kør database-migration
superset db upgrade

# Initialiser Superset (roller, tilladelser)
superset init

# Valgfrit: Indlæs eksempler
# superset load_examples
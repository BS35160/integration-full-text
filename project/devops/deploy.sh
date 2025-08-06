#!/usr/bin/env bash

set -e

echo "=== Activation de l'environnement virtuel ==="
source .venv/bin/activate

echo "=== Vérification de la connexion PostgreSQL ==="
PGPASSWORD=$PGPASSWORD psql -h $PGHOST -U $PGUSER -d $PGDATABASE -c '\dt' > /dev/null

echo "=== Application du schéma SQL ==="
psql -h $PGHOST -U $PGUSER -d $PGDATABASE -f sql/01_schema.sql

echo "=== scraping (wget) ==="
bash scripts/01_scrap.sh

echo "=== Import HTML dans PostgreSQL ==="
python scripts/02_import.py

echo "=== Vectorisation ==="
python scripts/03_embed.py

echo "=== POC ==="
python scripts/04_query_keywords.py "mobilité durable" chunks 5

echo "=== Déploiement terminé ==="
# Makefile – Automatisation des tâches pour un projet de vectorisation sémantique de pages HTML
# -------------------------------------------------------------------------------
# Ce fichier permet d’exécuter rapidement les tâches principales du projet via des commandes standardisées.
# Usage :
#   make install      ? Installe les dépendances en mode production
#   make dev          ? Installe les dépendances de développement
#   make run-clean    ? Exécute l'import des fichiers HTML en base (02_import.py)
#   make run-embed    ? Lance le calcul des embeddings sur les chunks (03_embed.py)
#   make run-query    ? Exécute une recherche sémantique vectorielle (04_query.py)
#   make format       ? Formate automatiquement le code Python (via black)
#   make clean        ? Supprime les artefacts locaux (venv, caches, etc.)

# .PHONY indique que les cibles ne sont pas des fichiers à créer mais des actions à exécuter
.PHONY: install dev run-clean run-embed run-query format clean

install:
	@echo "Installation (prod)…"
	# Création d’un environnement virtuel Python
	python3 -m venv .venv
	# Activation du venv et installation des dépendances figées (production)
	. .venv/bin/activate && pip install -r requirements.txt

dev:
	@echo "Installation (développement)…"
	# Création d’un environnement virtuel Python
	python3 -m venv .venv
	# Activation du venv et installation des dépendances de développement
	. .venv/bin/activate && pip install -r requirements-dev.txt

run-clean:
	@echo "Import HTML vers PostgreSQL…"
	# Lance le script d’import des fichiers HTML (sans embeddings)
	. .venv/bin/activate && python3 scripts/02_import.py

run-embed:
	@echo "Vectorisation par Camembert…"
	# Lance le calcul des embeddings Camembert sur les chunks
	. .venv/bin/activate && python3 scripts/03_embed.py

run-query:
	@echo "Requête sémantique…"
	# Exécute une recherche vectorielle dans les embeddings
	. .venv/bin/activate && python3 scripts/04_query.py

format:
	@echo "Formatage automatique (Black)…"
	# Reformate les fichiers Python avec la convention black
	black scripts/

clean:
	@echo "Nettoyage…"
	# Supprime l’environnement virtuel, les caches Python, et les fichiers temporaires
	rm -rf .venv __pycache__ *.pyc .mypy_cache .pytest_cache .DS_Store


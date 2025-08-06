#!/usr/bin/env bash
set -e # Stoppe le script immédiatement en cas d'erreur (fail-fast)

ENV="${ENV:-dev}" # Initialisation de la variable ENV (dev par défaut)
echo "Environnement d’installation : $ENV"
echo "ENV=$ENV" > .env # Export dans .env (pour les scripts Python)
echo "Mise à jour des paquets système..."
sudo apt-get update && sudo apt-get upgrade -y && sudo apt-get install -y python3-venv python3-pip libpq-dev
cd ~/Integration_full_text/project # racine projet
# Réinitialisation complète du venv si demandé
if [ "$RESET_VENV" = "1" ]; then
    echo "Suppression de l’environnement virtuel existant..."
    rm -rf .venv
fi
# Création du venv s’il n’existe pas
if [ ! -d ".venv" ]; then
    echo "Création de l’environnement virtuel Python (.venv)..."
    python3 -m venv .venv
fi
# Activation de l’environnement virtuel
echo "Activation du venv..."
source .venv/bin/activate # à partir de là, on est dans le venv (jusqu'à la fin de ce script!)
# Mise à jour de pip et installation de pip-tools
pip install --upgrade pip pip-tools
# Compilation et installation des dépendances Python
echo "Installation des dépendances de production..."
pip-compile ./devops/requirements.in --output-file ./devops/requirements.txt
pip install -r                                     ./devops/requirements.txt
if [ "$ENV" = "dev" ]; then
    echo "Installation des dépendances de développement..."
    pip-compile ./devops/requirements-dev.in --output-file ./devops/requirements-dev.txt
    pip install -r                                         ./devops/requirements-dev.txt
fi
echo "Installation terminée. ENV=$ENV"
echo "Activez votre environnement avec : source .venv/bin/activate"
#Affiche versions pour vérification
python --version
pip --version

## Description
Chaîne complète pour :
- Scraper des pages web
- Extraire et vectoriser le texte (Camembert-large)
- Stocker les données et embeddings dans PostgreSQL + pgvector
- Effectuer des recherches sémantiques par similarité vectorielle

## ✅ Fonctionnalités principales
- Scraping local de pages web.
- Extraction propre du texte (via BeautifulSoup).
- Découpage en **paragraphes (chunks)** et insertion PostgreSQL.
- Vectorisation avec **CamemBERT-large** (embeddings 1024 dim.).
- Requêtes sémantiques vectorielles (via pgvector).
- Interrogation par :
  - Similarité sur chunks (précis)
  - Similarité globale sur la page entière (fallback)
  - Regroupement des pages liées à des chunks proches

## 📂 Structure du projet
project/
├── scripts/
│   ├── 02_import_refined.py
│   ├── 03_embed_refined.py
│   ├── query_keywords.py
│   └── common/
│       ├── db.py
│       ├── model.py
│       ├── utils.py
│       └── __init__.py
├── sql/
│   └── 01_schema.sql
├── requirements.in
├── requirements.txt
├── .env.example
├── Makefile
├── Makefile.dev
├── Makefile.test
└── doc/
    ├── CHECKLIST.md
    ├── CHECKLIST.html
    ├── CHECKLIST.docx
    └── pipeline_diagram.png

## 📚 Technologies utilisées
- **wget** pour le scraping récursif
- **BeautifulSoup** pour l’extraction du texte HTML
- **CamemBERT** (`transformers`, `torch`) pour l'embedding
- **PostgreSQL** + **pgvector** pour le stockage et la recherche vectorielle
- **psycopg2**, **pgvector**, **dotenv** côté Python

## ⚙️ Prérequis système
- Python ≥ 3.9
- PostgreSQL ≥ 15 avec extension `pgvector`
- Outils de base : `wget`, `pip`, `venv`
- Système : Linux/Debian recommandé
- PostgreSQL ≥ 15 avec extension pgvector
- Python 3.9+

## 🔐 Configuration via .env

Créer un fichier `.env` à la racine :

```env
# Connexion PostgreSQL
PGHOST=localhost
PGDATABASE=nom_base
PGUSER=utilisateur
PGPASSWORD=motdepasse
PGPORT=5432
# Environnement (utilisé pour changer de config selon DEV/PROD)
ENV=DEV
# Répertoire de données (racine du scrap HTML)
DATA_DIR=pages
```
## Notes Importantes
- Régénérer les index IVFFlat après des batchs massifs
- Embeddings recalculés si le texte change (embedding=NULL)
- Optimiser les paramètres ivfflat (lists) selon la volumétrie
---

## Installation & Setup
```bash
sudo apt update && sudo apt install -y python3-venv python3-pip libpq-dev
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
psql -U <user> -d <db> -f sql/01_schema.sql
```
Cela va :
- Mettre à jour le système
- Créer un venv `.venv`
- Installer toutes les dépendances Python en versions contrôlées

## chmod +x install.sh ; ./install.sh #caduque?

## 🔁 Mise à jour des dépendances
Le fichier `requirements.in` liste les dépendances **principales**.  
Pour verrouiller les versions après mise à jour contrôlée :
```bash
pip-compile requirements.in --output-file requirements.txt
```

## 🧪 Environnement de développement
Vous pouvez aussi générer un fichier `requirements-dev.txt` (si besoin d’outils linters, debug, etc.) via :
```bash
pip-compile requirements-dev.in --output-file requirements-dev.txt
```

## 📦 Déroulement complet

```bash
# 1. Scraper les pages web
./scripts/01_scrap.sh

# 2. Extraire le texte + insérer en DB
.venv/bin/python scripts/02_import.py

# 3. Calculer les embeddings CamemBERT
.venv/bin/python scripts/03_embed.py

# 4. Rechercher via une requête utilisateur
.venv/bin/python scripts/04_search.py
- Recherche vectorielle : `python scripts/query_keywords.py "keywords" chunks|services 5`

```

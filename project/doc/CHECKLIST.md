# 📦 Checklist de Livraison Projet RAG PostgreSQL (Camembert)

## 1. Structure du Projet
```
project/
├── scripts/
│   ├── 02_import_refined.py         # Importation HTML → DB (services & chunks)
│   ├── 03_embed_refined.py          # Calcul des embeddings et mise à jour DB
│   ├── query_keywords.py            # Recherche vectorielle dans la base
│   └── common/
│       ├── db.py                    # Connexion PostgreSQL avec pgvector
│       ├── model.py                 # Chargement et inférence Camembert
│       ├── utils.py                 # Fonctions utilitaires (batchs, deletes…)
│       └── __init__.py              # Init du module
├── sql/
│   └── 01_schema.sql                # Script de création des tables/index
├── requirements.in                  # Liste des dépendances à verrouiller
├── requirements.txt                 # Versions verrouillées (générées par pip-compile)
├── .env.example                     # Exemple de configuration d'environnement
├── Makefile                         # Commandes standards (prod)
├── Makefile.dev                     # Commandes pour le développement
├── Makefile.test                    # Commandes pour les tests
└── README.md                        # Documentation principale
```

## 2. Pré-requis Techniques
- PostgreSQL ≥ 15 avec extension pgvector installée.
- Python 3.9+ avec accès à internet (pour la première exécution des modèles HuggingFace).
- Système Linux/MacOS (ou WSL sous Windows pour les scripts bash).

## 3. Variables d’Environnement (.env)
Copier `.env.example` → `.env` et adapter :
```
PGHOST=localhost
PGDATABASE=ma_base
PGUSER=mon_user
PGPASSWORD=mon_password
PGPORT=5432
DATA_DIR=pages
ENV=prod
DEBUG=0
```

## 4. Installation & Setup
```bash
# Mise à jour des paquets système
sudo apt update && sudo apt install -y python3-venv python3-pip libpq-dev

# Création d’un environnement Python isolé
python3 -m venv .venv
source .venv/bin/activate

# Installation des dépendances (versions verrouillées)
pip install --upgrade pip
pip install -r requirements.txt

# Création des tables et index
psql -U <user> -d <db> -f sql/01_schema.sql
```

## 5. Usage des Scripts
### Import des pages HTML
```bash
python scripts/02_import_refined.py
```
→ Charge les fichiers HTML, extrait le texte, découpe en chunks et insère dans PostgreSQL.

### Vectorisation des données (services + chunks)
```bash
python scripts/03_embed_refined.py
```
→ Calcule les embeddings pour tous les contenus sans vecteurs.

### Recherche vectorielle sur des mots-clés
```bash
python scripts/query_keywords.py "mobilité durable" chunks 5
```
→ Recherche les 5 chunks les plus proches de la requête donnée.

## 6. Fichiers SQL
- `sql/01_schema.sql` : Crée les tables `services`, `chunks` et leurs index vectoriels.

## 7. Points de Surveillance
- ⚠️ La taille des embeddings (1024 dimensions) doit rester cohérente avec Camembert.
- ⚠️ Bien régénérer les index IVFFlat après insertion massive.
- ⚠️ Les embeddings sont recalculés si le contenu textuel change (embedding = NULL).

## 8. Bonnes Pratiques
- Gérer les credentials via variables d’environnement et `.env` ignoré dans Git.
- Toujours valider les performances de recherche après chaque volume > 10k vecteurs (ajuster ivfflat lists).
- Scripts testés pour un usage batchable (crontab, workflows CI/CD).
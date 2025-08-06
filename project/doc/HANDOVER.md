# 📖 Guide de Passation - Projet RAG PostgreSQL (Camembert)

## Objectif du Projet
Ce projet implémente une chaîne complète pour :
- Scraper des pages web
- Extraire et vectoriser le contenu textuel (via Camembert)
- Stocker et indexer les données dans PostgreSQL avec pgvector
- Effectuer des recherches sémantiques performantes

## Structure Clé
- `scripts/` : Tous les scripts Python organisés par étape (import, embed, requêtes)
- `sql/` : Schéma SQL pour créer les tables et index
- `doc/` : Documentation complète (checklist, schémas, diagrammes)
- `.env` : Configuration de l’environnement (DB, chemins, mode)

## Déploiement Rapide
```bash
bash deploy.sh
```
Ce script exécute la chaîne complète : vérification DB, scraping, import, vectorisation et requêtes de test.

## Processus Manuel (développement / debug)
```bash
bash scripts/scrap_test.sh
python scripts/02_import_refined.py
python scripts/03_embed_refined.py
python scripts/query_keywords.py "vos mots-clés" chunks|services 10
```

## Configuration (.env)
- PGHOST, PGDATABASE, PGUSER, PGPASSWORD, PGPORT : Connexion DB
- DATA_DIR : Dossier de travail pour les pages HTML
- ENV : prod ou dev
- DEBUG : 1 pour activer les logs détaillés

## Points d’attention
- Toujours recalculer les index IVFFlat après une grosse importation
- Les embeddings sont recalculés si le texte change (embedding = NULL)
- Le projet fonctionne par **chunks (recherche fine)** ou **page entière (fallback services)**

## Améliorations Possibles
- Automatisation CI/CD
- Dockerisation PostgreSQL + API
- Gestion de gros volumes avec batchs différés
- Système de cache pour éviter recalculs inutiles

## Référent Technique (Remplaçant)
- Lire intégralement les fichiers dans `/doc/`
- Toujours utiliser les Makefiles pour la gestion d'environnement
- Adopter les bonnes pratiques SQL / Python décrites dans les checklists
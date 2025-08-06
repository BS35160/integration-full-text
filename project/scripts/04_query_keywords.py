# ==============================================================
# EXEMPLE D'UTILISATION :
# ----------------------
# $ python scripts/query_keywords.py 'mobilité durable' chunks 5
# Ce script :
#  - Encode la requête utilisateur via Camembert.
#  - Cherche les vecteurs les plus proches (dans 'chunks' ou 'services').
#  - Affiche les résultats triés par pertinence décroissante.
# 
# Sortie console attendue :
#  Résultats (table chunks):
#  /url/page1.html (chunk 2), score = 0.1234
#  /url/page2.html (chunk 0), score = 0.1456
# ==============================================================

#!/usr/bin/env python3
# -*- coding: utf-8 -*-


"""
Script CLI : Recherche vectorielle sémantique via embeddings CamemBERT
- Usage : python query_keywords.py <mots-clés> [--table services|chunks] [--limit N]
- Génère un embedding à partir d'une requête utilisateur
- Interroge PostgreSQL via pgvector pour renvoyer les URLs les plus proches
"""

import sys
from ..common.db              import get_db_connection
from ..common.model_embedding import embed_texts.
from ..common.config          import is_debug



def main():
    # Valeurs par défaut
    table = "services"
    limit = 10
    mots  = []

    # Parsing minimal des arguments
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--table":
            table = args[i+1]
            i += 2
        elif args[i] == "--limit":
            limit = int(args[i+1])
            i += 2
        else:
            mots.append(args[i])
            i += 1

    if not mots:
        logger.info("Usage: python query_keywords.py <mots-clés> [--table services|chunks] [--limit N]")
        sys.exit(1)

    # Génère l'embedding à partir de la requête concaténée
    query = " ".join(mots)
    vec   = common.embed_texts([query])[0]

    # Connexion à la base PostgreSQL
    conn = common.get_db_connection()
    cur  = conn.cursor()

    # Construction de la requête SQL en fonction de la table cible
    if table == "services":
        sql = f"""
            SELECT url
                 , embedding <-> %s AS distance
              FROM services
             WHERE embedding IS NOT NULL
             ORDER BY embedding <-> %s
             LIMIT {limit}
        """
    elif table == "chunks":
        sql = f"""
            SELECT url
                 , chunk_index
                 , embedding <-> %s AS distance
              FROM chunks
             WHERE embedding IS NOT NULL
             ORDER BY embedding <-> %s
             LIMIT {limit}
        """
    else:
        logger.info("Erreur : table inconnue. Utilisez 'services' ou 'chunks'.")
        sys.exit(1)

    # Exécution de la requête
    cur.execute(sql, (vec, vec))

    # Affichage des résultats
    logger.info(f"?? Résultats pour : '{query}' (table = {table}, limite = {limit})")
    for row in cur.fetchall():
        if table == "services":
            logger.info(f"- {row[0]} (distance = {row[1]:.4f})")
        else:
            logger.info(f"- {row[0]} (chunk {row[1]}), distance = {row[2]:.4f}")

    conn.close()

if __name__ == "__main__":
    main()

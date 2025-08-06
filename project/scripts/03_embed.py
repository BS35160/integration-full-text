# 03_compute_embeddings.py
# ==============================================================
# Pour les lignes où embedding IS NULL,
# - calcule les embeddings par batch avec CamemBERT.
# - met à jour les embeddings en masse via une CTE VALUES.
# ==============================================================
import torch
from transformers           import AutoTokenizer, AutoModel
from dotenv                 import load_dotenv
from ..common.db              import get_db_connection
from ..common.model_embedding import embed_texts
from ..common.utils           import iter_rows_needing_embedding
# Chargement des variables d'environnement
load_dotenv()

# Paramètres batch
BATCH_SIZE_EMBED = 100

# ==============================================================
# Fonction principale
# ==============================================================
def main(table_name, id_field, text_field):
    conn = get_db_connection()
    cur  = conn.cursor()

    embed_and_update(cur, table_name, id_field, text_field)

    conn.commit()
    conn.close()

# ==============================================================
# Point d'entrée
# ==============================================================
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", required=True, choices=["services", "chunks"], help="Table à traiter")
    args = parser.parse_args()

    if args.table == "services":
        main("services", "url", "contenu_texte")
    elif args.table == "chunks":
        main("chunks", "url", "contenu_chunk")

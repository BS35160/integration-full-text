# 02_import.py
# ==============================================================
# - Parcourt le dossier pages/ pour trouver les fichiers HTML.
# - Insère ou met à jour les entrées dans la table services.
# - Découpe les textes en chunks et remplit la table chunks.
# - Optimisé pour les mises à jour intelligentes (hash + similarité).
# - Insertions batch pour les services et chunks.
# - Suppression des URL absentes si activé via paramètre.
# ==============================================================
import sys
print("sys.path =")
for p in sys.path:
    print("  ", p)

import os
import hashlib
import difflib
from bs4             import BeautifulSoup
from dotenv          import load_dotenv
from ..common.config import DATA_DIR, is_debug
from ..common.db     import get_db_connection
from ..common.utils  import (compute_text_hash,text_similarity,flush_batch_services,flush_batch_chunks,delete_absents)

# Chargement des variables d'environnement
load_dotenv()

# Paramètres batchs
BATCH_SIZE_SERVICES = 50
BATCH_SIZE_CHUNKS   = 200
BATCH_SIZE_DELETE   = 1000

# ==============================================================
# Fonction principale
# ==============================================================

def main(mode_remplace=True):
    conn = get_db_connection()
    cur  = conn.cursor()

    batch_services = []
    batch_chunks   = []
    urls_vues      = set()

    for root, _, files in os.walk(DATA_DIR):
        for file in files:
            if not file.endswith(".html"):
                continue

            path = os.path.join(root, file)
            with open(path, "r", encoding="utf-8") as f:
                html = f.read()

            text = BeautifulSoup(html, "html.parser").get_text(separator=" ", strip=True)
            texte_hash = compute_text_hash(text)

            url = "https://" + os.path.relpath(path, DATA_DIR).replace("/index.html", "").replace("\\", "/")
            urls_vues.add(url)

            cur.execute("SELECT contenu_texte, texte_hash FROM services WHERE url = %s", (url,))
            row = cur.fetchone()

            maj_service = True
            maj_chunks  = True

            if row:
                old_texte, old_hash = row
                if old_hash == texte_hash:
                    maj_service = False
                    maj_chunks  = False
                else:
                    similarity = text_similarity(old_texte, text)
                    if similarity > 0.99:
                        maj_service = True
                        maj_chunks  = False
                    else:
                        maj_service = True
                        maj_chunks  = True
            else:
                maj_service = True
                maj_chunks  = True

            if maj_service:
                batch_services.append((url, html, text, texte_hash))
                if len(batch_services) >= BATCH_SIZE_SERVICES:
                    flush_batch_services(cur, batch_services)
                    batch_services.clear()

            if maj_chunks:
                cur.execute("DELETE FROM chunks WHERE url = %s", (url,))
                paragraphes = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 50]
                for i, chunk in enumerate(paragraphes):
                    batch_chunks.append((url, i, chunk))
                    if len(batch_chunks) >= BATCH_SIZE_CHUNKS:
                        flush_batch_chunks(cur, batch_chunks)
                        batch_chunks.clear()

    flush_batch_services(cur, batch_services)
    flush_batch_chunks(cur, batch_chunks)

    if mode_remplace:
        delete_absents(cur, 'services', urls_vues)
        delete_absents(cur, 'chunks', urls_vues)

    conn.commit()
    conn.close()

# ==============================================================
# Point d'entrée
# ==============================================================

if __name__ == "__main__":
    main(mode_remplace=True)

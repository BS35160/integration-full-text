# ==============================================================
# MODULE utils.py
# ----------------
# Contient des fonctions utilitaires génériques (batching, nettoyage, etc.).
# EXEMPLE D'UTILISATION :
# ----------------------
# from common.utils import flush_batch_services
# flush_batch_services(cur, batch)
# ==============================================================

# ==============================================================
# Fonctions utilitaires
# ==============================================================

def compute_text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def text_similarity(a, b):
    matcher = difflib.SequenceMatcher(None, a, b)
    return matcher.ratio()

def flush_batch_services(cur, batch_services):
    if not batch_services:
        return
    args_str = ",".join(cur.mogrify("(%s, %s, %s, %s, NULL)", svc).decode('utf-8') for svc in batch_services)
    cur.execute(f"""
        INSERT INTO services ( url, contenu_html, contenu_texte, texte_hash, embedding )
        VALUES {args_str}
        ON CONFLICT (url) DO UPDATE
           SET contenu_html  = EXCLUDED.contenu_html
             , contenu_texte = EXCLUDED.contenu_texte
             , texte_hash    = EXCLUDED.texte_hash
             , embedding     = NULL
    """)

def flush_batch_chunks(cur, batch_chunks):
    if not batch_chunks:
        return
    args_str = ",".join(cur.mogrify("(%s, %s, %s, NULL)", chk).decode('utf-8') for chk in batch_chunks)
    cur.execute(f"""
        INSERT INTO chunks ( url, chunk_index, contenu_chunk, embedding )
        VALUES {args_str}
        ON CONFLICT (url, chunk_index) DO UPDATE
           SET contenu_chunk = EXCLUDED.contenu_chunk
             , embedding     = NULL
    """)

def delete_absents(cur, table, urls_presentes, batch_size=BATCH_SIZE_DELETE):
    offset = 0
    while True:
        cur.execute(f"""
            SELECT url
              FROM {table}
             ORDER BY url
             LIMIT %s OFFSET %s
        """, (batch_size, offset))

        rows = cur.fetchall()
        if not rows:
            break

        urls_db_batch = [row[0] for row in rows]
        urls_absentes = [url for url in urls_db_batch if url not in urls_presentes]

        if urls_absentes:
            cur.execute(f"""
                DELETE FROM {table}
                 WHERE url = ANY(%s)
            """, (urls_absentes,))

        offset += batch_size

def iter_rows_needing_embedding(cur, table_name, id_field, text_field, batch_size):
    last_id = None
    while True:
        if last_id is None:
            cur.execute(f"""
                SELECT {id_field}, {text_field}
                  FROM {table_name}
                 WHERE embedding IS NULL
                 ORDER BY {id_field}
                 LIMIT %s
            """, (batch_size,))
        else:
            cur.execute(f"""
                SELECT {id_field}, {text_field}
                  FROM {table_name}
                 WHERE embedding IS NULL
                   AND {id_field} > %s
                 ORDER BY {id_field}
                 LIMIT %s
            """, (last_id, batch_size))

        rows = cur.fetchall()
        if not rows:
            break

        last_id = rows[-1][0]
        yield rows

def flush_batch_embeddings(cur, table_name, id_field, embeddings_batch):
    if not embeddings_batch:
        return
    args_str = ",".join(
        cur.mogrify("(%s, %s)", (id_, vec)).decode('utf-8')
        for id_, vec in embeddings_batch
    )
    cur.execute(f"""
        WITH data(id, embedding) AS (
            VALUES {args_str}
        )
        UPDATE {table_name} AS t
           SET embedding = d.embedding
          FROM data AS d
         WHERE t.{id_field} = d.id
    """)

def embed_and_update(cur, table_name, id_field, text_field):
    batch_num = 1
    total_embedded = 0

    for rows in iter_rows_needing_embedding(cur, table_name, id_field, text_field, BATCH_SIZE_EMBED):
        ids = [row[0] for row in rows]
        texts = [row[1] for row in rows]

        tokens = tokenizer(
            texts,
            truncation=True,
            padding="max_length",
            max_length=512,
            return_tensors="pt"
        )

        with torch.no_grad():
            outputs = model(**{k: v.to(device) for k, v in tokens.items()})
        vecs = outputs.last_hidden_state[:, 0, :].cpu().tolist()

        embeddings_batch = list(zip(ids, vecs))
        flush_batch_embeddings(cur, table_name, id_field, embeddings_batch)

        print(f"Batch {batch_num}: {len(rows)} embeddings mis à jour dans {table_name}.")
        total_embedded += len(rows)
        batch_num += 1

    print(f"Total embeddings calculés pour {table_name}: {total_embedded}")

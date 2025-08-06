-- sudo -u postgres psql -d jmre_db
CREATE EXTENSION IF NOT EXISTS vector           ; -- gestion des embeddings, à faire avant pour que le type vector soit géré
--drop   table               jmre_sch.services cascade; 
CREATE TABLE IF NOT EXISTS jmre_sch.services (
    id              SERIAL PRIMARY KEY
  , last_scraped    TIMESTAMP DEFAULT NOW()
  , url             TEXT
  , contenu_html    TEXT
  , contenu_texte   TEXT
  , texte_hash      TEXT  
  , embedding       VECTOR(1024)
);
CREATE unique INDEX IF NOT EXISTS idx_services_url       ON services (url);

CREATE TABLE IF NOT EXISTS jmre_sch.chunks (
    id              SERIAL PRIMARY KEY
  , url             TEXT   REFERENCES jmre_sch.services(url)
  , chunk_index     INT
  , contenu_chunk   TEXT
  , embedding       VECTOR(768)  -- 768 dimensions pour CamemBERT base, 1024 pour large
);

CREATE TABLE IF NOT EXISTS jmre_sch.scrap_logs (
     log_id         SERIAL PRIMARY KEY
   , page_id        INT    REFERENCES jmre_sch.services(id)
   , status         TEXT
   , message        TEXT
   , created_at     TIMESTAMP DEFAULT NOW()
);
CREATE        INDEX IF NOT EXISTS idx_chunks_url         ON chunks   (url);
drop   INDEX               idx_service_embed_vect ; -- dropper et ne refaire qu'apres avoir injecté au moins une centaine de lignes
CREATE INDEX IF NOT EXISTS idx_service_embed_vect ON jmre_sch.services USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);

\q
# common/db.py
# Fonctions pour interagir avec PostgreSQL : connexion munie de pgvector, CRUD

import psycopg2
from pgvector.psycopg2 import register_vector
from common.config import PGHOST, PGDATABASE, PGUSER, PGPASSWORD, PGPORT

# Initialise une connexion PostgreSQL avec prise en charge des vecteurs pgvector.
def get_db_connection():
    conn = psycopg2.connect(
        host     = PGHOST
       ,dbname   = PGDATABASE
       ,user     = PGUSER
       ,password = PGPASSWORD
       ,port     = PGPORT
    )
    register_vector(conn)
    return conn

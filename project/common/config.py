import os
from dotenv import load_dotenv
load_dotenv()

ENV        = os.getenv("ENV", "prod")
PGHOST     = os.getenv("PGHOST")
PGDATABASE = os.getenv("PGDATABASE")
PGUSER     = os.getenv("PGUSER")
PGPASSWORD = os.getenv("PGPASSWORD")
PGPORT     = int(os.getenv("PGPORT", 5432))
DATA_DIR   = os.getenv("DATA_DIR", "pages") # Par défaut : "pages"
DEBUG      = os.getenv("DEBUG", "false").lower() in ("1", "true", "yes", "on")

print(f"Environnement Python actif : {ENV}")
print(f"Debug : {DEBUG}")

def is_dev():
    return ENV.lower() == "dev"
def is_debug():
    return DEBUG

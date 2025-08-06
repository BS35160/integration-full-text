# ==============================================================
# MODULE model.py
# ----------------
# Contient les fonctions de chargement du modèle Camembert et l'encodage de textes.
# EXEMPLE D'UTILISATION :
# ----------------------
# from common.model import embed_texts
# vecs = embed_texts(['Texte 1', 'Texte 2'])
# print(vecs[0][:5])  # Affiche les 5 premières dimensions du vecteur
# ==============================================================

import torch
from transformers import CamembertModel, CamembertTokenizer

# Choix du device selon disponibilité (CUDA ou CPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Chargement du modèle et tokenizer Camembert
model_name = "camembert-large"
tokenizer  = CamembertTokenizer.from_pretrained(model_name)
model      = CamembertModel.from_pretrained(model_name).to(device).eval()

# Vectorise une liste de textes (phrases ou paragraphes).
# Renvoie une liste de vecteurs 1D (embedding du token CLS).
def embed_texts(texts):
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
    return vecs
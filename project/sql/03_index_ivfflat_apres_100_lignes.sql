-- à faire après insertion > 100 lignes ou plus pour init proprement l'index
CREATE INDEX idx_services_embedding
ON services USING ivfflat (embedding vector_l2_ops)
WITH (lists = 110) -- nb de clusters de l'index. Finesse de recherche et conso RAM croissant avec ce nombre.
;

/*
1. Méthode d'index : ivfflat
   - IVF (Inverted File) Flat est un index approximate nearest neighbor (ANN).
   - Il partitionne l'espace vectoriel en plusieurs "lists" (clusters) pour limiter les recherches.
   - Cela accélère considérablement la recherche au prix d'une légère approximation.
2. Opérateur : vector_l2_ops
   - Utilise la distance euclidienne (L2) pour mesurer la proximité entre vecteurs.
   - C’est la métrique la plus courante pour embeddings.
3. Paramètre lists
   - Nombre de clusters créés dans l’index (ici 100).
   - Plus de lists = recherche plus précise mais index plus gros et temps de construction plus long.
   - Moins de lists = index plus léger et plus rapide mais résultats légèrement moins précis.
4. Conseils d’ajustement
   - Pour un petit volume (<100k vecteurs), lists entre 50 et 200 est un bon compromis.
   - Pour des gros volumes (>1M), il faudra augmenter lists pour garder précision.
   - À tester et ajuster selon performances et besoin métier.
*/
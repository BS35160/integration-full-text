/*
Lâ€™index ivfflat ne peut Ãªtre crÃ©Ã© que sur des colonnes non nulles
et nÃ©cessite que la table contienne dÃ©jÃ  au moins quelques centaines de lignes avec des embeddings non nuls pour Ãªtre pertinent.
Ã  faire aprÃ¨s insertion > 100 lignes ou plus pour init proprement l'index
*/

CREATE INDEX idx_services_embedding 
ON services USING ivfflat (embedding vector_l2_ops)
WITH (lists = 110) -- nb de clusters de l'index. Finesse de recherche et conso RAM croissant avec ce nombre.
;
CREATE INDEX idx_chunks_embedding
    ON chunks USING ivfflat (embedding vector_l2_ops)
    WITH (lists = 110);
/*
CrÃ©ation dâ€™un index vectoriel IVFFLAT pour la recherche de similaritÃ© sur la table chunks
Objectif : accÃ©lÃ©rer les requÃªtes de type "ORDER BY embedding <-> vecteur"
Syntaxe :
USING ivfflat : utilise lâ€™index spÃ©cialisÃ© de pgvector basÃ© sur IVF (inverted file index)
- vector_l2_ops : opÃ©rateur de distance L2 (euclidienne)
- WITH (lists = 110) : nombre de listes (clusters) dans lâ€™index
- Plus ce nombre est Ã©levÃ©, plus la prÃ©cision est fine, mais plus l'empreinte mÃ©moire est grande
- Doit Ãªtre ajustÃ© selon la taille du jeu de donnÃ©es (empirique, typiquement sqrt(N)/2 ou N/100)

1. MÃ©thode d'index : ivfflat
   - IVF (Inverted File) Flat est un index approximate nearest neighbor (ANN).
   - Il partitionne l'espace vectoriel en plusieurs "lists" (clusters) pour limiter les recherches.
   - Cela accÃ©lÃ¨re considÃ©rablement la recherche au prix d'une lÃ©gÃ¨re approximation.
2. OpÃ©rateur : vector_l2_ops
   - Utilise la distance euclidienne (L2) pour mesurer la proximitÃ© entre vecteurs.
   - Câ€™est la mÃ©trique la plus courante pour embeddings.
3. ParamÃ¨tre lists
   - Nombre de clusters crÃ©Ã©s dans lâ€™index (ici 100).
   - Plus de lists = recherche plus prÃ©cise mais index plus gros et temps de construction plus long.
   - Moins de lists = index plus lÃ©ger et plus rapide mais rÃ©sultats lÃ©gÃ¨rement moins prÃ©cis.
4. Conseils dâ€™ajustement
   - Pour un petit volume (<100k vecteurs), lists entre 50 et 200 est un bon compromis.
   - Pour des gros volumes (>1M), il faudra augmenter lists pour garder prÃ©cision.
   - Ã€ tester et ajuster selon performances et besoin mÃ©tier.
*/

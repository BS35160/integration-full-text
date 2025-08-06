#!/bin/bash
# .scripts/01_scrap.sh
# suppose un fichier urls.txt au même niveau que 01_scrap
set -u
# Active l'erreur immédiate en cas de variable non initialisée
# Empêche les bugs dus à des fautes de frappe ou des oublis de définition
# En bash, une variable non définie vaut une chaîne vide, ce qui peut créer des comportements non désirés

set -o pipefail
# Fait échouer tout le pipeline si une des commandes échoue
# Permet de détecter une erreur même si elle est dans une commande intermédiaire d’un pipe
# Par défaut, seule la dernière commande d’un pipe est vérifiée, ce qui peut masquer les erreurs précédentes

set -e
# Arrête le script en cas d’erreur d’une commande
# Évite de continuer le traitement si un téléchargement échoue par exemple
# Bash exécute normalement toutes les instructions même après une erreur, ce qui peut aggraver les problèmes

LOG_DIR="logs"
# Définit le répertoire de logs

LOG_FILE="$LOG_DIR/download_$(date +%Y%m%d_%H%M%S).log"
# Génère un nom de fichier de log avec un horodatage unique

ERR_FILE="$LOG_DIR/errors_$(date +%Y%m%d_%H%M%S).log"
# Fichier pour journaliser les erreurs (stderr de wget)

mkdir -p pages "$LOG_DIR"
# Crée les répertoires pages/ et logs/ s’ils n’existent pas
# Préparer les répertoires où wget placera les pages et où seront écrits les logs
# Les commandes suivantes échoueraient sans ces répertoires

echo "=== Téléchargement démarré à $(date) ===" | tee -a "$LOG_FILE"
# Affiche et logge le début du processus avec un timestamp

while IFS= read -r url || [[ -n "$url" ]]; do
# Boucle de lecture ligne par ligne du fichier urls.txt
# Traiter chaque URL indépendamment, même si la dernière ligne n’a pas de retour chariot
# `IFS=` empêche la suppression des espaces, `-r` désactive le traitement des backslashes

    echo "[INFO] Téléchargement de : $url" | tee -a "$LOG_FILE"
    # Affiche et journalise l’URL en cours de traitement

    if wget \
        --mirror \
        --convert-links \
        --adjust-extension \
       #--restrict-file-names=windows \
        --no-parent \
        --directory-prefix=pages \
        "$url" >>"$LOG_FILE" 2>>"$ERR_FILE"; then
        # Appel de wget avec options :
        # --mirror               : active mirroring (recursion + timestamping)
        # --convert-links        : convertit les liens pour navigation locale
        # --adjust-extension     : ajoute l’extension .html aux fichiers HTML
        # --restrict-file-names  : rend les noms de fichiers compatibles Windows
        # --no-parent            : empêche wget de remonter au-dessus du répertoire racine donné
        # --directory-prefix     : place tous les fichiers dans le répertoire pages/
        # "$url"                 : URL à télécharger
        # >>"$LOG_FILE"          : log de sortie standard
        # 2>>"$ERR_FILE"         : log des erreurs

        echo "[OK]  $url" | tee -a "$LOG_FILE"
        # Si wget a réussi, logge le succès
    else
        echo "[FAIL] $url" | tee -a "$LOG_FILE"
        # Si wget a échoué, logge l’échec
        echo "$url" >> "$LOG_DIR/failed_urls.txt"
        # Ajoute l’URL échouée à une liste à relancer plus tard
    fi
done < urls.txt
# Fichier d’entrée : liste d’URLs ligne par ligne

echo "=== Téléchargement terminé à $(date) ===" | tee -a "$LOG_FILE"
# Affiche la fin du processus avec l’horodatage

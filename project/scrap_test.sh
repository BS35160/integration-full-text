#!/usr/bin/env bash
set -e

echo "=== Téléchargement des pages depuis urls.txt ==="
mkdir -p pages
while read -r url; do
    wget --mirror --convert-links --adjust-extension --restrict-file-names=windows --no-parent --directory-prefix=pages "$url"
done < urls.txt

echo "Pages téléchargées dans le dossier pages/"


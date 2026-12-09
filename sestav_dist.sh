#!/usr/bin/env bash
# Sestaví složku _dist/ jen se soubory pro web: rozcestník a složky her.
# Koncepty, testy, snímky a CLAUDE.md do ní nejdou.
# Spuštění: bash sestav_dist.sh   Pak se na FTP nahraje obsah složky _dist/.
set -euo pipefail
cd "$(dirname "$0")"

rm -rf _dist
mkdir _dist
cp index.html _dist/

for slozka in */; do
  hra=${slozka%/}
  [ "$hra" = _dist ] && continue
  [ -f "$hra/index.html" ] || continue
  cp -r "$hra" _dist/
  rm -rf "_dist/$hra/testy"
  find "_dist/$hra" \( -name '*.md' -o -name '*:Zone.Identifier' -o -name '__pycache__' \) -prune -exec rm -rf {} +
done

echo "Hotovo, v _dist/ je:"
find _dist -type f | sort

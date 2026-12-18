#!/usr/bin/env bash
# [CW-03] Lexora Notes web: page title / manifest names
set -euo pipefail; S="$1"
for f in "$S/apps/web/src/index.html" $(find "$S/apps/web/public" -maxdepth 1 \( -name '*.webmanifest' -o -name 'manifest*.json' \)); do
  [ -f "$f" ] && sed -i -E 's/\bNotesnook\b/Lexora Notes/g' "$f"
done
echo "web names ok"

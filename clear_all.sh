#!/usr/bin/env bash

# Directory where cleanup should happen (current dir)
ROOT="$(cd "$(dirname "$0")" && pwd)"
MEDIA="$ROOT/media"

if [[ -d "$MEDIA" ]]; then
    echo "Deleting media/"
    rm -rf "$MEDIA"
else
    echo "media/ not found — skipping."
fi

echo "Deleting __pycache__/ folders..."
find "$ROOT" -type d -name "__pycache__" -exec rm -rf {} +

echo
echo "DONE"
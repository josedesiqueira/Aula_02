#!/usr/bin/env bash

# Determine directory of this script
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Try to find manim in PATH or in a .venv above this folder
resolve_manim() {
    # 1) If `manim` is already in PATH, use it
    if command -v manim >/dev/null 2>&1; then
        echo "manim"
        return
    fi

    # 2) If `manimce` is in PATH, use it
    if command -v manimce >/dev/null 2>&1; then
        echo "manimce"
        return
    fi

    # 3) Look for .venv (repo root)
    if [ -x "$SCRIPT_DIR/../.venv/bin/manim" ]; then
        echo "$SCRIPT_DIR/../.venv/bin/manim"
        return
    fi
    if [ -x "$SCRIPT_DIR/../.venv/bin/manimce" ]; then
        echo "$SCRIPT_DIR/../.venv/bin/manimce"
        return
    fi

    # 4) No manim found → error
    echo "ERROR: Could not find manim or manimce in PATH or ../.venv/" >&2
    exit 1
}

MANIM_CMD="$(resolve_manim)"

echo "Rendering all *_scene.py files"
echo

# Loop recursively through all files ending in _scene.py
find "$SCRIPT_DIR" -type f -name "*_scene.py" | while read -r FILE; do
    echo "Rendering: $FILE"
    "$MANIM_CMD" "$FILE" "$@" || echo "ERROR rendering $FILE"
    echo
done

echo "END"

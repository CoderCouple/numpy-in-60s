#!/bin/bash
# ─────────────────────────────────────────────────────────────
#  render_aiintuition.sh — render AI with Intuition episodes
#  Always renders BOTH 16:9 (landscape) and 9:16 (portrait/shorts)
#
#  Usage:
#    bash aiintuition/render_aiintuition.sh                # all episodes, 1080p
#    bash aiintuition/render_aiintuition.sh ql             # all episodes, 480p
#    bash aiintuition/render_aiintuition.sh qh 1           # episode 1 only, 1080p
#    bash aiintuition/render_aiintuition.sh qm 1 3 5       # episodes 1,3,5 at 720p
# ─────────────────────────────────────────────────────────────

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

GREEN='\033[0;32m'; YELLOW='\033[1;33m'; RED='\033[0;31m'; NC='\033[0m'
info()    { echo -e "${GREEN}[+]${NC} $1"; }
section() { echo -e "\n${YELLOW}──── $1 ────${NC}"; }

QUALITY="${1:-qh}"
shift 2>/dev/null || true

VENV="$HOME/.manim-env"

section "Activating virtual environment"
if [ -f "$VENV/bin/activate" ]; then
    source "$VENV/bin/activate"
    info "Activated $VENV"
else
    echo "No venv at $VENV — using system Python"
fi

export PYTHONPATH="$(pwd):$PYTHONPATH"

# Collect episodes to render
if [ $# -eq 0 ]; then
    FILES=(aiintuition/ep*.py)
else
    FILES=()
    for num in "$@"; do
        padded=$(printf "%02d" "$num")
        match=(aiintuition/ep${padded}_*.py)
        if [ -f "${match[0]}" ]; then
            FILES+=("${match[0]}")
        else
            echo -e "${RED}[!] Episode $num not found${NC}"
        fi
    done
fi

section "Rendering ${#FILES[@]} episode(s) at -$QUALITY — both 16:9 and 9:16"

for f in "${FILES[@]}"; do
    scene=$(grep -oE 'class (Ep[0-9]+[A-Za-z]+Scene)' "$f" | head -1 | awk '{print $2}')
    if [ -z "$scene" ]; then
        echo -e "${RED}[!] No scene class found in $f${NC}"
        continue
    fi

    # ── 16:9 (landscape) ──
    info "[$scene] Rendering 16:9 (landscape)..."
    manim "-$QUALITY" "$f" "$scene" \
        --media_dir ./aiintuition/media/landscape \
        --resolution 1920,1080

    # ── 9:16 (portrait / shorts) ──
    info "[$scene] Rendering 9:16 (portrait)..."
    manim "-$QUALITY" "$f" "$scene" \
        --media_dir ./aiintuition/media/portrait \
        --resolution 1080,1920
done

section "Done! Output files:"
echo ""
echo -e "${YELLOW}16:9 Landscape:${NC}"
find ./aiintuition/media/landscape/videos -name "*.mp4" -not -path "*/partial_movie_files/*" 2>/dev/null | sort | while read -r vid; do
    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$vid" 2>/dev/null || echo "?")
    info "  $vid  (${dur}s)"
done

echo ""
echo -e "${YELLOW}9:16 Portrait:${NC}"
find ./aiintuition/media/portrait/videos -name "*.mp4" -not -path "*/partial_movie_files/*" 2>/dev/null | sort | while read -r vid; do
    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$vid" 2>/dev/null || echo "?")
    info "  $vid  (${dur}s)"
done

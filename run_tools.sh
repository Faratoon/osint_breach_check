#!/usr/bin/env bash
# run_tools.sh
# Soo koobid: ./run_tools.sh <email> <username>
# Tusaale:    ./run_tools.sh your_email@example.com myusername

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -d "venv" ]; then
    echo "[XATO] venv ma jiro. Fadlan marka hore: python3 -m venv venv"
    exit 1
fi

EMAIL="${1:-}"
USERNAME="${2:-}"

mkdir -p reports

source venv/bin/activate

echo "==================================="
echo "1/3 holehe: checking email $EMAIL"
echo "==================================="
if [ -n "$EMAIL" ]; then
    holehe "$EMAIL" 2>&1 | tee "reports/holehe_${EMAIL}_$(date +%Y%m%d_%H%M%S).txt"
else
    echo "Email la siin maayo, ka tagaya..."
fi

echo ""
echo "======================================"
echo "2/3 sherlock: checking username $USERNAME"
echo "======================================"
if [ -n "$USERNAME" ]; then
    # Make sure sherlock is available in PATH or installed in venv
    if command -v sherlock >/dev/null 2>&1; then
        sherlock "$USERNAME" --print-found --no-color --output reports/
    else
        echo "[XOGTO] sherlock ma jiro PATH-ka. Isbitaallo tools/sherlock..."
        if [ -d "tools/sherlock" ]; then
            (cd tools/sherlock && pip install -e . >/dev/null 2>&1)
            sherlock "$USERNAME" --print-found --no-color --output "$SCRIPT_DIR/reports/"
        else
            echo "[XATO] tools/sherlock ma jiro. Fadlan ku shub: git clone https://github.com/sherlock-project/sherlock.git tools/sherlock"
            exit 1
        fi
    fi
else
    echo "Username la siin maayo, ka tagaya..."
fi

echo ""
echo "======================================"
echo "3/3 Natiijooyinka waa ku yaallaan: reports/"
echo "======================================"
ls -1 reports/

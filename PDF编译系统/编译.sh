#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
mkdir -p build/editions
if test "$#" -eq 0; then set -- full; fi
case "$1" in
  sample) book=Discrete-Sample; bash tools/volume.sh --sample ;;
  full) book=Discrete; python3 tools/check36.py; bash tools/volume.sh ;;
  *) echo "Use sample or full" >&2; exit 2 ;;
esac
python3 tools/stamp.py build/vol/volume.pdf "build/editions/$book.pdf"
python3 tools/checkvol.py "build/editions/$book.pdf"

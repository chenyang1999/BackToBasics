#!/bin/bash
# Optional small, screen-oriented PDF on macOS. First build the full edition.
set -eu
cd "$(dirname "$0")/.."
test -f build/vol/volume.tex
grep -q 'art4.jpg' build/vol/volume.tex || { echo "Build full, not sample, before webbook" >&2; exit 1; }
mkdir -p build/vol/screen
for im in assets/discrete/*.jpg; do
  case "$im" in
    *cover.jpg) width=1600 ;;
    *art?.jpg) width=950 ;;
    *) width=1200 ;;
  esac
  magick "$im" -resize "${width}x${width}>" -strip -sampling-factor 4:2:0 -quality 82 "build/vol/screen/$(basename "$im")"
done
(
 cd build/vol
 sed 's|../../assets/discrete/|screen/|g' volume.tex > webbook.tex
 for round in 1 2; do
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error webbook.tex > "webpass$round" 2>&1 || { tail -25 "webpass$round"; exit 1; }
 done
 if grep -E 'Missing character|Overfull|Undefined control|There were undefined references' webbook.log; then exit 1; fi
)
python3 tools/stamp.py build/vol/webbook.pdf build/editions/Discrete-Web.pdf
python3 tools/checkvol.py build/editions/Discrete-Web.pdf
ls -l build/editions/Discrete-Web.pdf

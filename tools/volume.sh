set -e
python3 tools/maps.py
python3 tools/composite.py
python3 tools/plates.py
python3 tools/volume.py "$@"
cd build/vol
typeset_vol() {
  xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error volume.tex >"$1" 2>&1 || { tail -28 "$1"; exit 1; }
  tail -4 "$1"
}
typeset_vol pass1
if test "$1" != "--proof"; then typeset_vol pass2; fi

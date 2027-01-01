set -e
python3 tools/book.py
cd build
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error book.tex >run1.log 2>&1 || { tail -25 run1.log; exit 1; }
tail -4 run1.log
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error book.tex >run2.log 2>&1 || { tail -25 run2.log; exit 1; }
tail -4 run2.log

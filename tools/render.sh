set -e
python3 tools/atlas.py
pdftoppm -singlefile -scale-to 1640 -png dist/BackToBasics-Map.pdf build/atlas 2>build/atlas.log
pdftoppm -singlefile -scale-to 9200 -jpeg -jpegopt quality=95 -aa yes -aaVector yes dist/BackToBasics-Map.pdf dist/BackToBasics-Map 2>>build/atlas.log
cp dist/BackToBasics-Map.pdf release/
pdftoppm -singlefile -scale-to 4650 -jpeg -jpegopt quality=89 dist/BackToBasics-Map.pdf release/media/map 2>>build/atlas.log
du -h dist/BackToBasics-Map* release/media/map*

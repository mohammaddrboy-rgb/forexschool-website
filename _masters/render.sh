#!/bin/bash
# usage: render.sh file.pptx  -> out/<name>/p-N.png
f=$1; n=$(basename $f .pptx); mkdir -p out/$n; rm -f out/$n/*
soffice --headless --convert-to pdf --outdir out/$n $f >/dev/null 2>&1
pdftoppm -r 50 -png 2>/dev/null out/$n/$n.pdf out/$n/p 2>/dev/null
python3 - out/$n <<'PY'
import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/p-*.png'))
ims=[Image.open(f) for f in fs]; w,h=ims[0].size; cols=3; rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): sheet.paste(im,((i%cols)*w,(i//cols)*h))
sheet.save(sys.argv[1]+'/sheet.png'); print(len(ims),'slides')
PY

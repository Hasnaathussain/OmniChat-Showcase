from pathlib import Path
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[1]
files=sorted((root/'assets'/'video-check').glob('frame-*.png'))
canvas=Image.new('RGB',(650,len(files)*385+20),'#d7dbe0');draw=ImageDraw.Draw(canvas)
for i,p in enumerate(files):
    im=Image.open(p).convert('RGB');im.thumbnail((630,355));y=22+i*385
    draw.text((10,y-18),p.stem,fill='#17212b');canvas.paste(im,(10,y))
canvas.save(root/'assets'/'video-check.jpg',quality=70,optimize=True)

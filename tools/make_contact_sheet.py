from pathlib import Path
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[1]
files=sorted((root/'assets'/'screenshots').glob('*.png'))
canvas=Image.new('RGB',(660,5*390+20),'#d7dbe0');draw=ImageDraw.Draw(canvas)
for i,p in enumerate(files):
    im=Image.open(p).convert('RGB');im.thumbnail((640,360));y=22+i*390
    draw.text((10,y-18),p.stem,fill='#17212b');canvas.paste(im,(10,y))
canvas.save(root/'assets'/'screenshots'/'contact-sheet.jpg',quality=70,optimize=True)

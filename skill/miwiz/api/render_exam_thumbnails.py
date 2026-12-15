"""Render approved Miwiz template with exact variable labels (Pillow)."""
import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(os.environ.get('TOPIK_THUMBNAIL_RUN_DIR', str(ROOT / 'ouput/thumbnails-miwiz')))
TEMPLATE = ROOT / 'skill/miwiz/assets/thumbnails/miwiz-topik-approved.png'
FONT = os.environ.get('TOPIK_THUMBNAIL_FONT', '/System/Library/Fonts/Supplemental/Arial Bold.ttf')
NAVY = '#002b57'


def clear_vertical(im, box):
    x0, y0, x1, y1 = box
    pixels = im.load()
    for x in range(x0, x1):
        top, bottom = pixels[x, y0-1], pixels[x, y1]
        for y in range(y0, y1):
            t = (y-y0+1)/(y1-y0+1)
            pixels[x,y] = tuple(round(a*(1-t)+b*t) for a,b in zip(top,bottom))


def text(im, label, box, size, fill=NAVY):
    x0,y0,x1,y1 = box
    font = ImageFont.truetype(FONT, size)
    while font.getlength(label) > x1-x0:
        size -= 1
        font = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(im)
    bounds = d.textbbox((0,0), label, font=font)
    x = x0+(x1-x0-font.getlength(label))/2
    y = y0+(y1-y0-(bounds[3]-bounds[1]))/2-bounds[1]
    d.text((x,y),label,font=font,fill=fill)


def render(row, out_dir=None):
    if row.get('deck_kind'):
        from render_deck_thumbnails import render_deck
        return render_deck(row['code'], row['deck_kind'], out_dir if out_dir is not None else OUT)
    im = Image.open(TEMPLATE).convert('RGB')
    # Rectangles exclude all fixed artwork, wordmark, badges and icons.
    clear_vertical(im,(55,245,969,461))
    clear_vertical(im,(1058,339,1542,566))
    clear_vertical(im,(1230,839,1641,907))
    clear_vertical(im,(365,809,744,884))
    if row['level'] == 2:
        # Recolor blue artwork/background only; preserve navy type and every shape.
        h,s,v = im.convert('HSV').split()
        blue = h.point(lambda x: 255 if 125 <= x <= 180 else 0)
        mask = blue
        keep = ImageDraw.Draw(mask)
        for box in [(40,20,350,125), (45,240,970,650)]:
            keep.rectangle(box, fill=0)
        gold = Image.merge('HSV', (Image.new('L', im.size, 31), s, v)).convert('RGB')
        im = Image.composite(gold, im, mask)
    text(im,'TOPIK I' if row['level']==1 else 'TOPIK II',(55,250,960,453),260)
    text(im,f'{int(row["code"].rsplit("-",1)[1]):03d}',(1056,345,1540,561),292,'white')
    text(im,row['code'],(1234,844,1634,897),60)
    label = {'t1':'NGHE + ĐỌC','nv':'NGHE + VIẾT','doc':'ĐỌC'}[row['kind']]
    text(im,label,(370,813,733,869),55)
    destination = Path(out_dir) if out_dir is not None else OUT
    destination.mkdir(parents=True, exist_ok=True)
    suffix = row['kind']
    path = destination/f'{row["code"]}-{suffix}.png'
    im.save(path)
    return path


if __name__ == '__main__':
    rows=json.loads((OUT/'inventory.json').read_text())
    for row in rows:
        render(row)
    samples=[next(r for r in rows if r['kind']==k) for k in ['t1','nv','doc'] if any(r['kind']==k for r in rows)]
    sheet=Image.new('RGB',(1003,max(1,len(samples))*565),'white')
    for i,r in enumerate(samples):
        sheet.paste(Image.open(OUT/f'{r["code"]}-{r["kind"]}.png').resize((1003,565)),(0,i*565))
    sheet.save(OUT/'preview.png')
    print(f'Rendered {len(rows)} thumbnails')

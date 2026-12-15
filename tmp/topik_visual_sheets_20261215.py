"""Create labeled inspection sheets; inputs remain unchanged."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.runtime/topik-macos-py39/lib'))
from PIL import Image, ImageOps, ImageDraw

source, target = map(Path, sys.argv[1:3])
width = int(sys.argv[3])
per_sheet = int(sys.argv[4])
target.mkdir(parents=True, exist_ok=True)
files = sorted(source.glob('*.png'))
for start in range(0, len(files), per_sheet):
    batch = files[start:start + per_sheet]
    previews = []
    for path in batch:
        with Image.open(path) as im:
            preview = im.convert('RGB')
            preview.thumbnail((width, 2000))
            previews.append((path.name, preview))
    cell_height = max(im.height for _, im in previews) + 35
    sheet = Image.new('RGB', (width * len(previews), cell_height), 'white')
    draw = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(previews):
        sheet.paste(im, (width * i, 30))
        draw.text((width * i + 5, 8), name, fill='black')
    out = target / ('sheet-%03d.png' % (start // per_sheet + 1))
    sheet.save(out)
    print(str(out))

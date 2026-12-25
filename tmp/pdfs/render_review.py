"""Render local TOPIK PDFs and contact sheets for visual inspection only."""
import argparse
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.runtime/topik-macos-py39/lib'))
from PIL import Image, ImageChops, ImageDraw

parser = argparse.ArgumentParser()
parser.add_argument('exam')
parser.add_argument('--final', action='store_true')
args = parser.parse_args()
exam = ROOT / 'exams/pbt' / args.exam
base = ROOT / 'tmp/pdfs' / args.exam
out = base / 'final' if args.final else base
out.mkdir(parents=True, exist_ok=True)
for pdf in sorted((exam / 'pdf').glob('*.pdf')):
    subprocess.run(['/opt/homebrew/bin/pdftoppm', '-scale-to', '1400', '-png',
                    str(pdf), str(out / pdf.stem)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
pages = sorted(out.glob('*.png'))
if args.final:
    changed = []
    for page in pages:
        old = base / page.name
        if not old.exists() or ImageChops.difference(
                Image.open(old).convert('RGB'),
                Image.open(page).convert('RGB')).getbbox() is not None:
            changed.append(page.name)
    print('Final pages:', len(pages), 'changed:', changed)
else:
    for i in range(0, len(pages), 2):
        files = pages[i:i + 2]
        images = [Image.open(p).convert('RGB') for p in files]
        sheet = Image.new('RGB', (sum(p.width for p in images),
                                 max(p.height for p in images) + 30), 'white')
        x = 0
        for im, path in zip(images, files):
            sheet.paste(im, (x, 30))
            ImageDraw.Draw(sheet).text((x + 10, 5), path.name, fill='black')
            x += im.width
        sheet.save(out / ('review-%02d.jpg' % (i // 2 + 1)))
    scene_files = [exam / 'images' / ('%d_%d.png' % (n, a))
                   for n in (15, 16) for a in range(1, 5)]
    if all(p.exists() for p in scene_files):
        sheet = Image.new('RGB', (1430, 2020), 'white')
        for i, path in enumerate(scene_files):
            x, y = (i % 2) * 715, (i // 2) * 505
            sheet.paste(Image.open(path).convert('RGB'), (x, y + 30))
            ImageDraw.Draw(sheet).text((x + 5, y + 5), path.name, fill='black')
        sheet.save(out / 'scenes.jpg')
    print('PDF pages:', len(pages), 'review sheets:', (len(pages) + 1) // 2,
          'directory:', out)

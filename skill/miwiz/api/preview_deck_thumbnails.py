"""Create five local deck thumbnail proposals; no Miwiz write operations."""
from PIL import Image
from render_exam_thumbnails import ROOT, render


def main():
    out = ROOT / 'ouput/thumbnails-miwiz/deck-samples'
    variants = [(1, 'nghe'), (1, 'doc'), (2, 'nghe'), (2, 'viet'), (2, 'doc')]
    files = []
    for level, skill in variants:
        code = 'PBT-T1-0070' if level == 1 else 'PBT-T2-0063'
        files.append(render(dict(code=code, level=level, kind='t1' if level == 1 else 'nv', deck_kind=skill), out))
    sheet = Image.new('RGB', (2160, 850), '#f1f5f9')
    positions = [(360,10), (1080,10), (0,435), (720,435), (1440,435)]
    for path, position in zip(files, positions):
        sheet.paste(Image.open(path).resize((720,405)), position)
    sheet.save(out / 'preview-deck-thumbnails.png')
    print(out / 'preview-deck-thumbnails.png')


if __name__ == '__main__':
    main()

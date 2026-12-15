"""Fixed approved flashcard layout; only replace exam metadata in the footer."""
import re
from pathlib import Path
from PIL import Image
from render_exam_thumbnails import ROOT, clear_vertical, text

ASSETS = ROOT / 'skill/miwiz/assets/thumbnails/decks'
COUNTS = {1: {'nghe': 30, 'doc': 40}, 2: {'nghe': 50, 'viet': 4, 'doc': 50}}


def render_deck(code, kind, out_dir):
    match = re.fullmatch(r'PBT-T([12])-(\d{4})', code)
    if not match or kind not in COUNTS[int(match[1])]:
        raise ValueError('Invalid TOPIK deck code/kind')
    level, number = map(int, match.groups())
    im = Image.open(ASSETS / f't{level}-{kind}.png').convert('RGB')
    # Keep separator, brand, skill, count, and the complete illustration unchanged.
    background = im.crop((0, im.height - 1, im.width, im.height)).resize((im.width, im.height - 585))
    im.paste(background, (0, 585))
    text(im, code, (45,591,350,636), 36)
    text(im, f'ĐỀ {number:03d}', (985,591,1128,636), 36)
    path = Path(out_dir) / f'{code}-deck-{kind}.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def verify_deck_thumbnail(client, deck_id, expected_url, path):
    remote = client.ok('GET', f'/api/deck/{deck_id}')['data']['deck']
    if remote.get('thumbnail') != expected_url:
        raise RuntimeError(f'Deck {deck_id}: thumbnail read-back mismatch')
    if client.head_size(expected_url) != Path(path).stat().st_size:
        raise RuntimeError(f'Deck {deck_id}: thumbnail size mismatch')
    return remote

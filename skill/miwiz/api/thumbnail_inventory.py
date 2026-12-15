"""Read-only inventory of existing TOPIK lessons for thumbnail updates."""
import json
import argparse
import os
import re
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity, lesson_matches

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(os.environ.get('TOPIK_THUMBNAIL_RUN_DIR', str(ROOT / 'ouput/thumbnails-miwiz')))


def inventory(codes=None):
    path = OUT / 'inventory.json'
    if path.exists():
        raise RuntimeError('Inventory exists; use a new TOPIK_THUMBNAIL_RUN_DIR')
    c = Client()
    c.login()
    groups = {}
    for deck in c.my_decks():
        identity = deck_identity(deck['title'])
        if not identity or not deck.get('lesson_id'):
            continue
        if codes and identity[0] not in codes:
            continue
        key = (identity[0], deck['lesson_id'])
        groups.setdefault(key, []).append(deck)
    rows = []
    for (code, lid), decks in sorted(groups.items()):
        lesson = c.lesson(lid)
        if not lesson or not lesson_matches(lesson.get('name', ''), code):
            raise RuntimeError(f'Lesson identity mismatch: {code} / {lid}')
        level = int(code.split('-')[1][1:])
        kind = 't1' if level == 1 else ('doc' if all(' - Đọc - ' in d['title'] for d in decks) else 'nv')
        rows.append(dict(code=code, level=level, kind=kind, lesson_id=lid,
                         title=lesson['name'], before=lesson,
                         decks=[{'id': d['id'], 'title': d['title']} for d in decks]))
        print(f'{code} {kind} bài {lid}', flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / 'inventory.json'
    if path.exists():
        raise RuntimeError('Inventory exists; preserve original snapshot')
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    print(f'TOTAL {len(rows)} lessons / {len(set(r["code"] for r in rows))} exams', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('codes', nargs='*', help='Only these exam codes; omitted means all existing TOPIK lessons')
    args = parser.parse_args()
    if any(not re.fullmatch(r'PBT-T[12]-\d{4}', code) for code in args.codes):
        parser.error('Invalid exam code')
    inventory(args.codes)

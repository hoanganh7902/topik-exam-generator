"""TOPIK pricing: 1–20 free, 21+ at 5 MiCoin per lesson; patch price only."""
import argparse
import fcntl
import json
import re
from decimal import Decimal
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity, lesson_matches, PRICING_ENABLED

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'ouput/lesson-prices-20261212'
PROTECTED = ('id', 'name', 'type', 'content', 'file_name', 'audience', 'topic_id',
             'attachments', 'relates', 'thumbnail', 'thumbnail2')


def eligible(code, min_number=21, max_number=None):
    match = re.fullmatch(r'PBT-T[12]-(\d{4})', code)
    return bool(match and int(match[1]) >= min_number and (max_number is None or int(match[1]) <= max_number))


def verify(before, after):
    if not after or Decimal(str(after.get('price'))) != 5:
        raise RuntimeError('Price read-back is not 5 MiCoin')
    for key in PROTECTED:
        if before.get(key) != after.get(key):
            raise RuntimeError('Unexpected lesson change: ' + key)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--min-number', type=int, default=21)
    parser.add_argument('--max-number', type=int)
    parser.add_argument('--out-dir', type=Path, default=OUT / 'from21')
    args = parser.parse_args()
    if not PRICING_ENABLED:
        print('Đặt giá đang TẠM TẮT (exam_naming.PRICING_ENABLED=False); không đổi giá bài nào.')
        return
    if args.min_number < 21 or (args.max_number is not None and args.max_number < args.min_number):
        parser.error('Price changes must start at 21 or higher, with a valid range')
    output = args.out_dir
    output.mkdir(parents=True, exist_ok=True)
    state = ROOT / 'skill/miwiz/automation/outputs/state-api'
    with (state / '.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if any(p.name != '.scheduled-upload.lock' for p in state.glob('*.lock')):
            raise RuntimeError('Another upload is active')
        client = Client(); client.login()
        path = output / 'inventory.json'
        if not path.exists():
            links = {}
            for deck in client.my_decks():
                identity = deck_identity(deck['title'])
                if identity and eligible(identity[0], args.min_number, args.max_number) and deck.get('lesson_id'):
                    lid = deck['lesson_id']
                    if lid in links and links[lid] != identity[0]:
                        raise RuntimeError('Conflicting lesson identity')
                    links[lid] = identity[0]
            rows = []
            for lid, code in sorted(links.items()):
                lesson = client.lesson(lid)
                if not lesson or not lesson_matches(lesson.get('name', ''), code):
                    raise RuntimeError(f'Wrong lesson: {code}/{lid}')
                rows.append(dict(code=code, lesson_id=lid, before=lesson))
            path.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
        rows = json.loads(path.read_text())
        receipts = output / 'receipts'; receipts.mkdir(exist_ok=True)
        print(f'SELECTED {len(rows)} lessons', flush=True)
        for i, row in enumerate(rows, 1):
            code, lid = row['code'], row['lesson_id']
            if not eligible(code, args.min_number, args.max_number):
                raise RuntimeError('Out-of-scope exam')
            if not args.apply:
                print(f'{code} bài {lid}: {row["before"].get("price")} → 5', flush=True)
                continue
            current = client.lesson(lid)
            if not current or current.get('id') != lid or current.get('name') != row['before']['name']:
                raise RuntimeError('Lesson identity changed')
            if Decimal(str(current.get('price') or 0)) != 5:
                client.ok('PATCH', f'/api/v2/lessons/{lid}', {'price': 5})
            after = client.lesson(lid)
            verify(row['before'], after)
            (receipts / f'{lid}.json').write_text(json.dumps(dict(code=code, lesson_id=lid,
                old_price=row['before'].get('price'), new_price=after['price'], status='verified'), ensure_ascii=False, indent=2))
            print(f'{i}/{len(rows)} VERIFIED {code} bài {lid}: 5 MiCoin', flush=True)


if __name__ == '__main__':
    main()

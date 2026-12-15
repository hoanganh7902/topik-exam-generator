"""Backfill approved thumbnails on existing TOPIK decks; never create decks/cards.

Default prepares a fresh inventory and local images. --apply patches only thumbnail.
"""
import argparse
import fcntl
import hashlib
import json
import re
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity
from render_deck_thumbnails import ROOT, COUNTS, render_deck, verify_deck_thumbnail

OUT = ROOT / 'ouput/deck-thumbnail-backfill'
PROTECTED = ('id', 'title', 'lesson_id', 'flashcard_count', 'is_public', 'price')


def identify(deck):
    identity = deck_identity(deck['title'])
    if not identity:
        return None
    code, kind = identity
    level = code.split('-')[1][1:]
    expected = COUNTS[int(level)].get(kind)
    if not expected or deck.get('flashcard_count') != expected or not deck.get('lesson_id'):
        raise RuntimeError(f'{code} {kind}: wrong card count or missing lesson')
    return dict(code=code, kind=kind, deck_id=deck['id'], title=deck['title'], lesson_id=deck['lesson_id'])


def verify_identity(row, remote):
    if remote.get('id') != row['deck_id'] or remote.get('title') != row['title']:
        raise RuntimeError('Deck identity mismatch')
    if remote.get('lesson_id') != row['lesson_id']:
        raise RuntimeError('Deck lesson link changed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--limit', type=int)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    state = ROOT / 'skill/miwiz/automation/outputs/state-api'
    with (state / '.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if any(p.name != '.scheduled-upload.lock' for p in state.glob('*.lock')):
            raise RuntimeError('Another upload is active')
        client = Client(); client.login()
        inventory = OUT / 'inventory.json'
        if not inventory.exists():
            rows = [row for deck in client.my_decks() if (row := identify(deck))]
            rows.sort(key=lambda row: (row['code'], row['kind']))
            if len({(row['code'], row['kind']) for row in rows}) != len(rows):
                raise RuntimeError('Duplicate TOPIK decks; stop before mutation')
            inventory.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
        rows = json.loads(inventory.read_text())
        if args.limit:
            rows = rows[:args.limit]
        receipts = OUT / 'receipts'; receipts.mkdir(exist_ok=True)
        for i, row in enumerate(rows, 1):
            path = render_deck(row['code'], row['kind'], OUT)
            if not args.apply:
                print(f'{i}/{len(rows)} READY {row["code"]} {row["kind"]}', flush=True)
                continue
            remote = client.ok('GET', f'/api/deck/{row["deck_id"]}')['data']['deck']
            verify_identity(row, remote)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            receipt = receipts / f'{row["deck_id"]}.json'
            saved = json.loads(receipt.read_text()) if receipt.exists() else None
            url = saved['url'] if saved and saved['sha256'] == digest else client.upload(str(path))
            if not saved or saved['sha256'] != digest:
                saved = dict(row, before=remote, sha256=digest, url=url, status='pending')
                receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            if remote.get('thumbnail') != url:
                client.ok('PATCH', f'/api/v2/decks/{row["deck_id"]}', {'thumbnail': url})
            after = verify_deck_thumbnail(client, row['deck_id'], url, path)
            verify_identity(row, after)
            for key in PROTECTED:
                if after.get(key) != saved['before'].get(key):
                    raise RuntimeError('Unexpected deck change: ' + key)
            saved['status'] = 'verified'
            receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            print(f'{i}/{len(rows)} VERIFIED {row["code"]} {row["kind"]} deck {row["deck_id"]}', flush=True)
        print(f'DONE {len(rows)} decks ({"verified" if args.apply else "prepared"})', flush=True)


if __name__ == '__main__':
    main()

"""Rename existing TOPIK lessons/decks to approved titles; patch name/title only."""
import argparse
import fcntl
import json
import re
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity, deck_title, lesson_title, parts

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'ouput/rename-titles-20261212'
LESSON_FIELDS = ('id', 'price', 'audience', 'type', 'content', 'file_name', 'topic_id',
                 'attachments', 'relates', 'thumbnail', 'thumbnail2')
DECK_FIELDS = ('id', 'lesson_id', 'price', 'is_public', 'type', 'flashcard_count', 'thumbnail')


def new_lesson_title(code, name, kind):
    level, number = parts(code)
    old = re.fullmatch(r'\[' + re.escape(code) + r'\] Đề tham khảo số ' + str(number) + r' - (.+)', name)
    modern = re.fullmatch(r'Đề luyện thi TOPIK ' + level + r' số ' + str(number) + r' - (.+)', name)
    match = old or modern
    if not match:
        raise RuntimeError(f'Unrecognized lesson title: {code}: {name}')
    korean = match[1]
    if level == 'II':
        suffix = ' - Nghe + Viết' if kind == 'nv' else ' - Đọc'
        if not korean.endswith(suffix):
            raise RuntimeError('TOPIK II lesson skill suffix mismatch')
        korean = korean[:-len(suffix)]
    if not re.search('[가-힣]', korean):
        raise RuntimeError('Missing Korean lesson heading')
    return lesson_title(code, korean, kind if level == 'II' else None)


def verify_change(before, after, target, object_type):
    field = 'name' if object_type == 'lesson' else 'title'
    if not after or after.get(field) != target:
        raise RuntimeError('Title read-back mismatch')
    fields = LESSON_FIELDS if object_type == 'lesson' else DECK_FIELDS
    for key in fields:
        if before.get(key) != after.get(key):
            raise RuntimeError('Unexpected change: ' + key)


def prepare(client):
    decks, groups = [], {}
    for deck in client.my_decks():
        identity = deck_identity(deck['title'])
        if not identity:
            continue
        code, kind = identity
        if not deck.get('lesson_id'):
            raise RuntimeError(f'{code}: unattached deck')
        if (code, kind) in {(r['code'], r['kind']) for r in decks}:
            raise RuntimeError(f'{code}: duplicate {kind}')
        decks.append(dict(code=code, kind=kind, id=deck['id'], title=deck['title'],
                          lesson_id=deck['lesson_id'], target=deck_title(code, kind), object_type='deck'))
        groups.setdefault((code, deck['lesson_id']), []).append(kind)
    lessons = []
    for (code, lid), kinds in sorted(groups.items()):
        kind = 't1' if '-T1-' in code else ('doc' if kinds == ['doc'] else 'nv')
        if set(kinds) != ({'nghe', 'doc'} if kind == 't1' else {'doc'} if kind == 'doc' else {'nghe', 'viet'}):
            raise RuntimeError(f'{code}: unexpected lesson/deck grouping')
        remote = client.lesson(lid)
        if not remote or remote.get('id') != lid:
            raise RuntimeError('Lesson ID mismatch')
        target = new_lesson_title(code, remote['name'], kind)
        lessons.append(dict(code=code, kind=kind, id=lid, title=remote['name'], target=target,
                            before=remote, object_type='lesson'))
    return lessons + sorted(decks, key=lambda r: (r['code'], r['kind']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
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
            rows = prepare(client)
            inventory.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
        rows = json.loads(inventory.read_text())
        print(f'SELECTED {sum(r["object_type"] == "lesson" for r in rows)} lessons, {sum(r["object_type"] == "deck" for r in rows)} decks', flush=True)
        receipts = OUT / 'receipts'; receipts.mkdir(exist_ok=True)
        for i, row in enumerate(rows, 1):
            if not args.apply:
                print(row['target'], flush=True)
                continue
            lesson = row['object_type'] == 'lesson'
            field = 'name' if lesson else 'title'
            def read():
                return client.lesson(row['id']) if lesson else client.ok('GET', f'/api/deck/{row["id"]}')['data']['deck']
            current = read()
            if not current or current.get('id') != row['id'] or current.get(field) not in (row['title'], row['target']):
                raise RuntimeError('Remote identity/name changed since inventory')
            if not lesson and current.get('lesson_id') != row['lesson_id']:
                raise RuntimeError('Deck lesson link changed')
            receipt = receipts / f'{row["object_type"]}-{row["id"]}.json'
            saved = json.loads(receipt.read_text()) if receipt.exists() else dict(row, before=current, status='pending')
            receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            if current.get(field) != row['target']:
                route = 'lessons' if lesson else 'decks'
                client.ok('PATCH', f'/api/v2/{route}/{row["id"]}', {field: row['target']})
            after = read()
            verify_change(saved['before'], after, row['target'], row['object_type'])
            saved.update(status='verified', share_url=after.get('share_url'))
            receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            print(f'{i}/{len(rows)} VERIFIED {row["code"]} {row["object_type"]} {row["id"]}', flush=True)


if __name__ == '__main__':
    main()

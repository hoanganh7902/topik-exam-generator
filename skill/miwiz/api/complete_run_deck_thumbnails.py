"""Complete approved deck thumbnails only for an existing receipt in one scheduled run."""
import argparse
import fcntl
import json
import re
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity
from render_deck_thumbnails import ROOT, render_deck, verify_deck_thumbnail


def complete(code, rec, directory, client):
    expected = {'nghe': 30, 'doc': 40} if '-T1-' in code else {'nghe': 50, 'viet': 4, 'doc': 50}
    if rec.get('ma') != code or rec.get('so_the') != expected or set(rec.get('bo_the', {})) != set(expected):
        raise RuntimeError('Receipt incomplete or wrong exam')
    before = {}
    # Validate every target before any upload or mutation.
    for kind, count in expected.items():
        deck_id = rec['bo_the'][kind]
        remote = client.ok('GET', f'/api/deck/{deck_id}')['data']['deck']
        skill = {'nghe': 'Nghe', 'doc': 'Đọc', 'viet': 'Viết'}[kind]
        if (remote.get('id') != deck_id or deck_identity(remote.get('title', '')) != (code, kind)
                or remote.get('lesson_id') not in rec['bai'].values()
                or remote.get('flashcard_count') != count):
            raise RuntimeError('Remote deck identity/count/link mismatch')
        before[kind] = remote
    for kind in expected:
        deck_id = rec['bo_the'][kind]
        path = render_deck(code, kind, directory)
        url = rec.get('deck_thumbnails', {}).get(kind)
        if not url:
            url = client.upload(str(path))
            rec.setdefault('deck_thumbnails', {})[kind] = url
        if before[kind].get('thumbnail') != url:
            client.ok('PATCH', f'/api/v2/decks/{deck_id}', {'thumbnail': url})
        after = verify_deck_thumbnail(client, deck_id, url, path)
        for key in ('id', 'title', 'lesson_id', 'flashcard_count', 'is_public', 'price'):
            if after.get(key) != before[kind].get(key):
                raise RuntimeError('Unexpected deck change: ' + key)
        print(f'{code} {kind}: thumbnail verified', flush=True)
    rec['deck_thumbnails_verified'] = True
    return rec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_id')
    parser.add_argument('code')
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,90}', args.run_id) or not re.fullmatch(r'PBT-T[12]-\d{4}', args.code):
        raise ValueError('Invalid run/exam')
    outputs = ROOT / 'skill/miwiz/automation/outputs'
    run = json.loads((outputs / 'scheduled-runs' / f'{args.run_id}.json').read_text())
    if args.code not in run.get('codes', []):
        raise RuntimeError('Exam does not belong to scheduled run')
    state = outputs / 'state-api'
    target = state / f'{args.code}.json'
    rec = json.loads(target.read_text())
    directory = ROOT / 'ouput' / ('Topik1' if '-T1-' in args.code else 'Topik2') / args.code
    with (state / '.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if any(p.name != '.scheduled-upload.lock' for p in state.glob('*.lock')):
            raise RuntimeError('Another upload is active')
        client = Client(); client.login()
        try:
            complete(args.code, rec, directory, client)
        finally:
            # Persist each uploaded URL even if a later read-back fails; retries reuse it.
            temporary = target.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(rec, ensure_ascii=False, indent=2))
            temporary.replace(target)


if __name__ == '__main__':
    main()

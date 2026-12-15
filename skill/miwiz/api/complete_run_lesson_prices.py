"""Apply the current fixed lesson price to receipts owned by one scheduled run."""
import argparse
import fcntl
import json
import re
from decimal import Decimal
from pathlib import Path
from miwiz_api import Client
from exam_naming import deck_identity, lesson_matches, lesson_price, PRICING_ENABLED
from set_exam_lesson_prices import verify

ROOT = Path(__file__).resolve().parents[3]


def complete(code, run, rec, client):
    if code not in run.get('codes', []):
        raise RuntimeError('Exam does not belong to scheduled run')
    expected = {'nghe': 30, 'doc': 40} if '-T1-' in code else {'nghe': 50, 'viet': 4, 'doc': 50}
    lessons = {'bai'} if '-T1-' in code else {'nv', 'doc'}
    if (lesson_price(code) != 5 or rec.get('ma') != code or rec.get('so_the') != expected
            or set(rec.get('bo_the', {})) != set(expected) or set(rec.get('bai', {})) != lessons
            or len(set(rec['bai'].values())) != len(lessons)):
        raise RuntimeError('Receipt incomplete, wrong exam, or no price change required')
    before = {}
    # Validate all IDs, names, counts and links before any mutation.
    for part, lid in rec['bai'].items():
        remote = client.lesson(lid)
        if not remote or remote.get('id') != lid or not lesson_matches(remote.get('name', ''), code):
            raise RuntimeError('Remote lesson identity mismatch')
        suffix = {'nv': ' - Nghe + Viết', 'doc': ' - Đọc'}.get(part)
        if suffix and not remote['name'].endswith(suffix):
            raise RuntimeError('Remote lesson skill mismatch')
        before[part] = remote
    for kind, count in expected.items():
        deck_id = rec['bo_the'][kind]
        deck = client.ok('GET', f'/api/deck/{deck_id}')['data']['deck']
        part = 'bai' if '-T1-' in code else ('doc' if kind == 'doc' else 'nv')
        if (deck.get('id') != deck_id or deck_identity(deck.get('title', '')) != (code, kind)
                or deck.get('lesson_id') != rec['bai'][part] or deck.get('flashcard_count') != count):
            raise RuntimeError('Remote deck identity/count/link mismatch')
    result = []
    for part, original in before.items():
        lid = rec['bai'][part]
        if Decimal(str(original.get('price') or 0)) != 5:
            client.ok('PATCH', f'/api/v2/lessons/{lid}', {'price': 5})
        after = client.lesson(lid)
        verify(original, after)
        url = after.get('share_url')
        if isinstance(url, str) and re.fullmatch(r'https://miwiz\.net/[A-Za-z0-9/_?=&%.-]+', url):
            rec.setdefault('url', {})[part] = url
        result.append(dict(lesson_id=lid, old_price=original.get('price'), new_price=after['price'], status='verified'))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_id')
    parser.add_argument('code')
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,90}', args.run_id) or not re.fullmatch(r'PBT-T[12]-\d{4}', args.code):
        raise ValueError('Invalid run/exam')
    if not PRICING_ENABLED:
        print(json.dumps({'exam': args.code, 'prices': [], 'skipped': 'pricing disabled (exam_naming.PRICING_ENABLED=False)'}, ensure_ascii=False))
        return
    outputs = ROOT / 'skill/miwiz/automation/outputs'
    run = json.loads((outputs / 'scheduled-runs' / f'{args.run_id}.json').read_text())
    state = outputs / 'state-api'
    target = state / f'{args.code}.json'
    rec = json.loads(target.read_text())
    with (state / '.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if any(p.name != '.scheduled-upload.lock' for p in state.glob('*.lock')):
            raise RuntimeError('Another upload is active')
        client = Client(); client.login()
        result = complete(args.code, run, rec, client)
        proof = outputs / 'scheduled-runs' / f'{args.run_id}-{args.code}-prices.json'
        previous = json.loads(proof.read_text()) if proof.exists() else []
        proof.write_text(json.dumps(previous + result, ensure_ascii=False, indent=2))
        temporary = target.with_suffix('.json.tmp')
        temporary.write_text(json.dumps(rec, ensure_ascii=False, indent=2))
        temporary.replace(target)
        print(json.dumps({'exam': args.code, 'prices': result}, ensure_ascii=False))


if __name__ == '__main__':
    main()

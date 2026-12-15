"""Audit live TOPIK title/price/thumbnail bytes, optionally repair mismatches."""
import argparse
import concurrent.futures as cf
import fcntl
import hashlib
import io
import json
import urllib.request
from pathlib import Path
from PIL import Image, ImageChops, ImageStat
from miwiz_api import Client, lesson_thumbnail_src, UA
from exam_naming import deck_identity, deck_title, lesson_price, PRICING_ENABLED
from rename_exam_titles import new_lesson_title
from render_exam_thumbnails import render, ROOT
from render_deck_thumbnails import render_deck

OUT = ROOT / 'ouput/catalog-audit-20261212'


def check_image(url, expected):
    if not url:
        return 'missing'
    if not isinstance(url, str) or not url.startswith('https://'):
        return 'invalid_url'
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=35) as response:
            raw = response.read(8_000_001)
        if len(raw) > 8_000_000:
            return 'oversized'
        local = Path(expected).read_bytes()
        if hashlib.sha256(raw).digest() == hashlib.sha256(local).digest():
            return 'ok'
        with Image.open(io.BytesIO(raw)) as actual, Image.open(expected) as wanted:
            if actual.size != wanted.size:
                return 'wrong_dimensions'
            error = ImageStat.Stat(ImageChops.difference(actual.convert('RGB'), wanted.convert('RGB'))).mean
            return 'ok' if max(error) < 0.5 else 'wrong_image'
    except Exception as exc:
        return 'unreadable:' + type(exc).__name__


def expected_values(row, remote):
    if row['type'] == 'deck':
        return {'title': deck_title(row['code'], row['kind'])}
    return {'name': new_lesson_title(row['code'], remote['name'], row['kind']), 'price': lesson_price(row['code'])}


def metadata_issues(row, remote, wanted):
    issues = []
    field = 'name' if row['type'] == 'lesson' else 'title'
    if remote.get(field) != wanted[field]:
        issues.append('title')
    if PRICING_ENABLED and row['type'] == 'lesson' and float(remote.get('price') or 0) != wanted['price']:
        issues.append('price')
    if row['type'] == 'deck' and float(remote.get('price') or 0) != 0:
        issues.append('separate_deck_price')
    return issues


def discover(client):
    known = {}
    old = ROOT / 'ouput/rename-titles-20261212/inventory.json'
    if old.exists():
        for r in json.loads(old.read_text()):
            if r['object_type'] == 'deck':
                known[r['id']] = (r['code'], r['kind'])
    rows, groups, unknown = [], {}, []
    for deck in client.my_decks():
        identity = deck_identity(deck['title']) or known.get(deck['id'])
        if not identity:
            if 'TOPIK' in deck['title'] and not deck['title'].startswith('[THỬ'):
                unknown.append({'id': deck['id'], 'title': deck['title']})
            continue
        code, kind = identity
        if not deck.get('lesson_id'):
            raise RuntimeError(f'Unattached TOPIK deck: {code}/{kind}')
        rows.append(dict(type='deck', code=code, kind=kind, id=deck['id'], lesson_id=deck['lesson_id']))
        groups.setdefault((code, deck['lesson_id']), []).append(kind)
    if len({(r['code'], r['kind']) for r in rows}) != len(rows):
        raise RuntimeError('Duplicate exam/skill decks; manual reconciliation needed')
    lessons = []
    for (code, lid), skills in sorted(groups.items()):
        kind = 't1' if '-T1-' in code else ('doc' if set(skills) == {'doc'} else 'nv')
        expected = {'nghe', 'doc'} if kind == 't1' else {'doc'} if kind == 'doc' else {'nghe', 'viet'}
        if set(skills) != expected:
            raise RuntimeError(f'Incomplete lesson/deck grouping: {code}/{lid}')
        lessons.append(dict(type='lesson', code=code, kind=kind, id=lid))
    return lessons + rows, unknown


def read(client, row):
    return client.lesson(row['id']) if row['type'] == 'lesson' else client.ok('GET', f'/api/deck/{row["id"]}')['data']['deck']


def audit_one(client, row):
    remote = read(client, row)
    if not remote or remote.get('id') != row['id']:
        raise RuntimeError('Remote identity mismatch')
    if row['type'] == 'deck' and remote.get('lesson_id') != row['lesson_id']:
        raise RuntimeError('Deck link mismatch')
    wanted = expected_values(row, remote)
    if row['type'] == 'lesson':
        path = render({'code': row['code'], 'kind': row['kind'], 'level': 1 if '-T1-' in row['code'] else 2}, OUT / 'images')
        url = lesson_thumbnail_src(remote.get('thumbnail2'))
    else:
        path = render_deck(row['code'], row['kind'], OUT / 'images')
        url = remote.get('thumbnail')
    image_status = check_image(url, path)
    issues = metadata_issues(row, remote, wanted)
    if image_status != 'ok':
        issues.append('thumbnail:' + image_status)
    return dict(row, before=remote, wanted=wanted, image=str(path), image_status=image_status, issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repair', action='store_true')
    parser.add_argument('--use-report', action='store_true', help='Repair saved before.json, with fresh identity checks')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with (ROOT / 'skill/miwiz/automation/outputs/state-api/.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = ROOT / 'skill/miwiz/automation/outputs/state-api'
        if any(p.name != '.scheduled-upload.lock' for p in state.glob('*.lock')):
            raise RuntimeError('Another upload is active')
        client = Client(); client.login()
        if args.use_report:
            if not args.repair:
                parser.error('--use-report requires --repair')
            report = json.loads((OUT / 'before.json').read_text())
            results, unknown = report['rows'], report['unclassified']
        else:
            rows, unknown = discover(client)
            print(f'AUDIT {len(rows)} objects; unclassified={len(unknown)}', flush=True)
            results = []
            with cf.ThreadPoolExecutor(4) as workers:
                for i, result in enumerate(workers.map(lambda r: audit_one(client, r), rows), 1):
                    results.append(result)
                    print(f'{i}/{len(rows)} {result["code"]} {result["type"]} {result["kind"]}: {result["issues"] or "OK"}', flush=True)
            (OUT / 'before.json').write_text(json.dumps({'rows': results, 'unclassified': unknown}, ensure_ascii=False, indent=2))
        bad = [r for r in results if r['issues']]
        print(f'ISSUES {len(bad)} objects', flush=True)
        if not args.repair:
            return
        receipts = OUT / 'repairs'; receipts.mkdir(exist_ok=True)
        for i, row in enumerate(bad, 1):
            current = read(client, row)
            if not current or current.get('id') != row['id']:
                raise RuntimeError('Identity changed during audit')
            if row['type'] == 'deck' and current.get('lesson_id') != row['lesson_id']:
                raise RuntimeError('Deck link changed during audit')
            field = 'name' if row['type'] == 'lesson' else 'title'
            if current.get(field) != row['before'].get(field):
                raise RuntimeError('Title changed during audit')
            body = {}
            if 'title' in row['issues']:
                body[field] = row['wanted'][field]
            if 'price' in row['issues']:
                body['price'] = row['wanted']['price']
            if row['image_status'] != 'ok':
                url = client.upload(row['image'])
                body['thumbnail'] = url
                if row['type'] == 'lesson':
                    body['thumbnail2'] = url
            if body:
                route = 'lessons' if row['type'] == 'lesson' else 'decks'
                target = receipts / f'{row["type"]}-{row["id"]}.json'
                target.write_text(json.dumps(dict(row, patch=body, status='pending'), ensure_ascii=False, indent=2))
                client.ok('PATCH', f'/api/v2/{route}/{row["id"]}', body)
                after = audit_one(client, row)
                for key in ('id', 'content', 'attachments', 'relates', 'lesson_id', 'flashcard_count', 'audience', 'is_public'):
                    if current.get(key) != after['before'].get(key):
                        raise RuntimeError('Unexpected mutation: ' + key)
                target.write_text(json.dumps(dict(after, patch=body, status='verified' if not after['issues'] else 'unresolved'), ensure_ascii=False, indent=2))
                results[results.index(row)] = after
            print(f'REPAIR {i}/{len(bad)} {row["code"]} {row["type"]} {row["kind"]}', flush=True)
        remaining = [r for r in results if r['issues']]
        summary = {'total': len(results), 'lessons': sum(r['type']=='lesson' for r in results),
                   'decks': sum(r['type']=='deck' for r in results), 'initial_issues': len(bad),
                   'remaining': [{'code': r['code'], 'type': r['type'], 'kind': r['kind'], 'issues': r['issues']} for r in remaining], 'unclassified': unknown}
        (OUT / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
        print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()

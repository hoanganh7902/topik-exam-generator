"""Apply prepared thumbnails to inventoried existing lessons, with read-back receipts.

No lesson/deck creation. Run without --apply for an offline file check.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
from miwiz_api import Client, lesson_thumbnail_src
from exam_naming import lesson_matches

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(os.environ.get('TOPIK_THUMBNAIL_RUN_DIR', str(ROOT / 'ouput/thumbnails-miwiz')))
PROTECTED = ('id', 'name', 'content', 'type', 'file_name', 'audience', 'topic_id',
             'attachments', 'relates', 'price')


def validate_identity(row, lesson):
    if not lesson or lesson.get('id') != row['lesson_id']:
        raise RuntimeError('Wrong lesson ID')
    if not lesson_matches(lesson.get('name', ''), row['code']):
        raise RuntimeError('Wrong exam code')
    if lesson['name'] != row['title']:
        raise RuntimeError('Lesson renamed since inventory')


def verify(before, after, url):
    if after.get('thumbnail') != url:
        raise RuntimeError('Thumbnail read-back mismatch')
    if lesson_thumbnail_src(after.get('thumbnail2')) != url:
        raise RuntimeError('Visible thumbnail2 read-back mismatch')
    for key in PROTECTED:
        if before.get(key) != after.get(key):
            raise RuntimeError('Unexpected change to ' + key)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--apply', action='store_true')
    p.add_argument('--limit', type=int)
    a = p.parse_args()
    rows = json.loads((OUT / 'inventory.json').read_text())
    if a.limit:
        rows = rows[:a.limit]
    for row in rows:
        file = OUT / f'{row["code"]}-{row["kind"]}.png'
        if not file.is_file() or file.stat().st_size < 10000:
            raise RuntimeError(f'Missing/invalid thumbnail: {file}')
    if not a.apply:
        print(f'Files ready: {len(rows)}')
        return
    state = ROOT / 'skill/miwiz/automation/outputs/state-api'
    with (state / '.scheduled-upload.lock').open('a') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = [f for f in state.glob('*.lock') if f.name != '.scheduled-upload.lock']
        if active:
            raise RuntimeError('Other upload lock present')
        c = Client()
        c.login()
        receipts = OUT / 'receipts'
        receipts.mkdir(exist_ok=True)
        for n, row in enumerate(rows, 1):
            file = OUT / f'{row["code"]}-{row["kind"]}.png'
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            receipt = receipts / f'{row["lesson_id"]}.json'
            current = c.lesson(row['lesson_id'])
            validate_identity(row, current)
            saved = json.loads(receipt.read_text()) if receipt.exists() else None
            if saved and saved['sha256'] == digest and lesson_thumbnail_src(current.get('thumbnail2')) == saved['url']:
                verify(saved['before'], current, saved['url'])
                if c.head_size(saved['url']) != file.stat().st_size:
                    raise RuntimeError('Uploaded file size mismatch')
                saved['status'] = 'verified'
                saved['thumbnail2_verified'] = True
                receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
                print(f'{n}/{len(rows)} VERIFIED {row["code"]} {row["kind"]}', flush=True)
                continue
            url = saved['url'] if saved and saved['sha256'] == digest else c.upload(str(file))
            # Save rollback data BEFORE mutation, including a recoverable pending URL.
            saved = dict(code=row['code'], kind=row['kind'], lesson_id=row['lesson_id'],
                         sha256=digest, url=url, before=current, status='pending')
            receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            c.ok('PATCH', f'/api/v2/lessons/{row["lesson_id"]}', {'thumbnail': url, 'thumbnail2': url})
            after = c.lesson(row['lesson_id'])
            verify(current, after, url)
            if c.head_size(url) != file.stat().st_size:
                raise RuntimeError('Uploaded file size mismatch')
            saved['status'] = 'verified'
            saved['thumbnail2_verified'] = True
            saved['after_thumbnail'] = after['thumbnail']
            receipt.write_text(json.dumps(saved, ensure_ascii=False, indent=2))
            print(f'{n}/{len(rows)} UPDATED {row["code"]} {row["kind"]} bài {row["lesson_id"]}', flush=True)


if __name__ == '__main__':
    main()

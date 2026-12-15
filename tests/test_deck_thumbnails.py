"""Offline tests for fixed deck assets and publication read-back gates."""
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from render_deck_thumbnails import ASSETS, COUNTS, render_deck, verify_deck_thumbnail
from backfill_deck_thumbnails import identify, verify_identity


class DeckThumbnailTests(unittest.TestCase):
    def test_backfill_only_accepts_attached_exact_topik_decks(self):
        deck = dict(id=10, title='[PBT-T1-0070] Đề tham khảo số 70 - Đọc - TOPIK I', flashcard_count=40, lesson_id=20)
        row = identify(deck)
        self.assertEqual(row['kind'], 'doc')
        verify_identity(row, deck)
        for change in ({'id': 11}, {'lesson_id': 21}, {'title': 'unrelated'}):
            with self.assertRaises(RuntimeError):
                verify_identity(row, dict(deck, **change))
        self.assertIsNone(identify(dict(deck, title='Unrelated deck')))
        for change in ({'flashcard_count': 39}, {'lesson_id': None}):
            with self.assertRaises(RuntimeError):
                identify(dict(deck, **change))

    def test_every_variant_keeps_approved_layout_above_footer(self):
        with tempfile.TemporaryDirectory() as temp:
            for level, kinds in COUNTS.items():
                for kind in kinds:
                    code = f'PBT-T{level}-0099'
                    path = render_deck(code, kind, temp)
                    with Image.open(path) as actual, Image.open(ASSETS / f't{level}-{kind}.png') as base:
                        self.assertIsNone(ImageChops.difference(actual.crop((0,0,actual.width,585)), base.crop((0,0,base.width,585))).getbbox())
                    with self.assertRaises(ValueError):
                        render_deck('PBT-T1-0099', 'viet', temp)

    def test_missing_wrong_or_truncated_deck_image_blocks_completion(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'sample.png'; path.write_bytes(b'abc')
            remote = {'thumbnail': 'expected'}
            client = SimpleNamespace(ok=lambda *a: {'data': {'deck': remote}}, head_size=lambda _: 3)
            verify_deck_thumbnail(client, 1, 'expected', path)
            remote['thumbnail'] = None
            with self.assertRaisesRegex(RuntimeError, 'mismatch'):
                verify_deck_thumbnail(client, 1, 'expected', path)
            remote['thumbnail'] = 'expected'
            client.head_size = lambda _: 2
            with self.assertRaisesRegex(RuntimeError, 'size'):
                verify_deck_thumbnail(client, 1, 'expected', path)


if __name__ == '__main__':
    unittest.main()

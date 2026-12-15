"""Safety checks for the thumbnail-only lesson updater (offline)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from update_exam_thumbnails import validate_identity, verify
from miwiz_api import lesson_thumbnail_src


class ThumbnailSafetyTests(unittest.TestCase):
    def test_current_web_contract_never_falls_back_to_legacy(self):
        self.assertEqual(lesson_thumbnail_src(['', {'url': ' image.png '}]), 'image.png')
        self.assertEqual(lesson_thumbnail_src(['']), '')
        before = dict(id=1, thumbnail='image.png', thumbnail2=[''])
        with self.assertRaisesRegex(RuntimeError, 'thumbnail2'):
            verify(before, before, 'image.png')

    def setUp(self):
        self.row = dict(code='PBT-T1-0001', lesson_id=1,
                        title='[PBT-T1-0001] Đề tham khảo số 1')
        self.before = dict(id=1, name=self.row['title'], content='exam.pdf',
                           audience='public', attachments=[{'file_name': 'answers.pdf'}],
                           thumbnail=None, relates=[2])

    def test_identity_rejects_other_lesson_or_exam(self):
        validate_identity(self.row, self.before)
        for change in ({'id': 2}, {'name': '[PBT-T2-0001] other'}, {'name': self.row['title'] + ' renamed'}):
            with self.assertRaises(RuntimeError):
                validate_identity(self.row, dict(self.before, **change))

    def test_thumbnail_only_change_passes(self):
        verify(self.before, dict(self.before, thumbnail='image.png', thumbnail2=['image.png'], updated_at='new'), 'image.png')

    def test_changed_content_or_attachments_fails(self):
        for change in ({'content': 'different.pdf'}, {'attachments': []}, {'relates': []},
                       {'audience': 'only_me'}, {'thumbnail': 'wrong.png'}, {'thumbnail2': ['']}):
            after = dict(self.before, thumbnail='image.png', thumbnail2='image.png')
            after.update(change)
            with self.assertRaises(RuntimeError):
                verify(self.before, after, 'image.png')


if __name__ == '__main__':
    unittest.main()

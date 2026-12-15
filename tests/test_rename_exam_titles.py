import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from rename_exam_titles import new_lesson_title, verify_change


class RenameTests(unittest.TestCase):
    def test_korean_heading_and_idempotence(self):
        old = '[PBT-T2-0030] Đề tham khảo số 30 - 한국어능력시험 TOPIK II - 특별 제목 듣기 · 쓰기 - Nghe + Viết'
        new = new_lesson_title('PBT-T2-0030', old, 'nv')
        self.assertEqual(new, 'Đề luyện thi TOPIK II số 30 - 한국어능력시험 TOPIK II - 특별 제목 듣기 · 쓰기 - Nghe + Viết')
        self.assertEqual(new_lesson_title('PBT-T2-0030', new, 'nv'), new)
        with self.assertRaises(RuntimeError):
            new_lesson_title('PBT-T2-0031', old, 'nv')
        with self.assertRaises(RuntimeError):
            new_lesson_title('PBT-T2-0030', old, 'doc')

    def test_rename_preserves_price_thumbnail_and_links(self):
        before = dict(id=1, name='old', price=5, thumbnail2=['image'], relates=[2])
        verify_change(before, dict(before, name='new'), 'new', 'lesson')
        for change in ({'price': 0}, {'thumbnail2': []}, {'relates': []}):
            after = dict(before, name='new'); after.update(change)
            with self.assertRaises(RuntimeError):
                verify_change(before, after, 'new', 'lesson')


if __name__ == '__main__':
    unittest.main()

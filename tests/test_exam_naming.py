import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from exam_naming import deck_title, deck_identity, lesson_title, lesson_matches, lesson_price, effective_price, pdf_title_from_deck


class NamingTests(unittest.TestCase):
    def test_approved_examples(self):
        self.assertEqual(lesson_title('PBT-T1-0030', '한국어능력시험 TOPIK I'), 'Đề luyện thi TOPIK I số 30 - 한국어능력시험 TOPIK I')
        self.assertEqual(lesson_title('PBT-T2-0030', '한국어능력시험 TOPIK II 읽기', 'doc'), 'Đề luyện thi TOPIK II số 30 - 한국어능력시험 TOPIK II 읽기 - Đọc')
        for level in (1, 2):
            for kind in ('nghe', 'doc', 'viet') if level == 2 else ('nghe', 'doc'):
                code = f'PBT-T{level}-0030'
                title = deck_title(code, kind)
                self.assertNotIn(code, title)
                self.assertNotIn('câu', title)
                self.assertEqual(deck_identity(title), (code, kind))

    def test_identity_disambiguates_level_number_and_korean_skill(self):
        self.assertEqual(deck_identity('[PBT-T1-0030] Đề tham khảo số 30 - Nghe - x'), ('PBT-T1-0030', 'nghe'))
        for title in ('Luyện nghe TOPIK I số 30 - TOPIK II 듣기', 'Luyện nghe TOPIK I số 30 - TOPIK I 읽기',
                      'Luyện viết TOPIK I số 30 - TOPIK I 쓰기', '[THỬ API] Luyện nghe TOPIK I số 30 - TOPIK I 듣기'):
            self.assertIsNone(deck_identity(title))
        self.assertFalse(lesson_matches(lesson_title('PBT-T2-0030', '원문', 'doc'), 'PBT-T1-0030'))

    def test_pdf_title_independent_from_skill_title(self):
        custom = '한국어능력시험 TOPIK II - 특별 제목'
        self.assertEqual(pdf_title_from_deck({'deckName': deck_title('PBT-T2-0030', 'nghe'), 'pdf_title': custom}), custom)
        self.assertEqual(pdf_title_from_deck({'deckName': '[PBT-T2-0030] Đề tham khảo số 30 - Nghe - ' + custom}), custom)
        with self.assertRaises(ValueError):
            pdf_title_from_deck({'deckName': deck_title('PBT-T2-0030', 'nghe')})

    def test_price_boundary(self):
        for level in (1, 2):
            self.assertEqual(lesson_price(f'PBT-T{level}-0020'), 0)
            self.assertEqual(lesson_price(f'PBT-T{level}-0021'), 5)

    def test_pricing_is_disabled_by_default_and_new_lessons_are_free(self):
        import exam_naming
        self.assertFalse(exam_naming.PRICING_ENABLED)
        self.assertEqual(effective_price('PBT-T2-0078'), 0)
        exam_naming.PRICING_ENABLED = True
        try:
            self.assertEqual(effective_price('PBT-T2-0078'), 5)
            self.assertEqual(effective_price('PBT-T2-0020'), 0)
        finally:
            exam_naming.PRICING_ENABLED = False


if __name__ == '__main__':
    unittest.main()

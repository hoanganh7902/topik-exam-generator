import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from set_exam_lesson_prices import eligible, verify
from complete_run_lesson_prices import complete
from copy import deepcopy


class LessonPriceTests(unittest.TestCase):
    def fixture(self):
        code = 'PBT-T2-0064'
        rec = dict(ma=code, so_the=dict(nghe=50, viet=4, doc=50),
                   bai=dict(nv=10, doc=11), bo_the=dict(nghe=20, viet=21, doc=22))
        class Client:
            def __init__(self):
                self.lessons = {10:dict(id=10, name=f'Đề luyện thi TOPIK II số 64 - TOPIK II - Nghe + Viết', price=0),
                                11:dict(id=11, name=f'Đề luyện thi TOPIK II số 64 - TOPIK II - Đọc', price=0)}
                self.decks = {20:dict(id=20,title=f'[{code}] Đề tham khảo số 64 - Nghe - TOPIK II',lesson_id=10,flashcard_count=50),
                              21:dict(id=21,title=f'[{code}] Đề tham khảo số 64 - Viết - TOPIK II',lesson_id=10,flashcard_count=4),
                              22:dict(id=22,title=f'[{code}] Đề tham khảo số 64 - Đọc - TOPIK II',lesson_id=11,flashcard_count=50)}
                self.writes = []
            def lesson(self, lid):
                return deepcopy(self.lessons[lid])
            def ok(self, method, path, body=None):
                identity = int(path.rsplit('/', 1)[1])
                if method == 'GET':
                    return {'data': {'deck': deepcopy(self.decks[identity])}}
                self.writes.append((method, path, body))
                self.lessons[identity].update(body)
        return code, rec, Client()

    def test_scheduled_price_changes_only_owned_exact_receipt_lessons(self):
        code, rec, client = self.fixture()
        rows = complete(code, {'codes':[code]}, rec, client)
        self.assertEqual(len(rows), 2)
        self.assertEqual(client.writes, [('PATCH','/api/v2/lessons/10',{'price':5}),
                                         ('PATCH','/api/v2/lessons/11',{'price':5})])
        complete(code, {'codes':[code]}, rec, client)
        self.assertEqual(len(client.writes), 2)

    def test_scheduled_price_validates_every_target_before_writing(self):
        for change in ('run', 'receipt', 'name', 'skill', 'deck_link', 'count'):
            code, rec, client = self.fixture(); run = {'codes':[code]}
            if change == 'run': run['codes'] = []
            if change == 'receipt': rec['so_the']['doc'] = 49
            if change == 'name': client.lessons[11]['name'] = 'unrelated'
            if change == 'skill': client.lessons[11]['name'] = client.lessons[10]['name']
            if change == 'deck_link': client.decks[22]['lesson_id'] = 10
            if change == 'count': client.decks[22]['flashcard_count'] = 49
            with self.assertRaises(RuntimeError): complete(code, run, rec, client)
            self.assertEqual(client.writes, [], change)

    def test_inclusive_threshold_and_exact_codes(self):
        for level in (1, 2):
            self.assertTrue(eligible(f'PBT-T{level}-0029'))
            self.assertFalse(eligible(f'PBT-T{level}-0020'))
            self.assertTrue(eligible(f'PBT-T{level}-0030'))
            self.assertTrue(eligible(f'PBT-T{level}-0072'))
        for code in ('PBT-T3-0030', 'PBT-T1-0030-extra', '[THỬ] PBT-T1-0030'):
            self.assertFalse(eligible(code))

    def test_price_only_and_readback(self):
        before = dict(id=1, name='exam', price=0, thumbnail2=['image'], attachments=['pdf'])
        verify(before, dict(before, price='5.00'))
        for changes in ({'price': 0}, {'thumbnail2': []}, {'attachments': []}, {'name': 'other'}):
            after = dict(before, price=5); after.update(changes)
            with self.assertRaises(RuntimeError):
                verify(before, after)

    def test_confirmed_21_to_29_range(self):
        for level in (1, 2):
            for number in (21, 25, 29):
                self.assertTrue(eligible(f'PBT-T{level}-{number:04d}', 21, 29))
            for number in (1, 20, 30):
                self.assertFalse(eligible(f'PBT-T{level}-{number:04d}', 21, 29))


if __name__ == '__main__':
    unittest.main()

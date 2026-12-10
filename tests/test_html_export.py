import csv
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/scripts'))
from b10_export_html import build
from b4_gen_scripts import parse_voice_lines


class HtmlExportTests(unittest.TestCase):
    def test_voice_does_not_speak_blank_response(self):
        lines, errors = parse_voice_lines('남자 : 어디예요?\n여자 : ____\n[딩동댕]')
        self.assertEqual(lines, [('nam', '어디예요?'), ('chuong', '')])
        self.assertEqual(errors, [])

    def fixture(self, root):
        exam = root / 'PBT-T1-9999'
        exam.mkdir()
        (exam / 'audio').mkdir()
        with (exam / 'khung.tsv').open('w') as f:
            writer = csv.writer(f, delimiter='\t')
            writer.writerow(['so_cau', 'dap_an_dung', 'diem'])
            writer.writerows((n, '①', 4 if n <= 20 else 2 if n <= 50 else 3) for n in range(1, 71))
        lines = []
        for n in range(1, 71):
            points = 4 if n <= 20 else 2 if n <= 50 else 3
            lines += [f'## Nhóm {n}', '**Câu lệnh:** 알맞은 것을 고르십시오.',
                      f'### câu {n} ({points}점; dễ; đáp án ①)', '질문입니다.',
                      '① 하나 ② 둘 ③ 셋 ④ 넷', 'Nhiễu: PRIVATE DRAFT NOTE']
        lines += ['<!-- BẮT ĐẦU TỰ SINH -->']
        for n in range(31):
            lines += [f'[TỆP 1-{n:02d} | rate +0%]']
            (exam / 'audio' / f'1-{n:02d}.mp3').write_bytes(b'audio fixture')
        (exam / 'de-nhap.md').write_text('\n'.join(lines))
        return exam

    def test_exports_questions_without_private_annotations(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            exam = self.fixture(root)
            build(exam, root / 'out')
            text = (root / 'out/de-thi.html').read_text()
            self.assertEqual(text.count('<article id="q'), 70)
            self.assertNotIn('PRIVATE', text)
            self.assertNotIn('đáp án', text)
            self.assertEqual(len(list((root / 'out/voice').glob('*.mp3'))), 31)
            for n in range(1, 71):
                self.assertEqual(text.count(f'name="q{n}"'), 4)
            standalone = (root / 'out/de-thi-tuong-tac.html').read_text()
            self.assertEqual(standalone.count('src="data:audio/mpeg;base64,'), 31)
            self.assertNotIn('src="voice/', standalone)

    def test_missing_media_does_not_write_partial_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            exam = self.fixture(root)
            (exam / 'audio/1-01.mp3').unlink()
            with self.assertRaisesRegex(ValueError, 'Thiếu media'):
                build(exam, root / 'out')
            self.assertFalse((root / 'out').exists())


if __name__ == '__main__':
    unittest.main()

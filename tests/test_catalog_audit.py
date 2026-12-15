import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from unittest.mock import patch
from io import BytesIO
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skill/miwiz/api'))
from audit_exam_catalog import check_image, metadata_issues


class CatalogAuditTests(unittest.TestCase):
    def test_image_is_checked_beyond_url_presence(self):
        with tempfile.TemporaryDirectory() as temp:
            expected=Path(temp)/'image.png';Image.new('RGB',(4,4),'blue').save(expected)
            self.assertEqual(check_image(None,expected),'missing')
            self.assertEqual(check_image('file:///x',expected),'invalid_url')
            with patch('urllib.request.urlopen',return_value=BytesIO(expected.read_bytes())):
                self.assertEqual(check_image('https://example.com/image',expected),'ok')
            wrong=BytesIO();Image.new('RGB',(4,4),'yellow').save(wrong,format='PNG')
            with patch('urllib.request.urlopen',return_value=BytesIO(wrong.getvalue())):
                self.assertEqual(check_image('https://example.com/image',expected),'wrong_image')

    def test_lesson_price_and_title_are_both_audited(self):
        row={'type':'lesson'}
        with patch('audit_exam_catalog.PRICING_ENABLED',True):
            self.assertEqual(metadata_issues(row,{'name':'old','price':0},{'name':'new','price':5}),['title','price'])
            self.assertEqual(metadata_issues(row,{'name':'new','price':'5.00'},{'name':'new','price':5}),[])

    def test_price_is_not_audited_while_pricing_is_disabled(self):
        row={'type':'lesson'}
        with patch('audit_exam_catalog.PRICING_ENABLED',False):
            self.assertEqual(metadata_issues(row,{'name':'new','price':0},{'name':'new','price':5}),[])


if __name__=='__main__':
    unittest.main()

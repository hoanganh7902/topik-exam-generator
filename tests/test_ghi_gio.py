"""Kiểm thử skill/scripts/ghi_gio.py (ghi giờ từng giai đoạn)."""
import datetime, os, sys, tempfile, unittest

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "skill", "scripts"))
import ghi_gio  # noqa: E402


class TestGhiGio(unittest.TestCase):
    def test_ghi_va_tom_tat(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "PBT-T1-9999"))
            t0 = datetime.datetime(2026, 12, 8, 9, 0, 0)
            self.assertTrue(ghi_gio.ghi("PBT-T1-9999", "soan-bat-dau", tmp, bay_gio=t0))
            self.assertTrue(ghi_gio.ghi("PBT-T1-9999", "soan-xong", tmp, "70 câu", bay_gio=t0 + datetime.timedelta(minutes=90)))
            self.assertEqual(ghi_gio.tom_tat("PBT-T1-9999", tmp), ["soan-bat-dau → soan-xong: 90.0 phút (70 câu)"])

    def test_de_khong_ton_tai_khong_tao_thu_muc(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(ghi_gio.ghi("PBT-T1-0000", "x", tmp))
            self.assertFalse(os.path.exists(os.path.join(tmp, "PBT-T1-0000")))

    def test_chua_co_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(ghi_gio.tom_tat("PBT-T1-0000", tmp), [])


if __name__ == "__main__":
    unittest.main()

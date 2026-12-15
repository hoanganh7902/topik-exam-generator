import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skill", "scripts"))
import b5_round as R


def make_exam(root, trich=False):
    d = os.path.join(root, "PBT-T1-0999")
    luot = os.path.join(d, "vong1", "luot")
    os.makedirs(luot)
    open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8").write("NOI-DUNG-DE\n" + R.BD + "\nKICH-BAN-TU-SINH\n")
    open(os.path.join(d, "khung.tsv"), "w", encoding="utf-8").write("KHUNG\n")
    open(os.path.join(d, "goi-duyet-ban-ngu.md"), "w", encoding="utf-8").write("GOI-DUYET-BI-MAT\n")
    open(os.path.join(d, "vong1", "ban-mu.md"), "w", encoding="utf-8").write("BAN-MU\n")
    for name in ("giai-mu.md", "doc.md", "duyet-A.md", "duyet-B.md", "phan-xu.md", "sua-loi.md"):
        open(os.path.join(luot, name), "w", encoding="utf-8").write("LOI-GIAO " + name + "\n")
    if trich:
        open(os.path.join(luot, "de-trich.md"), "w", encoding="utf-8").write("CHI-NHOM-SUA\n")
    return d, luot


def read(luot, name):
    return open(os.path.join(luot, name), encoding="utf-8").read()


class GonTests(unittest.TestCase):
    def test_gon_attaches_blind_copy_and_exam_but_never_the_review_pack(self):
        with tempfile.TemporaryDirectory() as root:
            d, luot = make_exam(root)
            R.tu_chua(d, luot, False, True)
            self.assertIn("BAN-MU", read(luot, "giai-mu.md"))
            self.assertNotIn("NOI-DUNG-DE", read(luot, "giai-mu.md"))
            for name in ("doc.md", "duyet-A.md", "duyet-B.md"):
                text = read(luot, name)
                self.assertIn("NOI-DUNG-DE", text)
                self.assertNotIn("KICH-BAN-TU-SINH", text)
                self.assertNotIn("GOI-DUYET-BI-MAT", text)
                self.assertIn("CHẾ ĐỘ GỌN", text)
            for name in ("phan-xu.md", "sua-loi.md"):
                self.assertNotIn("NOI-DUNG-DE", read(luot, name))
                self.assertNotIn("CHẾ ĐỘ GỌN", read(luot, name))

    def test_repair_round_attaches_the_excerpt_not_the_whole_exam(self):
        with tempfile.TemporaryDirectory() as root:
            d, luot = make_exam(root, trich=True)
            R.tu_chua(d, luot, False, True)
            text = read(luot, "duyet-A.md")
            self.assertIn("CHI-NHOM-SUA", text)
            self.assertNotIn("NOI-DUNG-DE", text)

    def test_default_off_keeps_previous_behavior_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as root:
            d, luot = make_exam(root)
            R.tu_chua(d, luot, False, False)
            self.assertNotIn("BAN-MU", read(luot, "giai-mu.md"))
            R.tu_chua(d, luot, False, True)
            first = read(luot, "doc.md")
            R.tu_chua(d, luot, False, True)
            self.assertEqual(first, read(luot, "doc.md"))

    def test_noi_tuyen_still_wins_over_gon(self):
        with tempfile.TemporaryDirectory() as root:
            d, luot = make_exam(root)
            R.tu_chua(d, luot, True, True)
            self.assertIn("GOI-DUYET-BI-MAT", read(luot, "duyet-A.md"))
            self.assertNotIn("CHẾ ĐỘ GỌN", read(luot, "duyet-A.md"))


if __name__ == "__main__":
    unittest.main()

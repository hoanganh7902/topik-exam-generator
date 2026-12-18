import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skill", "scripts"))

import b5_vong as V  # noqa: E402

CB = ("Tầng 1:   CHƯA ĐẠT EVALS VÒNG 1 | CHẶN 3 | CẢNH BÁO 14 | Ghi chú 12\n"
      "Đợt 1: giao tối đa 2 agent (giải mù và duyệt bản ngữ)\n"
      "  - vong1/luot/giai-mu.md  ->  kết quả: vong1/luot/giai.json\n"
      "  - vong1/luot/duyet-A.md  ->  kết quả: vong1/luot/a.json\n"
      "Câu test tầng 2: 1, 2, 3\nCâu test tầng 3: 1, 2, 3\nDòng dài không cần in\n")


def chay_voi(ket_qua, ham, *args, **kw):
    goi = []

    def gia(script, a):
        goi.append((script, list(a)))
        return ket_qua.get(script, (0, ""))
    out = io.StringIO()
    with patch.object(V, "chay", gia), redirect_stdout(out):
        rc = ham(*args, **kw)
    return rc, goi, out.getvalue()


class TestTruoc(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = os.path.join(self.tmp.name, "exams", "pbt", "PBT-T1-9999")
        os.makedirs(self.d)
        with open(os.path.join(self.d, "de-nhap.md"), "w") as f:
            f.write("x")
        p = patch.object(V, "ROOT", self.tmp.name)
        p.start()
        self.addCleanup(p.stop)

    def test_tu_gop_parts_khi_chua_co_de_nhap_khong_can_co_gop(self):
        os.remove(os.path.join(self.d, "de-nhap.md"))
        os.makedirs(os.path.join(self.d, "parts"))
        open(os.path.join(self.d, "parts", "nghe.md"), "w").write("## Nhóm 1–4\n")
        rc, goi, out = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", gop=False, bo_qua_gen=True)
        self.assertEqual(rc, 0)
        self.assertEqual([s for s, _ in goi], ["b4_gop_phan.py", "b5_round.py"])
        self.assertEqual(goi[0][1], ["PBT-T1-9999", "--ghi-de"])
        self.assertIn("tự gộp", out)

    def test_khong_co_de_nhap_cung_khong_co_parts_thi_bao_loi_ro(self):
        os.remove(os.path.join(self.d, "de-nhap.md"))
        rc, goi, out = chay_voi({}, V.truoc, "PBT-T1-9999")
        self.assertEqual((rc, goi), (1, []))
        self.assertIn("chưa có de-nhap.md", out)

    def test_da_co_de_nhap_thi_khong_tu_gop(self):
        rc, goi, _ = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", bo_qua_gen=True)
        self.assertEqual([s for s, _ in goi], ["b5_round.py"])

    def test_thu_tu_va_tom_tat_ngan(self):
        rc, goi, out = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", thu_muc="/p")
        self.assertEqual(rc, 0)
        self.assertEqual([s for s, _ in goi], ["b4_gen_scripts.py", "b5_round.py"])
        self.assertEqual(goi[1][1], ["chuan-bi", "PBT-T1-9999", "--thu-muc", "/p"])
        self.assertIn("Tầng 1:", out)
        self.assertIn("vong1/luot/giai-mu.md", out)
        self.assertNotIn("Dòng dài không cần in", out)

    def test_gop_chay_dau_tien_va_ghi_de(self):
        rc, goi, _ = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", gop=True)
        self.assertEqual([s for s, _ in goi], ["b4_gop_phan.py", "b4_gen_scripts.py", "b5_round.py"])
        self.assertEqual(goi[0][1], ["PBT-T1-9999", "--ghi-de"])

    def test_gop_bi_tu_choi_khi_da_co_vong_evals(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "PBT-T1-9999", "vong1"))
            open(os.path.join(tmp, "PBT-T1-9999", "vong1", "trang-thai.json"), "w").write("{}")
            rc, goi, out = chay_voi({}, V.truoc, "PBT-T1-9999", gop=True, so_de=tmp)
            self.assertEqual((rc, goi), (1, []))
            self.assertIn("ghi đè các bản vá", out)
            open(os.path.join(tmp, "PBT-T1-9999", "de-nhap.md"), "w").write("x")
            rc, goi, _ = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", gop=False, so_de=tmp)   # không gộp thì vẫn chạy
            self.assertEqual(rc, 0)

    def test_bo_qua_gen_khong_chay_b4_gen_scripts(self):
        rc, goi, _ = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", gop=True, bo_qua_gen=True)
        self.assertEqual([s for s, _ in goi], ["b4_gop_phan.py", "b5_round.py"])

    def test_dung_o_buoc_loi_va_noi_ro_buoc_nao(self):
        rc, goi, out = chay_voi({"b4_gen_scripts.py": (1, "LỖI:\n - bản nháp chưa có câu: 31")}, V.truoc, "PBT-T1-9999")
        self.assertEqual(rc, 1)
        self.assertEqual([s for s, _ in goi], ["b4_gen_scripts.py"])          # không chạy chuan-bi
        self.assertIn("[LỖI] sinh phần tự sinh", out)
        self.assertIn("bản nháp chưa có câu", out)

    def test_so_de_chuyen_cho_moi_buoc(self):
        so_de = os.path.join(self.tmp.name, "khac")
        os.makedirs(os.path.join(so_de, "PBT-T1-9999"))
        open(os.path.join(so_de, "PBT-T1-9999", "de-nhap.md"), "w").write("x")
        _, goi, _ = chay_voi({"b5_round.py": (0, CB)}, V.truoc, "PBT-T1-9999", so_de=so_de)
        for _, a in goi:
            self.assertIn("--so-de", a)
            self.assertEqual(a[a.index("--so-de") + 1], so_de)


class TestSau(unittest.TestCase):
    def test_chua_dat_chi_viec_ke_tiep_sua_loi(self):
        gom = "Tầng 2: ...\nTầng 3: ...\nPhân xử: 0\n## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)\n"
        rc, goi, out = chay_voi({"b5_round.py": (0, gom)}, V.sau, "PBT-T1-9999", che_do_va=True)
        self.assertEqual(rc, 0)
        self.assertEqual(goi[0][1], ["gom", "PBT-T1-9999", "--che-do-va"])
        self.assertIn("sua-loi.md", out)
        self.assertIn("b4_ap_dung_sua.py", out)
        self.assertNotIn("sang media", out)

    def test_dat_thi_sang_media(self):
        gom = "## Kết luận: ĐẠT EVALS VÒNG 1\n"
        _, _, out = chay_voi({"b5_round.py": (0, gom)}, V.sau, "PBT-T1-9999")
        self.assertIn("sang media", out)

    def test_loi_gom_tra_ma_1(self):
        rc, _, out = chay_voi({"b5_round.py": (2, "Traceback x")}, V.sau, "PBT-T1-9999")
        self.assertEqual(rc, 1)
        self.assertIn("[LỖI] gom", out)


class TestDongLenh(unittest.TestCase):
    def test_ma_de_sai(self):
        self.assertEqual(V.main(["truoc", "abc"]), 1)


if __name__ == "__main__":
    unittest.main()

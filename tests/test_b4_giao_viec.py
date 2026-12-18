import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skill", "scripts"))

import b4_giao_viec as g  # noqa: E402

KHUNG_DAU = "so_cau\tky_nang\tnhom_dang\n"


def khung_gia():
    return KHUNG_DAU + "".join(f"{i}\tX\tg\n" for i in range(1, 105))


TGY_GIA = (
    "# Kho ứng viên\n\nGhi chú đầu.\n\n"
    "## Nghe 1-2 (trần cấp 6)\n- a\n\n"
    "## Nghe 29-30 (trần cấp 6)\n- b\n\n"
    "## Nghe 31-32 (trần cấp 6)\n- c\n\n"
    "## Viết 51 (trần cấp 6)\n- d\n\n"
    "## Đọc 1-2 (trần cấp 6)\n- e\n\n"
    "## Đọc 25-27 (trần cấp 6)\n- f\n\n"
    "## Đọc 48-50 (trần cấp 6)\n- h\n\n"
    "## Kho bối cảnh đời sống (xáo)\n- k\n\n"
    "## Từ nền cấp 1 (dùng chung)\n- t\n"
)

KE_HOACH = {
    "nghe-a": "1-30 chủ đề A",
    "nghe-b": "31-50 chủ đề B",
    "viet": "51-54 chủ đề C",
    "doc-a": "55-79 chủ đề D",
    "doc-b": "80-104 chủ đề E",
}


KHUNG_T1 = KHUNG_DAU + "".join(f"{i}\t{'Nghe' if i <= 30 else 'Đọc'}\tg\n" for i in range(1, 71))
TGY_T1 = (
    "# Kho ứng viên\n\nGhi chú đầu.\n\n"
    "## Nghe 1-4 (trần cấp 2)\n- a\n\n"
    "## Nghe 29-30 (trần cấp 2)\n- b\n\n"
    "## Đọc 31-33 (trần cấp 2)\n- c\n\n"
    "## Đọc 69-70 (trần cấp 2)\n- d\n\n"
    "## Kho bối cảnh đời sống (xáo)\n- k\n\n"
    "## Từ nền cấp 1 (dùng chung)\n- t\n"
)
KE_HOACH_T1 = {"nghe": "1–30 chủ đề N", "doc": "31–70 chủ đề D"}


class TestT1(unittest.TestCase):
    def dung(self, tmp, ma="PBT-T1-9999"):
        d = Path(tmp) / ma
        d.mkdir()
        (d / "khung.tsv").write_text(KHUNG_T1, encoding="utf-8")
        (d / "tu-goi-y.md").write_text(TGY_T1, encoding="utf-8")
        kh = Path(tmp) / "kh.json"
        kh.write_text(json.dumps(KE_HOACH_T1, ensure_ascii=False), encoding="utf-8")
        return d, kh

    def test_bang_phan_theo_ma(self):
        self.assertEqual(sorted(g.bang_cua("PBT-T1-0081")), ["doc", "nghe"])
        self.assertEqual(len(g.bang_cua("PBT-T2-0081")), 5)

    def test_cat_khung_va_tu_goi_y_t1(self):
        nghe = g.cat_khung(KHUNG_T1, "nghe", g.PHAN_T1).splitlines()
        doc = g.cat_khung(KHUNG_T1, "doc", g.PHAN_T1).splitlines()
        self.assertEqual([int(x.split("\t")[0]) for x in nghe[1:]], list(range(1, 31)))
        self.assertEqual([int(x.split("\t")[0]) for x in doc[1:]], list(range(31, 71)))
        tn = g.cat_tu_goi_y(TGY_T1, "nghe", g.PHAN_T1)
        self.assertIn("## Nghe 1-4", tn)
        self.assertNotIn("## Đọc 31-33", tn)
        self.assertIn("## Kho bối cảnh đời sống", tn)
        td = g.cat_tu_goi_y(TGY_T1, "doc", g.PHAN_T1)
        self.assertIn("## Đọc 69-70", td)
        self.assertNotIn("## Nghe 1-4", td)

    def test_sinh_loi_giao_viec_t1_tu_mau_that(self):
        ra = g.sinh_giao_viec("PBT-T1-9999", KE_HOACH_T1)
        self.assertEqual(sorted(ra), ["doc", "nghe"])
        for phan, nd in ra.items():
            self.assertNotIn("{MA}", nd)
            self.assertNotIn("{CHU_DE}", nd)
            self.assertIn("PBT-T1-9999", nd)
            self.assertIn(KE_HOACH_T1[phan], nd)
            self.assertIn(f"parts/{phan}.md", nd)
            self.assertIn(f"goi/{phan}/doc-het-*.md", nd)
            self.assertIn("HẾT GÓI", nd)
            self.assertNotIn("Đọc skill/agents/soan.md", nd)
            self.assertIn("3–4 nhóm liên tiếp", nd)
            self.assertIn(f"part-check PBT-T1-9999 {phan} --final", nd)
            self.assertNotIn("Ngay sau MỖI nhóm", nd)
            self.assertNotIn("PBT-T2", nd)          # không rò mã hoặc quy tắc T2 sang mẫu T1
            self.assertIn("không có dòng # PHẦN", nd)
            self.assertIn("ngoai_le_ngu_phap", nd)
            self.assertIn("ngoai_le_da_dung", nd)
            self.assertIn("J1 (trùng ý với đề cũ)", nd)
            self.assertIn("B5", nd)
            self.assertIn("đáp án thứ hai", nd)

    def test_chay_t1_ghi_du_tep(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp)
            self.assertEqual(g.chay("PBT-T1-9999", d, str(kh)), ["doc", "nghe"])
            for phan in ("nghe", "doc"):
                self.assertTrue((d / "goi" / phan / "khung.tsv").is_file())
                self.assertTrue((d / "giao-viec" / f"{phan}.md").is_file())
            self.assertFalse((d / "goi" / "nghe-a").exists())

    def test_ke_hoach_t1_dung_ten_phan_t2_bi_tu_choi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, _ = self.dung(tmp)
            kh = Path(tmp) / "sai.json"
            kh.write_text(json.dumps(KE_HOACH), encoding="utf-8")
            with self.assertRaises(g.Loi):
                g.chay("PBT-T1-9999", d, str(kh))

    def test_chi_phan_chi_ghi_mot_phan(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp)
            g.chay("PBT-T1-9999", d, str(kh), chi_phan="doc")
            self.assertTrue((d / "giao-viec" / "doc.md").is_file())
            self.assertFalse((d / "giao-viec" / "nghe.md").exists())
            self.assertFalse((d / "goi" / "nghe").exists())
            self.assertTrue((d / "goi" / "doc" / "doc-het-1.md").is_file())


class TestCatTuGoiY(unittest.TestCase):
    def tieu_de(self, phan):
        s = g.cat_tu_goi_y(TGY_GIA, phan)
        return [d for d in s.splitlines() if d.startswith("## ")]

    def test_nghe_a_chi_lay_nghe_1_30(self):
        self.assertEqual(self.tieu_de("nghe-a"), [
            "## Nghe 1-2 (trần cấp 6)", "## Nghe 29-30 (trần cấp 6)",
            "## Kho bối cảnh đời sống (xáo)", "## Từ nền cấp 1 (dùng chung)"])

    def test_nghe_b_khong_lay_nghe_a(self):
        self.assertIn("## Nghe 31-32 (trần cấp 6)", self.tieu_de("nghe-b"))
        self.assertNotIn("## Nghe 1-2 (trần cấp 6)", self.tieu_de("nghe-b"))

    def test_muc_doc_giao_hai_phan_nam_o_ca_hai(self):
        # Đọc 25-27 nằm giữa doc-a (1–25) và doc-b (26–50)
        self.assertIn("## Đọc 25-27 (trần cấp 6)", self.tieu_de("doc-a"))
        self.assertIn("## Đọc 25-27 (trần cấp 6)", self.tieu_de("doc-b"))

    def test_doc_khong_lan_voi_nghe(self):
        for ten in self.tieu_de("doc-a"):
            self.assertFalse(ten.startswith("## Nghe"))

    def test_phan_dau_luon_duoc_giu(self):
        for phan in g.PHAN_T2:
            self.assertTrue(g.cat_tu_goi_y(TGY_GIA, phan).startswith("# Kho ứng viên"))

    def test_tieu_de_la_luon_duoc_giu_cho_moi_phan(self):
        tgy = TGY_GIA + "\n## Quy ước mới chưa biết\n- z\n"
        for phan in g.PHAN_T2:
            self.assertIn("## Quy ước mới chưa biết", g.cat_tu_goi_y(tgy, phan))

    def test_khong_mat_noi_dung_khi_gop_cac_phan(self):
        # mọi dòng của bản gốc phải xuất hiện trong ít nhất một phần
        hop = "".join(g.cat_tu_goi_y(TGY_GIA, p) for p in g.PHAN_T2)
        for dong in TGY_GIA.splitlines():
            if dong.strip():
                self.assertIn(dong, hop)


class TestCatKhung(unittest.TestCase):
    def test_chia_dung_khoang_va_giu_tieu_de(self):
        for phan, (lo, hi, *_r) in g.PHAN_T2.items():
            s = g.cat_khung(khung_gia(), phan).splitlines()
            self.assertEqual(s[0], KHUNG_DAU.strip())
            self.assertEqual([int(x.split("\t")[0]) for x in s[1:]], list(range(lo, hi + 1)))

    def test_nam_phan_phu_kin_104_cau_khong_trung(self):
        tat_ca = []
        for phan in g.PHAN_T2:
            tat_ca += [int(x.split("\t")[0]) for x in g.cat_khung(khung_gia(), phan).splitlines()[1:]]
        self.assertEqual(sorted(tat_ca), list(range(1, 105)))

    def test_so_cau_khong_phai_so_bao_loi(self):
        with self.assertRaises(g.Loi):
            g.cat_khung(KHUNG_DAU + "abc\tX\tg\n", "nghe-a")


class TestKiemPhu(unittest.TestCase):
    def test_hop_le(self):
        g.kiem_phu(khung_gia(), TGY_GIA)

    def test_cau_ngoai_moi_phan_bi_chan(self):
        khung = khung_gia() + "105\tX\tg\n"
        with self.assertRaises(g.Loi):
            g.kiem_phu(khung, TGY_GIA)

    def test_muc_tu_goi_y_ngoai_moi_phan_bi_chan(self):
        tgy = TGY_GIA + "\n## Nghe 80-90 (trần cấp 6)\n- x\n"
        with self.assertRaises(g.Loi):
            g.kiem_phu(khung_gia(), tgy)


class TestSinhGiaoViec(unittest.TestCase):
    def test_thay_ma_va_chu_de_khong_con_giu_cho(self):
        ra = g.sinh_giao_viec("PBT-T2-9999", KE_HOACH)
        self.assertEqual(sorted(ra), sorted(g.PHAN_T2))
        for phan, nd in ra.items():
            self.assertNotIn("{MA}", nd)
            self.assertNotIn("{CHU_DE}", nd)
            self.assertIn("PBT-T2-9999", nd)
            self.assertIn(KE_HOACH[phan], nd)
            # chủ đề phần khác có mặt để tránh trùng
            khac = next(p for p in KE_HOACH if p != phan)
            self.assertIn(f"{khac}: {KE_HOACH[khac]}", nd)

    def test_giu_dau_ngoac_nhon_cua_json_trong_mau(self):
        nd = g.sinh_giao_viec("PBT-T2-9999", KE_HOACH)["nghe-a"]
        self.assertIn("{part,da_soan,checks,nghi_ngo_j1,chu_de,limitations}", nd)

    def test_theo_nhip_ba_bon_nhom_khong_con_kiem_moi_nhom(self):
        for nd in g.sinh_giao_viec("PBT-T2-9999", KE_HOACH).values():
            self.assertNotIn("Ngay sau MỖI nhóm", nd)
            self.assertIn("3–4 nhóm liên tiếp", nd)
            self.assertIn("MỘT lần cho cả khoảng", nd)
            self.assertIn("--final", nd)

    def test_tro_toi_ban_da_cat_khong_tro_tep_goc(self):
        for phan, nd in g.sinh_giao_viec("PBT-T2-9999", KE_HOACH).items():
            self.assertIn(f"goi/{phan}/doc-het-*.md", nd)
            self.assertIn("HẾT GÓI", nd)
            self.assertNotIn("khung.tsv,tu-goi-y.md", nd)
            self.assertNotIn("Đọc skill/agents/soan.md", nd)       # không còn bắt đọc từng tệp gốc


class TestChay(unittest.TestCase):
    def dung(self, tmp, ma="PBT-T2-9999"):
        d = Path(tmp) / ma
        d.mkdir()
        (d / "khung.tsv").write_text(khung_gia(), encoding="utf-8")
        (d / "tu-goi-y.md").write_text(TGY_GIA, encoding="utf-8")
        kh = Path(tmp) / "kh.json"
        kh.write_text(json.dumps(KE_HOACH, ensure_ascii=False), encoding="utf-8")
        return d, kh

    def test_ghi_du_tep(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp)
            g.chay("PBT-T2-9999", d, str(kh))
            for phan in g.PHAN_T2:
                self.assertTrue((d / "goi" / phan / "khung.tsv").exists())
                self.assertTrue((d / "goi" / phan / "tu-goi-y.md").exists())
                self.assertTrue((d / "goi" / phan / "doc-het-1.md").exists())
                self.assertTrue((d / "goi" / phan / "doc-het.manifest.json").exists())
                self.assertTrue((d / "giao-viec" / f"{phan}.md").exists())
            self.assertTrue((d / "giao-viec" / "topic-plan.json").exists())

    def test_khong_doi_tep_goc(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp)
            g.chay("PBT-T2-9999", d, str(kh))
            self.assertEqual((d / "khung.tsv").read_text(encoding="utf-8"), khung_gia())
            self.assertEqual((d / "tu-goi-y.md").read_text(encoding="utf-8"), TGY_GIA)

    def test_khong_ghi_de_loi_giao_viec_co_san(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp)
            (d / "giao-viec").mkdir()
            (d / "giao-viec" / "nghe-a.md").write_text("DANG-DUNG", encoding="utf-8")
            with self.assertRaises(g.Loi):
                g.chay("PBT-T2-9999", d, str(kh))
            self.assertEqual((d / "giao-viec" / "nghe-a.md").read_text(encoding="utf-8"), "DANG-DUNG")
            self.assertFalse((d / "goi").exists())  # lỗi thì không ghi dở
            g.chay("PBT-T2-9999", d, str(kh), ghi_de=True)
            self.assertNotEqual((d / "giao-viec" / "nghe-a.md").read_text(encoding="utf-8"), "DANG-DUNG")

    def test_chi_cat_khong_dong_giao_viec(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, _ = self.dung(tmp)
            g.chay("PBT-T2-9999", d, chi_cat=True)
            self.assertTrue((d / "goi" / "nghe-a" / "khung.tsv").exists())
            self.assertFalse((d / "giao-viec").exists())

    def test_ma_khong_hop_le_bi_tu_choi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, kh = self.dung(tmp, "PBT-T3-9999")
            with self.assertRaises(g.Loi):
                g.chay("PBT-T3-9999", d, str(kh))

    def test_khung_t2_dung_cho_ma_t1_bi_tu_choi(self):
        # khung 104 câu của T2 không khớp hai phần T1 (câu 71–104 không thuộc phần nào)
        with tempfile.TemporaryDirectory() as tmp:
            d, _ = self.dung(tmp, "PBT-T1-9999")
            kh = Path(tmp) / "t1.json"
            kh.write_text(json.dumps(KE_HOACH_T1, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(g.Loi):
                g.chay("PBT-T1-9999", d, str(kh))

    def test_ke_hoach_dang_theo_ma(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, _ = self.dung(tmp)
            kh = Path(tmp) / "nhieu.json"
            kh.write_text(json.dumps({"PBT-T2-9999": KE_HOACH, "PBT-T2-8888": KE_HOACH}), encoding="utf-8")
            g.chay("PBT-T2-9999", d, str(kh))
            self.assertIn("PBT-T2-9999", (d / "giao-viec" / "viet.md").read_text(encoding="utf-8"))

    def test_ke_hoach_thieu_phan_bi_tu_choi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, _ = self.dung(tmp)
            kh = Path(tmp) / "thieu.json"
            ke = dict(KE_HOACH)
            del ke["viet"]
            kh.write_text(json.dumps(ke), encoding="utf-8")
            with self.assertRaises(g.Loi):
                g.chay("PBT-T2-9999", d, str(kh))
            self.assertFalse((d / "goi").exists())


if __name__ == "__main__":
    unittest.main()

import os
import re
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "skill", "scripts"))

import b5_round as R  # noqa: E402

EV = """# Evals

## 0. Cách chạy
| A0 | không thuộc bảng kiểm | M | CHẶN |

## A. Tính đúng đắn

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| A1 | khớp khung | S | CHẶN | đã có |
| A2 | đúng một đáp án | M, N | CHẶN | mô hình |
| A7 | tự nhiên | N | CẢNH BÁO | thủ công |
| A8 | logic nội tại | S, M | CHẶN | một phần |

### A.1 Cách giải độc lập

Giải như thí sinh, không xem đáp án.

## B. Phạm vi

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| B1 | từ vựng | S | CHẶN | đã có |
| B5 | ngữ pháp | M | CẢNH BÁO | mô hình |
"""

CHUNG = """# Chung

## 6. Độ khó
nội dung 6

## 7. Điều kiện hợp lệ
- bốn phương án

## 8. Danh mục cấm
- không tên thật

## 9. Phụ lục
nội dung 9
"""


class TestBangKiemM(unittest.TestCase):
    def test_giu_dong_co_chu_m_bo_dong_chi_s_hoac_n(self):
        b = R.bang_kiem_m(EV)
        for ma in ("| A2 |", "| A8 |", "| B5 |"):
            self.assertIn(ma, b)
        for ma in ("| A1 |", "| A7 |", "| B1 |"):
            self.assertNotIn(ma, b)

    def test_giu_nguyen_van_dong_ngoai_bang_va_tieu_de(self):
        b = R.bang_kiem_m(EV)
        for s in ("## A. Tính đúng đắn", "### A.1 Cách giải độc lập", "Giải như thí sinh, không xem đáp án.", "## B. Phạm vi",
                  "| Mã | Kiểm gì | Cách | Mức | Trạng thái |", "| A2 | đúng một đáp án | M, N | CHẶN | mô hình |"):
            self.assertIn(s, b)

    def test_bo_phan_truoc_muc_a(self):
        self.assertNotIn("A0", R.bang_kiem_m(EV))
        self.assertNotIn("Cách chạy", R.bang_kiem_m(EV))

    def test_van_ban_rong_khong_loi(self):
        self.assertEqual(R.bang_kiem_m("# không có mục nào\n"), "")

    def test_tren_file_that_giu_du_moi_dong_co_m_va_nho_hon(self):
        ev = open(os.path.join(ROOT, "skill", "evals", "evals-vong1.md"), encoding="utf-8").read()
        ma = lambda dong: re.fullmatch(r"[A-L]\d+[a-z]?", dong.strip().strip("|").split("|")[0].strip())
        co_m = [d for d in ev.splitlines() if d.startswith("|") and ma(d) and "M" in {x.strip() for x in d.strip().strip("|").split("|")[2].split(",")}]
        chi_s = [d for d in ev.splitlines() if d.startswith("|") and ma(d) and d not in co_m]
        b = R.bang_kiem_m(ev)
        self.assertGreater(len(co_m), 30)
        for d in co_m:
            self.assertIn(d, b)
        for d in chi_s:
            self.assertNotIn(d, b)
        self.assertLess(len(b), len(ev))


class TestMuc78(unittest.TestCase):
    def test_lay_dung_muc_7_va_8(self):
        m = R.muc_chung_7_8(CHUNG)
        self.assertTrue(m.startswith("## 7."))
        self.assertIn("## 8. Danh mục cấm", m)
        self.assertIn("không tên thật", m)
        self.assertNotIn("nội dung 6", m)
        self.assertNotIn("## 9.", m)

    def test_mục_8_la_cuoi_file(self):
        m = R.muc_chung_7_8("# C\n\n## 7. A\nx\n\n## 8. B\ny\n")
        self.assertTrue(m.rstrip().endswith("y"))

    def test_khong_co_muc_7(self):
        self.assertEqual(R.muc_chung_7_8("# C\n\n## 1. A\nx\n"), "")

    def test_tren_file_that(self):
        c = open(os.path.join(ROOT, "design-guide", "pbt", "chung.md"), encoding="utf-8").read()
        m = R.muc_chung_7_8(c)
        self.assertIn("Danh mục cấm nội dung", m)
        self.assertIn(m.strip(), c)


class TestTuChuaDuyet(unittest.TestCase):
    def dung(self, tmp):
        d = os.path.join(tmp, "PBT-T1-9990")
        luot = os.path.join(d, "vong1", "luot")
        os.makedirs(luot)
        with open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8") as f:
            f.write("## Nhóm 1–2\n\n### câu 1 (4점; dễ; đáp án ①)\n\nNỘI DUNG ĐỀ MẪU\n<!-- BẮT ĐẦU TỰ SINH -->\nkịch bản\n")
        for ten in ("duyet-A.md", "giai-mu.md"):
            with open(os.path.join(luot, ten), "w", encoding="utf-8") as f:
                f.write("# " + ten + "\n")
        os.makedirs(os.path.join(d, "vong1"), exist_ok=True)
        with open(os.path.join(d, "vong1", "ban-mu.md"), "w", encoding="utf-8") as f:
            f.write("BẢN MÙ MẪU\n")
        return d, luot

    def test_duyet_duoc_dinh_muc_7_8_va_dong_m_nguyen_van(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, luot = self.dung(tmp)
            R.tu_chua(d, luot, False, gon=True)
            t = open(os.path.join(luot, "duyet-A.md"), encoding="utf-8").read()
            self.assertIn("NỘI DUNG ĐỀ MẪU", t)
            self.assertIn("## Phụ lục: design-guide/pbt/chung.md mục 7 và 8", t)
            self.assertIn("Danh mục cấm nội dung", t)
            self.assertIn("## Phụ lục: bảng kiểm skill/evals/evals-vong1.md", t)
            self.assertIn("| A2 |", t)           # dòng có chữ M
            self.assertNotIn("| A1 |", t)         # dòng chỉ [S]
            self.assertIn("KHÔNG mở lại các file đó", t)
            self.assertIn("SAU khi đã viết xong nhận xét đọc mù", t)   # giữ thứ tự đọc mù trước
            phan_de = t.split("## Phụ lục: nội dung đề đã đính sẵn")[1].split("## Phụ lục: design-guide")[0]
            self.assertNotIn("<!-- BẮT ĐẦU TỰ SINH -->", phan_de)      # chỉ phần đề, không kèm kịch bản tự sinh
            self.assertNotIn("\nkịch bản\n", phan_de)

    def test_giai_mu_khong_doi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, luot = self.dung(tmp)
            R.tu_chua(d, luot, False, gon=True)
            t = open(os.path.join(luot, "giai-mu.md"), encoding="utf-8").read()
            self.assertIn("BẢN MÙ MẪU", t)
            self.assertNotIn("design-guide/pbt/chung.md", t)
            self.assertNotIn("evals-vong1", t)

    def test_khong_gon_khong_dinh_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, luot = self.dung(tmp)
            R.tu_chua(d, luot, False, gon=False)
            t = open(os.path.join(luot, "duyet-A.md"), encoding="utf-8").read()
            self.assertNotIn("Phụ lục", t)


if __name__ == "__main__":
    unittest.main()

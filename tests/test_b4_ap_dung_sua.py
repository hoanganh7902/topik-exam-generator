import glob
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "skill", "scripts"))

import b4_ap_dung_sua as V  # noqa: E402

DE = """# TOPIK I mẫu

# PHẦN NGHE


## Nhóm 1–2

**Câu lệnh:** 다음을 듣고 알맞은 것을 고르십시오.


<보기>
가 : 안녕하세요?


### câu 1 (4점; dễ; đáp án ②)


```
[VOICE | câu 1]
여자 : 누구예요?
```


① 가   ② 나   ③ 다   ④ 라


Nhiễu: A2: cũ 1
Giải thích: A2: cũ 1


### câu 2 (3점; vừa; đáp án ③)


```
[VOICE | câu 2]
남자 : 어디예요?
```


① 가   ② 나   ③ 다   ④ 라


Nhiễu: A2: cũ 2
Giải thích: A2: cũ 2


## Nhóm 3–4

**Câu lệnh:** 알맞은 그림을 고르십시오.


### câu 3 (3점; khó; đáp án ①)


```
[HÌNH | câu 3 | loại A | tệp 3_1.png | 4 tranh]
Cảnh: x
```


### câu 4 (3점; dễ; đáp án ④)


```
[VOICE | câu 4]
여자 : 네.
```


① 가   ② 나   ③ 다   ④ 라


Nhiễu: A2: cũ 4
Giải thích: A2: cũ 4


<!-- BẮT ĐẦU TỰ SINH -->
phần tự sinh cũ
<!-- HẾT TỰ SINH -->
"""

C1_MOI = """### câu 1 (4점; dễ; đáp án ②)

```
[VOICE | câu 1]
여자 : 누가 만들었어요?
```

① 마   ② 바   ③ 사   ④ 아

Nhiễu: A2: mới 1
Giải thích: A2: mới 1
"""


def tep(thu_muc, ten, noi_dung):
    os.makedirs(os.path.dirname(os.path.join(thu_muc, ten)), exist_ok=True)
    with open(os.path.join(thu_muc, ten), "w", encoding="utf-8") as f:
        f.write(noi_dung)


class TestTach(unittest.TestCase):
    def test_ghep_lai_dung_va_phan_loai(self):
        b = V.tach(DE)
        self.assertEqual("".join(x[2] for x in b), DE)
        self.assertEqual([(l, k) for l, k, _ in b if l in ("cau", "nhom")],
                         [("nhom", "1-2"), ("cau", "1"), ("cau", "2"), ("nhom", "3-4"), ("cau", "3"), ("cau", "4")])
        self.assertEqual(b[-1][0], "tu-sinh")
        self.assertIn("phần tự sinh cũ", b[-1][2])

    def test_khoi_cau_gom_ca_voice_phuong_an_nhieu_giai_thich(self):
        khoi = next(v for l, k, v in V.tach(DE) if (l, k) == ("cau", "2"))
        for s in ("[VOICE | câu 2]", "① 가", "Nhiễu:", "Giải thích:"):
            self.assertIn(s, khoi)
        self.assertNotIn("### câu 3", khoi)

    def test_khoi_nhom_dung_truoc_cau_dau(self):
        khoi = next(v for l, k, v in V.tach(DE) if (l, k) == ("nhom", "1-2"))
        self.assertIn("<보기>", khoi)
        self.assertNotIn("### câu", khoi)

    def test_de_khong_co_phan_tu_sinh(self):
        b = V.tach(DE.split("<!-- BẮT ĐẦU TỰ SINH -->")[0])
        self.assertNotIn("tu-sinh", [x[0] for x in b])


class TestApDung(unittest.TestCase):
    def test_vong_tron_moi_khoi_bang_chinh_no_khong_doi_byte(self):
        b = V.tach(DE)
        cau = {k: v.rstrip("\n") for l, k, v in b if l == "cau"}
        nhom = {k: v.rstrip("\n") for l, k, v in b if l == "nhom"}
        moi, _, _ = V.ap_dung(DE, {"cau": cau, "nhom": nhom}, {1, 2, 3, 4})
        self.assertEqual(moi, DE)

    def test_va_mot_cau_chi_doi_khoi_do(self):
        moi, dc, dn = V.ap_dung(DE, {"cau": {"1": C1_MOI}}, {1})
        self.assertEqual((dc, dn), ([1], []))
        self.assertIn("mới 1", moi)
        self.assertNotIn("cũ 1", moi)
        # mọi thứ trước câu 1 và từ câu 2 trở đi y nguyên
        self.assertEqual(moi[:moi.index("### câu 1")], DE[:DE.index("### câu 1")])
        self.assertEqual(moi[moi.index("### câu 2"):], DE[DE.index("### câu 2"):])

    def test_giu_khoang_trang_cuoi_khoi_goc(self):
        moi, _, _ = V.ap_dung(DE, {"cau": {"1": C1_MOI.rstrip("\n")}}, {1})
        self.assertEqual(moi.count("\n\n\n### câu 2"), DE.count("\n\n\n### câu 2"))

    def test_va_nhom(self):
        khoi = "## Nhóm 1–2\n\n**Câu lệnh:** 다음을 잘 듣고 고르십시오.\n\n<보기>\n가 : 안녕하세요?\n"
        moi, dc, dn = V.ap_dung(DE, {"nhom": {"1-2": khoi}}, {1})
        self.assertEqual((dc, dn), ([], ["1-2"]))
        self.assertIn("잘 듣고", moi)
        self.assertEqual(moi[moi.index("### câu 1"):], DE[DE.index("### câu 1"):])

    def test_khoa_nhom_chap_nhan_gach_dai(self):
        khoi = "## Nhóm 1–2\n\n**Câu lệnh:** x\n"
        moi, _, dn = V.ap_dung(DE, {"nhom": {"1–2": khoi}}, {2})
        self.assertEqual(dn, ["1-2"])

    def test_cau_khong_co_nhieu_van_vao_duoc(self):
        # câu 3 là câu chọn tranh, gốc không có Nhiễu/Giải thích
        khoi = "### câu 3 (3점; khó; đáp án ①)\n\n```\n[HÌNH | câu 3 | loại A | tệp 3_1.png | 4 tranh]\nCảnh: y\n```\n"
        moi, _, _ = V.ap_dung(DE, {"cau": {"3": khoi}}, {3})
        self.assertIn("Cảnh: y", moi)

    def assertLoi(self, va, cho_phep, mau, **kw):
        with self.assertRaisesRegex(V.Loi, mau):
            V.ap_dung(DE, va, cho_phep, **kw)

    def test_tu_choi_cau_ngoai_danh_sach(self):
        self.assertLoi({"cau": {"1": C1_MOI}}, {2}, "không nằm trong danh sách")

    def test_tu_choi_khi_khong_co_danh_sach(self):
        self.assertLoi({"cau": {"1": C1_MOI}}, None, "danh sách câu được phép")

    def test_tu_choi_cau_khong_co_trong_de(self):
        self.assertLoi({"cau": {"9": C1_MOI.replace("câu 1", "câu 9")}}, {9}, "không có trong đề")

    def test_tu_choi_doi_tieu_de_cau(self):
        moi = C1_MOI.replace("đáp án ②", "đáp án ③")
        self.assertLoi({"cau": {"1": moi}}, {1}, "không được đổi dòng tiêu đề")
        ok, _, _ = V.ap_dung(DE, {"cau": {"1": moi}}, {1}, cho_doi_tieu_de=True)
        self.assertIn("đáp án ③", ok)

    def test_tu_choi_khoi_sai_so_cau(self):
        self.assertLoi({"cau": {"1": C1_MOI.replace("### câu 1", "### câu 2")}}, {1}, "phải bắt đầu")

    def test_tu_choi_khoi_chua_tieu_de_khac(self):
        self.assertLoi({"cau": {"1": C1_MOI + "\n### câu 2 (3점; vừa; đáp án ③)\n"}}, {1}, "thêm tiêu đề")
        self.assertLoi({"cau": {"1": C1_MOI + "\n## Nhóm 5–6\n"}}, {1}, "thêm tiêu đề")

    def test_tu_choi_rao_le(self):
        self.assertLoi({"cau": {"1": C1_MOI.replace("```\n\n①", "\n\n①")}}, {1}, "rào")

    def test_tu_choi_thieu_nhieu_hoac_giai_thich_khi_goc_co(self):
        self.assertLoi({"cau": {"1": C1_MOI.replace("Nhiễu: A2: mới 1\n", "")}}, {1}, "Nhiễu:")
        self.assertLoi({"cau": {"1": C1_MOI.replace("Giải thích: A2: mới 1\n", "")}}, {1}, "Giải thích:")

    def test_tu_choi_doi_so_khoi_voice_hoac_hinh(self):
        self.assertLoi({"cau": {"1": C1_MOI.replace("[VOICE | câu 1]", "[GHI | câu 1]")}}, {1}, r"VOICE")
        khoi3 = "### câu 3 (3점; khó; đáp án ①)\n\n```\n[VOICE | câu 3]\nx\n```\n"
        self.assertLoi({"cau": {"3": khoi3}}, {3}, "đổi số khối")
        khoi3b = "### câu 3 (3점; khó; đáp án ①)\n\n```\nCảnh: y\n```\n"      # bỏ mất khối HÌNH
        self.assertLoi({"cau": {"3": khoi3b}}, {3}, r"HÌNH")

    def test_tu_choi_nhom_sai(self):
        self.assertLoi({"nhom": {"1-2": "## Nhóm 3–4\n\n**Câu lệnh:** x\n"}}, {1}, "phải bắt đầu")
        self.assertLoi({"nhom": {"1-2": "## Nhóm 1–2\n\n**Câu lệnh:** x\n\n### câu 1 (4점; dễ; đáp án ②)\n"}}, {1}, "tiêu đề câu")
        self.assertLoi({"nhom": {"1-2": "## Nhóm 1–2\n\nkhông có câu lệnh\n"}}, {1}, "Câu lệnh")
        self.assertLoi({"nhom": {"3-4": "## Nhóm 3–4\n\n**Câu lệnh:** x\n"}}, {1}, "không có câu nào của nhóm")
        self.assertLoi({"nhom": {"9-9": "## Nhóm 9–9\n\n**Câu lệnh:** x\n"}}, {1}, "không có trong đề")

    def test_tu_choi_dinh_dang_va_json_sai(self):
        self.assertLoi([], {1}, "đối tượng")
        self.assertLoi({}, {1}, "đối tượng")
        self.assertLoi({"khac": {}}, {1}, "đối tượng")
        self.assertLoi({"cau": {}}, {1}, "không có khối nào")
        self.assertLoi({"cau": {"abc": C1_MOI}}, {1}, "không hợp lệ")
        self.assertLoi({"cau": {"1": ""}}, {1}, "trống")

    def test_cau_xuat_hien_hai_lan_bi_tu_choi(self):
        trung = DE + "\n### câu 1 (4점; dễ; đáp án ②)\n"
        with self.assertRaisesRegex(V.Loi, "nhiều lần"):
            V.ap_dung(trung.replace("<!-- BẮT ĐẦU TỰ SINH -->", ""), {"cau": {"1": C1_MOI}}, {1})


DE_CHUNG = DE.replace("[VOICE | câu 1]", "[VOICE | câu 1-2]").replace("[VOICE | câu 2]\n남자 : 어디예요?\n", "")


class TestVoiceChung(unittest.TestCase):
    def test_cau_trong_phieu_mo_rong_ra_ca_khoang_voice_chung(self):
        b = V.tach(DE_CHUNG)
        self.assertEqual(V.mo_rong_cho_phep(b, {2}), {1, 2})
        self.assertEqual(V.mo_rong_cho_phep(b, {4}), {4})
        self.assertEqual(V.mo_rong_cho_phep(b, None), set())

    def test_va_khoi_cau_dau_khi_chi_cau_sau_trong_phieu(self):
        moi, dc, _ = V.ap_dung(DE_CHUNG, {"cau": {"1": C1_MOI.replace("[VOICE | câu 1]", "[VOICE | câu 1-2]")}}, {2})
        self.assertEqual(dc, [1])

    def test_khong_mo_rong_khi_khong_phai_voice_chung(self):
        with self.assertRaisesRegex(V.Loi, "không nằm trong danh sách"):
            V.ap_dung(DE, {"cau": {"1": C1_MOI}}, {2})


class TestDocChoPhep(unittest.TestCase):
    def test_lay_cau_tu_phieu_sua(self):
        with tempfile.TemporaryDirectory() as t:
            tep(t, "bao-cao-vong1.md",
                "## 1. Tóm tắt\n### câu 99\n\n## 2. Phiếu sửa theo câu\n\n### câu 7\n- x\n\n### câu 9\n- y\n\n## 3. Vấn đề cấp đề\n### câu 50\n")
            self.assertEqual(V.doc_cho_phep(t), {7, 9})

    def test_khong_co_bao_cao(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertIsNone(V.doc_cho_phep(t))


class TestChayTuDong(unittest.TestCase):
    def dung(self, t):
        tep(t, "PBT-T1-9777/de-nhap.md", DE)
        tep(t, "PBT-T1-9777/bao-cao-vong1.md", "## 2. Phiếu sửa theo câu\n\n### câu 1\n- x\n")
        tep(t, "va.json", json.dumps({"cau": {"1": C1_MOI}}))
        return os.path.join(t, "PBT-T1-9777", "de-nhap.md"), os.path.join(t, "va.json")

    def chay(self, t, ket_qua, *them):
        goi = []

        def gia(script, args):
            goi.append((script, args))
            return ket_qua.get(script, (0, "Kiểm riêng câu 1-1: 0 lỗi, 0 ghi chú"))
        with patch.object(V, "_chay", gia), patch.object(V, "lay_canh_bao_ngu_phap", return_value=None):
            rc = V.main(["PBT-T1-9777", "--va", os.path.join(t, "va.json"), "--so-de", t, *them])
        return rc, goi

    def test_thanh_cong_chay_gen_roi_kiem_cau_truc_dung_khoang(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, goi = self.chay(t, {})
            self.assertEqual(rc, 0)
            self.assertEqual([s for s, _ in goi], ["b4_gen_scripts.py", "b5_check_structure.py"])
            self.assertEqual(goi[1][1][:3], ["PBT-T1-9777", "--cau", "1-1"])
            self.assertIn("mới 1", open(de, encoding="utf-8").read())
            self.assertTrue(os.path.isfile(os.path.join(t, "PBT-T1-9777", "vong1", "luot", "de-nhap.truoc-va.md")))

    def test_kiem_cau_truc_loi_thi_khoi_phuc(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, _ = self.chay(t, {"b5_check_structure.py": (1, "LỖI câu 1")})
            self.assertEqual(rc, 1)
            self.assertEqual(open(de, encoding="utf-8").read(), DE)

    def test_sinh_lai_phan_tu_sinh_loi_thi_khoi_phuc(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, goi = self.chay(t, {"b4_gen_scripts.py": (1, "thiếu câu")})
            self.assertEqual(rc, 1)
            self.assertEqual(open(de, encoding="utf-8").read(), DE)
            self.assertEqual([s for s, _ in goi], ["b4_gen_scripts.py"])

    def test_bo_qua_gen_va_che_do_thu(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, goi = self.chay(t, {}, "--bo-qua-gen")
            self.assertEqual((rc, [s for s, _ in goi]), (0, ["b5_check_structure.py"]))
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, goi = self.chay(t, {}, "--thu")
            self.assertEqual((rc, goi), (0, []))
            self.assertEqual(open(de, encoding="utf-8").read(), DE)

    def test_cau_ngoai_phieu_sua_khong_ghi_gi(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            tep(t, "PBT-T1-9777/bao-cao-vong1.md", "## 2. Phiếu sửa theo câu\n\n### câu 2\n- x\n")
            rc, goi = self.chay(t, {})
            self.assertEqual((rc, goi), (1, []))
            self.assertEqual(open(de, encoding="utf-8").read(), DE)

    def test_cho_phep_ghi_de_phieu_sua(self):
        with tempfile.TemporaryDirectory() as t:
            self.dung(t)
            tep(t, "PBT-T1-9777/bao-cao-vong1.md", "## 2. Phiếu sửa theo câu\n\n### câu 2\n- x\n")
            rc, _ = self.chay(t, {}, "--cho-phep", "1,2", "--bo-qua-gen")
            self.assertEqual(rc, 0)

    def chay_voi_ngu_phap(self, t, truoc, sau, *them):
        goi = []

        def gia(script, args):
            goi.append(script)
            return (0, "Kiểm riêng câu 1-1: 0 lỗi, 0 ghi chú")
        with patch.object(V, "_chay", gia), patch.object(V, "lay_canh_bao_ngu_phap", side_effect=[truoc, sau]):
            rc = V.main(["PBT-T1-9777", "--va", os.path.join(t, "va.json"), "--so-de", t, *them])
        return rc, goi

    def test_chan_hoi_quy_ngu_phap_mau_moi_trong_cau_da_va(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, goi = self.chay_voi_ngu_phap(t, {(25, "cũ")}, {(25, "cũ"), (1, "ᆫ+분")}, "--bo-qua-gen")
            self.assertEqual(rc, 1)
            self.assertEqual(open(de, encoding="utf-8").read(), DE)        # khôi phục
            self.assertEqual(goi, [])                                       # chưa chạy kiểm cấu trúc

    def test_mau_moi_o_cau_khong_va_hoac_mau_cu_thi_khong_chan(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, _ = self.chay_voi_ngu_phap(t, {(1, "mẫu cũ")}, {(1, "mẫu cũ"), (3, "mẫu ở câu khác")}, "--bo-qua-gen")
            self.assertEqual(rc, 0)

    def test_mau_chan_moi_cung_bi_khoi_phuc(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, _ = self.chay_voi_ngu_phap(t, set(), {(0, "mẫu trong danh sách chặn")}, "--bo-qua-gen")
            self.assertEqual(rc, 1)
            self.assertEqual(open(de, encoding="utf-8").read(), DE)

    def test_khong_kiem_duoc_ngu_phap_thi_bo_qua_va_van_vá(self):
        with tempfile.TemporaryDirectory() as t:
            de, _ = self.dung(t)
            rc, _ = self.chay_voi_ngu_phap(t, None, None, "--bo-qua-gen")
            self.assertEqual(rc, 0)
            self.assertIn("mới 1", open(de, encoding="utf-8").read())

    def test_ma_de_sai(self):
        self.assertEqual(V.main(["abc", "--va", "x.json"]), 1)


class TestVongTronTrenDeThat(unittest.TestCase):
    """Thay mọi khối câu và nhóm của mọi đề trong exams/pbt bằng chính nó thì tệp phải y nguyên từng byte."""

    def test_mọi_đề_thật(self):
        tep_de = sorted(glob.glob(os.path.join(ROOT, "exams", "pbt", "PBT-T[12]-*", "de-nhap.md")))
        if not tep_de:
            self.skipTest("không có đề thật trong exams/pbt")
        for p in tep_de:
            with self.subTest(de=os.path.basename(os.path.dirname(p))):
                t = open(p, encoding="utf-8").read()
                b = V.tach(t)
                cau = {k: v.rstrip("\n") for l, k, v in b if l == "cau"}
                nhom = {k: v.rstrip("\n") for l, k, v in b if l == "nhom"}
                if not cau:
                    continue
                moi, _, _ = V.ap_dung(t, {"cau": cau, "nhom": nhom}, {int(x) for x in cau})
                self.assertEqual(moi, t)


if __name__ == "__main__":
    unittest.main()

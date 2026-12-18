import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).parent
sys.path.insert(0, str(ROOT / "skill" / "scripts"))

import b4_goi_doc as G  # noqa: E402

KHUNG = "so_cau\tky_nang\n1\tNghe\n2\tNghe\n"
TGY = "# Kho ứng viên\n\n## Nghe 1-4 (trần cấp 2)\n- 가방\n- 학교\n"
DA_DUNG = "# Đáp án đã dùng\n\n## Nhóm 1-4\n① (3)\n"


def dung(tmp, ma="PBT-T1-9999", phan="nghe", da_dung=True):
    d = Path(tmp) / ma
    (d / "goi" / phan).mkdir(parents=True)
    (d / "goi" / phan / "khung.tsv").write_text(KHUNG, encoding="utf-8")
    (d / "goi" / phan / "tu-goi-y.md").write_text(TGY, encoding="utf-8")
    if da_dung:
        (d / "da-dung.md").write_text(DA_DUNG, encoding="utf-8")
    return d


def khoi_theo_nguon(tep):
    """{nhãn: nội dung ghép các đoạn theo thứ tự} từ các tệp gói."""
    ra = {}
    mau = re.compile(r"^=== NGUỒN(?: \(đoạn (\d+)/(\d+)\))?: ([^\n]*) \(sha256 [0-9a-f]+\) ===\n(.*?)\n=== HẾT NGUỒN[^\n]*$", re.S | re.M)
    for t in tep:
        for m in mau.finditer(Path(t).read_text(encoding="utf-8")):
            ra.setdefault(m.group(3), []).append(m.group(4))
    return {k: "".join(c + "\n" for c in v) for k, v in ra.items()}     # mỗi đoạn kết thúc bằng một dấu xuống dòng


class TestNguon(unittest.TestCase):
    def test_thu_tu_va_design_guide_dung_phan(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            nhan = [n for n, _, _ in G.doc_nguon("PBT-T1-9999", "nghe", d)]
            self.assertEqual(nhan[:4], G.NGUON_CHUNG)
            self.assertIn("design-guide/pbt/topik1-nghe.md", nhan)
            self.assertNotIn("design-guide/pbt/topik1-doc.md", nhan)
            self.assertEqual(nhan[-1], "exams/pbt/PBT-T1-9999/da-dung.md")
        for phan, ten in (("nghe-a", "topik2-nghe.md"), ("viet", "topik2-viet.md"), ("doc-b", "topik2-doc.md")):
            with tempfile.TemporaryDirectory() as tmp:
                d = dung(tmp, "PBT-T2-9999", phan)
                self.assertIn("design-guide/pbt/" + ten, [n for n, _, _ in G.doc_nguon("PBT-T2-9999", phan, d)])

    def test_skill_chi_lay_muc_dinh_dang_kich_ban(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            skill = next(v for n, v, _ in G.doc_nguon("PBT-T1-9999", "nghe", d) if n.startswith("skill/SKILL.md"))
        self.assertTrue(skill.startswith("### Định dạng kịch bản"))
        self.assertNotIn("## Lưu ý vận hành tối ưu", skill)
        self.assertNotIn("## Phần B", skill)

    def test_skill_thieu_muc_bao_loi(self):
        with self.assertRaises(G.Loi):
            G._cat_skill("# Skill\n\n## Mục khác\nnội dung\n")

    def test_phan_khong_hop_le(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            with self.assertRaises(G.Loi):
                G.doc_nguon("PBT-T1-9999", "nghe-a", d)       # phần T2 cho mã T1
            with self.assertRaises(G.Loi):
                G.doc_nguon("PBT-T2-9999", "nghe", d)

    def test_thieu_nguon_bat_buoc_bao_loi_con_da_dung_la_tuy_chon(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp, da_dung=False)
            nguon = G.doc_nguon("PBT-T1-9999", "nghe", d)
            self.assertIn("không có tệp này", nguon[-1][1])
            (d / "goi" / "nghe" / "khung.tsv").unlink()
            with self.assertRaisesRegex(G.Loi, "thiếu nguồn bắt buộc"):
                G.doc_nguon("PBT-T1-9999", "nghe", d)


class TestTao(unittest.TestCase):
    def test_gop_nguyen_van_moi_nguon_va_co_dong_ket_thuc(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            tep = G.tao("PBT-T1-9999", "nghe", d)
            self.assertGreaterEqual(len(tep), 1)
            for k, t in enumerate(tep, 1):
                van = t.read_text(encoding="utf-8")
                self.assertIn(f"=== HẾT TỆP {k}/{len(tep)} ===", van)
                self.assertEqual(van.count("=== HẾT TỆP "), 1)           # không lẫn dòng kết thúc vào phần hướng dẫn
                self.assertEqual("=== HẾT GÓI ===" in van, k == len(tep))
                self.assertTrue(van.rstrip("\n").endswith("=== HẾT GÓI ===" if k == len(tep) else f"=== HẾT TỆP {k}/{len(tep)} ==="))
            nguon = G.doc_nguon("PBT-T1-9999", "nghe", d)
            khoi = khoi_theo_nguon(tep)
            self.assertEqual(sorted(khoi), sorted(n for n, _, _ in nguon))
            for nhan, van, _ in nguon:                     # không mất, không tóm tắt
                self.assertEqual(khoi[nhan], van if van.endswith("\n") else van + "\n", nhan)

    def test_muc_luc_va_chi_dan_doc_mot_luot(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            dau = G.tao("PBT-T1-9999", "nghe", d)[0].read_text(encoding="utf-8")
            self.assertIn("MỘT lượt", dau)
            self.assertIn("## Mục lục nguồn", dau)
            self.assertIn("standard/media-standard.md", dau)

    def test_chia_tep_theo_gioi_han_khong_mat_noi_dung(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            tep = G.tao("PBT-T1-9999", "nghe", d, max_bytes=20_000, max_dong=400)
            self.assertGreater(len(tep), 1)
            for t in tep:
                van = t.read_text(encoding="utf-8")
                self.assertLessEqual(len(van.encode("utf-8")), 20_000, t.name)
                self.assertLessEqual(van.count("\n") + 1, 400, t.name)
            khoi = khoi_theo_nguon(tep)
            for nhan, van, _ in G.doc_nguon("PBT-T1-9999", "nghe", d):
                self.assertEqual(khoi[nhan], van if van.endswith("\n") else van + "\n", nhan)
            ten = [t.name for t in tep]
            self.assertEqual(ten, [f"doc-het-{k}.md" for k in range(1, len(tep) + 1)])

    def test_gioi_han_mac_dinh_cua_phan_that(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp, "PBT-T2-9999", "nghe-a")
            tep = G.tao("PBT-T2-9999", "nghe-a", d)
            for t in tep:
                van = t.read_text(encoding="utf-8")
                self.assertLessEqual(len(van.encode("utf-8")), G.MAX_BYTES, t.name)
                self.assertLessEqual(van.count("\n") + 1, G.MAX_DONG, t.name)

    def test_dung_lai_xoa_tep_thua(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            G.tao("PBT-T1-9999", "nghe", d, max_bytes=20_000, max_dong=400)
            self.assertTrue((d / "goi" / "nghe" / "doc-het-2.md").exists())
            G.tao("PBT-T1-9999", "nghe", d)                 # giới hạn mặc định → ít tệp hơn
            tep = sorted(p.name for p in (d / "goi" / "nghe").glob("doc-het-*.md"))
            self.assertEqual(tep, [f"doc-het-{k}.md" for k in range(1, len(tep) + 1)])
            manifest = json.loads((d / "goi" / "nghe" / "doc-het.manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["tep"], tep)

    def test_khong_doi_tep_nguon(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            truoc = {p: p.read_bytes() for p in [ROOT / "skill/SKILL.md", d / "da-dung.md", d / "goi/nghe/khung.tsv"]}
            G.tao("PBT-T1-9999", "nghe", d)
            for p, b in truoc.items():
                self.assertEqual(p.read_bytes(), b)


class TestLoiThoi(unittest.TestCase):
    def test_con_moi_roi_loi_thoi_khi_nguon_doi_hoac_mat_tep(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            self.assertFalse(G.con_moi("PBT-T1-9999", "nghe", d))     # chưa có gói
            G.tao("PBT-T1-9999", "nghe", d)
            self.assertTrue(G.con_moi("PBT-T1-9999", "nghe", d))
            (d / "goi/nghe/tu-goi-y.md").write_text(TGY + "- 새 단어\n", encoding="utf-8")
            self.assertFalse(G.con_moi("PBT-T1-9999", "nghe", d))
            self.assertTrue(G.lam_moi_neu_can("PBT-T1-9999", "nghe", d))
            self.assertTrue(G.con_moi("PBT-T1-9999", "nghe", d))
            self.assertFalse(G.lam_moi_neu_can("PBT-T1-9999", "nghe", d))   # đã mới thì không dựng lại
            (d / "goi/nghe/doc-het-1.md").unlink()
            self.assertFalse(G.con_moi("PBT-T1-9999", "nghe", d))

    def test_nguon_chuan_doi_cung_lam_loi_thoi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            root = Path(tmp) / "root"
            for p in G.NGUON_CHUNG + ["design-guide/pbt/topik1-nghe.md", "standard/media-standard.md"]:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("nội dung " + p, encoding="utf-8")
            (root / "skill").mkdir(exist_ok=True)
            (root / "skill/SKILL.md").write_text("# S\n\n### Định dạng kịch bản v1\nđịnh dạng\n\n## Mục sau\nx\n", encoding="utf-8")
            G.tao("PBT-T1-9999", "nghe", d, root=root)
            self.assertTrue(G.con_moi("PBT-T1-9999", "nghe", d, root=root))
            (root / "standard/media-standard.md").write_text("đổi", encoding="utf-8")
            self.assertFalse(G.con_moi("PBT-T1-9999", "nghe", d, root=root))


DOC_MAU = """# Tài liệu mẫu

mở đầu

## 1. Việc điều phối
nội dung điều phối
### 1.1 Mục con của điều phối
mục con

## 2. Việc của tác nhân soạn
```
# dòng này nằm trong rào, không phải tiêu đề
## 3. cũng không phải tiêu đề
```
nội dung giữ

## 3. Gộp đề
nội dung gộp

## 10. Mục mười
không được khớp nhầm với "## 1."

## 5. Chỉ phần viết
nội dung viết
"""
BAN_DO_MAU = {"luoc": [
    {"tep": "t.md", "tieu_de": ["## 1.", "## 3."], "phan": "*", "ly_do": "điều phối"},
    {"tep": "t.md", "tieu_de": ["## 5."], "phan": "tru:viet", "ly_do": "chỉ viet"},
]}


class TestBanDoMuc(unittest.TestCase):
    def chia(self, phan, ban_do=BAN_DO_MAU, van=DOC_MAU, tep="t.md"):
        return G.chia_theo_ban_do(van, tep, phan, ban_do)

    def test_ghep_lai_dung_file_goc_moi_phan(self):
        for phan in ("nghe", "viet", "doc-a"):
            self.assertEqual("".join(s[1] for s in self.chia(phan)), DOC_MAU)

    def test_luoc_dung_muc_ke_ca_muc_con(self):
        luoc = {s[2] for s in self.chia("nghe") if s[0] == "luoc"}
        self.assertEqual(luoc, {"## 1. Việc điều phối", "## 3. Gộp đề", "## 5. Chỉ phần viết"})
        giu = "".join(s[1] for s in self.chia("nghe") if s[0] == "giu")
        self.assertNotIn("mục con", giu)
        self.assertNotIn("nội dung điều phối", giu)
        self.assertIn("nội dung giữ", giu)
        self.assertIn("mở đầu", giu)

    def test_khong_khop_nham_muc_muoi_voi_muc_1(self):
        giu = "".join(s[1] for s in self.chia("nghe") if s[0] == "giu")
        self.assertIn("## 10. Mục mười", giu)

    def test_dong_thang_hang_trong_rao_khong_la_tieu_de(self):
        giu = "".join(s[1] for s in self.chia("nghe") if s[0] == "giu")
        self.assertIn("## 3. cũng không phải tiêu đề", giu)      # nằm trong rào ``` nên không bị lược
        self.assertIn("# dòng này nằm trong rào", giu)

    def test_chon_phan_tru_viet(self):
        self.assertIn("nội dung viết", "".join(s[1] for s in self.chia("viet") if s[0] == "giu"))
        self.assertNotIn("nội dung viết", "".join(s[1] for s in self.chia("doc-b") if s[0] == "giu"))

    def test_chi_phan(self):
        bd = {"luoc": [{"tep": "t.md", "tieu_de": ["## 3."], "phan": "chi:viet", "ly_do": "x"}]}
        self.assertNotIn("nội dung gộp", "".join(s[1] for s in self.chia("viet", bd) if s[0] == "giu"))
        self.assertIn("nội dung gộp", "".join(s[1] for s in self.chia("nghe", bd) if s[0] == "giu"))

    def test_tep_khong_co_quy_tac_giu_nguyen(self):
        self.assertEqual(self.chia("nghe", tep="khac.md"), [("giu", DOC_MAU, "", "")])
        self.assertEqual(self.chia("nghe", ban_do={"luoc": []}), [("giu", DOC_MAU, "", "")])

    def test_muc_la_hoac_quy_tac_khong_khop_thi_giu(self):
        bd = {"luoc": [{"tep": "t.md", "tieu_de": ["## 99."], "phan": "*", "ly_do": "x"}]}
        self.assertEqual(self.chia("nghe", bd), [("giu", DOC_MAU, "", "")])

    def test_gia_tri_phan_sai_bao_loi(self):
        with self.assertRaises(G.Loi):
            self.chia("nghe", {"luoc": [{"tep": "t.md", "tieu_de": ["## 1."], "phan": "sai", "ly_do": "x"}]})


class TestBanDoTrongGoi(unittest.TestCase):
    def root_gia(self, tmp, ban_do):
        root = Path(tmp) / "root"
        for p in G.NGUON_CHUNG + ["design-guide/pbt/topik1-nghe.md", "standard/media-standard.md"]:
            (root / p).parent.mkdir(parents=True, exist_ok=True)
            (root / p).write_text("# Tiêu đề\n\n## 1. Điều phối\nviệc điều phối " + p + "\n\n## 2. Soạn\nviệc soạn " + p + "\n", encoding="utf-8")
        (root / "skill/SKILL.md").write_text("# S\n\n### Định dạng kịch bản v1\nđịnh dạng\n\n## Mục sau\nx\n", encoding="utf-8")
        (root / "skill/giao-viec-mau").mkdir(parents=True, exist_ok=True)
        (root / "skill/giao-viec-mau/ban-do-muc.json").write_text(json.dumps(ban_do), encoding="utf-8")
        return root

    BD = {"luoc": [{"tep": "skill/soan-song-song.md", "tieu_de": ["## 1."], "phan": "*", "ly_do": "việc điều phối"}]}

    def test_goi_khong_chua_muc_luoc_va_dau_goi_liet_ke(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, root = dung(tmp), self.root_gia(tmp, self.BD)
            tep = G.tao("PBT-T1-9999", "nghe", d, root=root)
            van = "".join(t.read_text(encoding="utf-8") for t in tep)
            self.assertNotIn("việc điều phối skill/soan-song-song.md", van)
            self.assertIn("việc điều phối standard/pbt/PBT-standard.md", van)   # tệp khác không bị lược
            self.assertIn("## Mục đã lược khỏi gói", tep[0].read_text(encoding="utf-8"))
            self.assertIn("skill/soan-song-song.md: ## 1. Điều phối", van)
            self.assertIn("việc điều phối", van)       # lý do
            manifest = json.loads((d / "goi/nghe/doc-het.manifest.json").read_text(encoding="utf-8"))
            self.assertEqual([x["tieu_de"] for x in manifest["luoc"]], ["## 1. Điều phối"])

    def test_khong_co_ban_do_thi_khong_luoc_gi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, root = dung(tmp), self.root_gia(tmp, {"luoc": []})
            tep = G.tao("PBT-T1-9999", "nghe", d, root=root)
            self.assertNotIn("## Mục đã lược", tep[0].read_text(encoding="utf-8"))
            self.assertIn("việc điều phối skill/soan-song-song.md", "".join(t.read_text(encoding="utf-8") for t in tep))

    def test_doi_ban_do_lam_goi_loi_thoi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d, root = dung(tmp), self.root_gia(tmp, self.BD)
            G.tao("PBT-T1-9999", "nghe", d, root=root)
            self.assertTrue(G.con_moi("PBT-T1-9999", "nghe", d, root=root))
            (root / "skill/giao-viec-mau/ban-do-muc.json").write_text(json.dumps({"luoc": []}), encoding="utf-8")
            self.assertFalse(G.con_moi("PBT-T1-9999", "nghe", d, root=root))

    def test_khong_luoc_tai_lieu_cua_de_va_skill(self):
        # bản đồ chỉ áp cho tệp chuẩn của project; khung/gợi ý/đáp án đã dùng và mục SKILL.md luôn giữ nguyên
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            root = self.root_gia(tmp, {"luoc": [{"tep": "exams/pbt/PBT-T1-9999/da-dung.md", "tieu_de": ["## "], "phan": "*", "ly_do": "x"}]})
            van = "".join(t.read_text(encoding="utf-8") for t in G.tao("PBT-T1-9999", "nghe", d, root=root))
            self.assertIn("Nhóm 1-4", van)
            self.assertIn("### Định dạng kịch bản v1", van)


class TestBanDoThat(unittest.TestCase):
    def setUp(self):
        self.bd = G.doc_ban_do()

    def test_moi_quy_tac_khop_it_nhat_mot_tieu_de_that(self):
        self.assertTrue(self.bd["luoc"])
        for r in self.bd["luoc"]:
            van = (ROOT / r["tep"]).read_text(encoding="utf-8")
            tieu = [d for _, _, d in G._tieu_de_ngoai_rao(van)]
            for truoc in r["tieu_de"]:
                self.assertTrue([d for d in tieu if d.startswith(truoc)], f"{r['tep']}: không còn mục {truoc!r}; cập nhật ban-do-muc.json")

    def test_ghep_lai_dung_tung_tep_chuan_that(self):
        for tep in sorted({r["tep"] for r in self.bd["luoc"]}):
            van = (ROOT / tep).read_text(encoding="utf-8")
            for phan in ("nghe-a", "viet", "nghe", "doc"):
                seg = G.chia_theo_ban_do(van, tep, phan, self.bd)
                self.assertEqual("".join(s[1] for s in seg), van, (tep, phan))

    def test_chi_luoc_dung_nhung_muc_da_duoc_duyet(self):
        duoc_phep = {("skill/soan-song-song.md", t) for t in ("## 1.", "## 3.", "## 5.")} | \
                    {("standard/pbt/PBT-standard.md", t) for t in ("## 5.", "## 7.", "## 8.")}
        thuc_te = {(r["tep"], t) for r in self.bd["luoc"] for t in r["tieu_de"]}
        self.assertEqual(thuc_te, duoc_phep)

    def test_phan_viet_giu_muc_5_cua_chuan_con_phan_khac_thi_luoc(self):
        van = (ROOT / "standard/pbt/PBT-standard.md").read_text(encoding="utf-8")
        giu = lambda phan: "".join(s[1] for s in G.chia_theo_ban_do(van, "standard/pbt/PBT-standard.md", phan, self.bd) if s[0] == "giu")
        self.assertIn("## 5. Phần Viết TOPIK II", giu("viet"))
        for phan in ("nghe-a", "doc-b", "nghe", "doc"):
            self.assertNotIn("## 5. Phần Viết TOPIK II", giu(phan))
        for phan in ("viet", "nghe-a", "doc"):
            self.assertNotIn("## 7. Các điểm đã chốt", giu(phan))
            self.assertIn("## 4. Bản đồ dạng câu", giu(phan))        # mục quy tắc vẫn còn

    def test_mục_điều_phối_của_soan_song_song_bị_luoc_con_mau_giao_viec_thi_giu(self):
        van = (ROOT / "skill/soan-song-song.md").read_text(encoding="utf-8")
        giu = "".join(s[1] for s in G.chia_theo_ban_do(van, "skill/soan-song-song.md", "nghe", self.bd) if s[0] == "giu")
        for muc in ("## 1. Chuẩn bị", "## 3. Gộp và kiểm toàn đề", "## 5. Mức song song"):
            self.assertNotIn(muc, giu)
        for muc in ("## 2. Lời giao việc cho một phần", "## 4. Bài học"):
            self.assertIn(muc, giu)


class TestDongLenh(unittest.TestCase):
    def test_main_tao_va_kiem(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            self.assertEqual(G.main(["PBT-T1-9999", "nghe", "--thu-muc-de", str(d), "--kiem"]), 1)
            self.assertEqual(G.main(["PBT-T1-9999", "nghe", "--thu-muc-de", str(d)]), 0)
            self.assertEqual(G.main(["PBT-T1-9999", "nghe", "--thu-muc-de", str(d), "--kiem"]), 0)

    def test_main_bao_loi_thieu_nguon(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = dung(tmp)
            (d / "goi/nghe/khung.tsv").unlink()
            self.assertEqual(G.main(["PBT-T1-9999", "nghe", "--thu-muc-de", str(d)]), 1)


if __name__ == "__main__":
    unittest.main()

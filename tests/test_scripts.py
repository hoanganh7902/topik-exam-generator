"""Kiểm thử các script của skill (chạy bằng Python thuần, không cần pytest).

Chạy tất cả:  python3 tests/run_tests.py          (KHÔNG dùng -I: một số test cần kiwipiepy ở gói người dùng)
Chạy một lớp: python3 -m unittest tests.test_scripts.TestParseCau -v   (từ thư mục gốc dự án)

Mỗi test dựng một "đề giả" nhỏ trong thư mục tạm, không đụng tới exams/ thật.
Test nào cần kiwipiepy sẽ tự bỏ qua (skip) khi chưa cài, và báo rõ lý do.
"""
import csv, importlib, json, os, shutil, subprocess, sys, tempfile, textwrap, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SCRIPTS = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SCRIPTS)

try:
    import kiwipiepy  # noqa: F401
    HAS_KIWI = True
except Exception:  # noqa
    HAS_KIWI = False

KHUNG_COLS = ["so_cau", "ky_nang", "nhom_dang", "dang_cau", "nhom_chung", "diem", "tran_tu_vung",
              "kieu_tra_loi", "muc_kho", "huong_dan_chu_de", "dap_an_dung"]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(textwrap.dedent(text).lstrip("\n"))


def write_khung(path, rows):
    """rows: list of dict {so_cau, ky_nang, nhom_dang, diem, tran_tu_vung, muc_kho, dap_an_dung}."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=KHUNG_COLS, delimiter="\t")
        w.writeheader()
        for r in rows:
            base = {c: "" for c in KHUNG_COLS}
            base.update(ky_nang="Đọc", tran_tu_vung="2", diem="2", muc_kho="vừa")
            base.update(r)
            w.writerow(base)


def run_script(name, args, cwd=None):
    p = subprocess.run([sys.executable, os.path.join(SCRIPTS, name)] + args, capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout + p.stderr


# ---------------------------------------------------------------- b5_check_structure
DRAFT_31 = """
# PBT-T1-0001: Bản nháp tổng

Trạng thái: thử.

---

## Nhóm 31–33

**Câu lệnh:** 무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.

<보기>
월요일입니다. 화요일입니다.
❶ 요일　② 나라　③ 이름　④ 가게

### câu 31 (2점; vừa; đáp án ①)

아버지가 계십니다. 어머니가 계십니다.

{OPTS}

Nhiễu: ② B1; ③ B4; ④ B1.
"""


class TestParseCau(unittest.TestCase):
    """Lỗi từng gặp: dòng 'Nhiễu:' chứa ①②④ bị đọc nhầm thành phương án."""

    def setUp(self):
        self.m = importlib.import_module("b5_check_structure")

    def test_nhieu_khong_thanh_phuong_an(self):
        text = DRAFT_31.replace("{OPTS}", "① 가족　② 시간　③ 이름　④ 나이")
        c = self.m.parse_cau(text)
        self.assertEqual(set(c[31]["options"]), set("①②③④"))
        self.assertEqual(c[31]["options"]["①"], "가족")
        self.assertEqual(c[31]["dap_an_text"], "가족")
        for v in c[31]["options"].values():
            self.assertNotIn("B1", v)  # nhãn chiến lược không được lọt vào phương án

    def test_nhieu_co_du_hai_ky_hieu_van_khong_thanh_phuong_an(self):
        """Đúng kiểu lỗi cũ: dòng Nhiễu liệt kê ① và ② (đáp án đúng là ③) rồi ghi đè phương án thật."""
        text = DRAFT_31.replace("đáp án ①", "đáp án ③").replace("{OPTS}", "① 시간　② 나이　③ 가족　④ 이름") \
            .replace("Nhiễu: ② B1; ③ B4; ④ B1.", "Nhiễu: ① D1 (chi tiết); ② D5; ④ D5.")
        c = self.m.parse_cau(text)
        self.assertEqual(c[31]["options"], {"①": "시간", "②": "나이", "③": "가족", "④": "이름"})
        self.assertEqual(c[31]["dap_an_text"], "가족")

    def test_diem_va_dap_an_khai_bao(self):
        c = self.m.parse_cau(DRAFT_31.replace("{OPTS}", "① 가족　② 시간　③ 이름　④ 나이"))
        self.assertEqual(c[31]["diem"], 2)
        self.assertEqual(c[31]["dap_an"], "①")

    def test_han_len(self):
        self.assertEqual(self.m.han_len("아버지가 계십니다. 2번"), 9)  # 4 + 4 + 1 (số và dấu câu không tính)


class TestStructureEndToEnd(unittest.TestCase):
    def make(self, opts):
        tmp = tempfile.TemporaryDirectory()
        root = tmp.name
        d = os.path.join(root, "PBT-T1-0001")
        write(os.path.join(d, "de-nhap.md"), DRAFT_31.replace("{OPTS}", opts))
        write_khung(os.path.join(d, "khung.tsv"), [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="①")])
        return tmp, root

    @unittest.skipUnless(HAS_KIWI, "thiếu kiwipiepy")
    def test_tu_vuot_tran_trong_phuong_an_bi_bat(self):
        tmp, root = self.make("① 가족　② 철학　③ 이름　④ 나이")  # 철학 cấp 5
        with tmp:
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root])
            self.assertNotEqual(rc, 0, out)
            self.assertIn("철학", out)

    @unittest.skipUnless(HAS_KIWI, "thiếu kiwipiepy")
    def test_de_sach_khong_co_loi_tu_vung(self):
        tmp, root = self.make("① 가족　② 시간　③ 이름　④ 나이")
        with tmp:
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root])
            self.assertNotIn("từ vượt trần", out)

    @unittest.skipUnless(HAS_KIWI, "thiếu kiwipiepy")
    def test_danh_tu_ghep_tach_duoc_thi_khong_bao(self):
        tmp, root = self.make("① 영화표　② 시간　③ 이름　④ 나이")  # 영화 + 표 trong kho
        with tmp:
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root])
            self.assertNotIn("영화표", out)

    def test_kiem_rieng_khoang_cau_khong_bao_thieu_cau_va_khong_ghi_file(self):
        tmp, root = self.make("① 가족　② 시간　③ 이름　④ 나이")
        with tmp:
            # khung có thêm câu 32 chưa soạn: kiểm cả đề thì báo thiếu, kiểm riêng câu 31 thì không
            write_khung(os.path.join(root, "PBT-T1-0001", "khung.tsv"),
                        [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="①"),
                         dict(so_cau="32", nhom_dang="31-33", dap_an_dung="②")])
            rc_all, out_all = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root])
            self.assertIn("chưa có câu", out_all)
            report = os.path.join(root, "PBT-T1-0001", "bao-cao-cau-truc.md")
            os.remove(report)
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root, "--cau", "31"])
            self.assertEqual(rc, 0, out)
            self.assertNotIn("chưa có câu", out)
            self.assertFalse(os.path.exists(report))  # chế độ từng nhóm không đè báo cáo đầy đủ

    def test_kiem_rieng_van_bat_loi_trong_khoang(self):
        tmp, root = self.make("① 가족　② 시간　③ 이름　④ 나이")
        with tmp:
            write_khung(os.path.join(root, "PBT-T1-0001", "khung.tsv"),
                        [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="③")])
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root, "--cau", "31-33"])
            self.assertEqual(rc, 1)
            self.assertIn("khác khung", out)

    def test_kiem_rieng_khoang_khong_co_cau(self):
        tmp, root = self.make("① 가족　② 시간　③ 이름　④ 나이")
        with tmp:
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root, "--cau", "50-52"])
            self.assertNotEqual(rc, 0)

    def test_dap_an_khac_khung_bi_bat(self):
        tmp, root = self.make("① 가족　② 시간　③ 이름　④ 나이")
        with tmp:
            write_khung(os.path.join(root, "PBT-T1-0001", "khung.tsv"),
                        [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="③")])
            rc, out = run_script("b5_check_structure.py", ["PBT-T1-0001", "--so-de", root])
            self.assertNotEqual(rc, 0)
            self.assertIn("khác khung", out)


# ---------------------------------------------------------------- b4_gen_scripts
NGHE = """
## Nhóm 1–2

**Câu lệnh:** 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.

<보기>
가 : 우산이에요?
나 : ____
❶ 네, 우산이에요.　② 아니요.　③ 네.　④ 아니요, 작아요.

### câu 1 (4점; khó; đáp án ③)

```
[VOICE | câu 1]
여자 : 이 신발은 얼마예요?
```
① 네.　② 어제요.　③ 삼만 원이에요.　④ 편해요.

## Nhóm 5–6

**Câu lệnh:** 다음을 듣고 <보기>와 같이 이어지는 말을 고르십시오.

<보기>
가 : 안녕하세요?
나 : ____
❶ 안녕하세요?　② 고마워요.　③ 미안해요.　④ 잘 가요.

### câu 5 (4점; dễ; đáp án ①)

```
[VOICE | câu 5]
남자 : 생일 축하해요.
```
① 고마워요.　② 안녕.　③ 미안해요.　④ 잘 가요.

## Nhóm 25–26

**Câu lệnh:** 다음을 듣고 물음에 답하십시오. (25. 왜 이야기합니까? / 26. 같은 것을 고르십시오.)

```
[VOICE | câu 25–26]
[딩동댕]
여자 : 안내 말씀 드립니다. 내일은 병원이 문을 닫습니다.
[딩동댕]
```

### câu 25 (3점; dễ; đáp án ①)

① 알려 주려고　② 소개하려고　③ 안내하려고　④ 신청받으려고

## Nhóm 27–28

**Câu lệnh:** 다음을 듣고 물음에 답하십시오. (27. 무엇에 대해 이야기합니까? / 28. 같은 것을 고르십시오.)

```
[VOICE | câu 27–28]
남자 : 집이 어때요?
여자 : 아주 좋아요.
```

### câu 27 (3점; dễ; đáp án ②)

① 학교　② 집　③ 회사　④ 병원

## Nhóm 29–30

**Câu lệnh:** 다음을 듣고 물음에 답하십시오. (29. 왜 왔습니까? / 30. 같은 것을 고르십시오.)

```
[VOICE | câu 29–30]
여자 : 수업이 있어요?
남자 : 네, 저녁에 있어요.
```

### câu 29 (3점; vừa; đáp án ④)

① 책　② 선생님　③ 학교　④ 수업

### câu 30 (4점; dễ; đáp án ④)

① 낮　② 아침　③ 없어요　④ 저녁에 있어요
"""


class TestGenScripts(unittest.TestCase):
    def setUp(self):
        self.m = importlib.import_module("b4_gen_scripts")
        groups, loi = self.m.parse_nghe(NGHE)
        self.assertEqual(loi, [])
        self.files = {n: (h, b) for n, h, b in self.m.build_files("T1", groups)}

    def test_danh_sach_tep(self):
        self.assertEqual(sorted(self.files), ["1-00", "1-01", "1-05", "1-25", "1-26", "1-27", "1-28", "1-29", "1-30"])

    def test_cau_1_doc_hai_lan_khong_co_lai_nghe_va_co_boki(self):
        head, body = self.files["1-01"]
        txt = "\n".join(body)
        self.assertIn("rate +0%", head)
        self.assertEqual(sum(1 for l in body if l == "(nữ) 이 신발은 얼마예요?"), 2)  # đọc 2 lần
        self.assertNotIn("다시 들으십시오", txt)  # câu 1–4 chưa có "다시 들으십시오"
        self.assertEqual(sum(1 for l in body if l == "(nam) 우산이에요?"), 2)  # <보기> đọc 2 lần
        self.assertIn("정답은 1번입니다", txt)
        self.assertIn("(nghỉ chọn đáp án 24 s)", txt)
        self.assertIn("1번부터 2번까지", txt)

    def test_cau_5_co_lai_nghe(self):
        _, body = self.files["1-05"]
        self.assertIn("(dẫn) 다시 들으십시오.", body)

    def test_cap_cau_dung_chung_doan_nghe(self):
        _, b25 = self.files["1-25"]
        _, b26 = self.files["1-26"]
        self.assertEqual(sum(1 for l in b25 if l.startswith("(chuông")), 4)  # 2 chuông x 2 lần đọc
        self.assertEqual(b26, ["(dẫn) 26번.", "(nghỉ chọn đáp án 25 s)"])  # chỉ số câu rồi im lặng

    def test_rate_hoi_thoai_dai(self):
        # từ 2026-12-04 mọi câu TOPIK I đọc tốc độ bình thường (voice cũ -30%/-35% bị phản hồi là chậm)
        self.assertIn("rate +0%", self.files["1-26"][0])
        self.assertIn("rate +0%", self.files["1-27"][0])

    def test_cau_cuoi_co_loi_ket_va_nghi_45(self):
        _, body = self.files["1-30"]
        self.assertIn("(nghỉ chọn đáp án 45 s)", body)
        self.assertEqual(body[-1], "(dẫn) " + self.m.KET)

    def test_tep_mo_dau(self):
        _, body = self.files["1-00"]
        self.assertIn("(nhạc 24 s)", body)
        self.assertTrue(body[0].startswith("(dẫn) 다음은 듣기 평가를"))

    def test_voice_thieu_nhan_bi_bao(self):
        bad = NGHE.replace("여자 : 이 신발은 얼마예요?", "이 신발은 얼마예요?")
        _, loi = self.m.parse_nghe(bad)
        self.assertTrue(any("nhãn" in x for x in loi))

    def test_khuon_hinh(self):
        ok = "```\n[HÌNH | câu 7 | loại C | tệp 7_a.png | 717x806 px]\nCấu trúc: bảng\nLớp chữ (code ghép):\n  [1] \"x\"\n```"
        old = "```\n[HÌNH | câu 15 | 4 tranh]\nCảnh chung: ...\n```"
        _, l1 = self.m.check_hinh([("n", ok)])
        _, l2 = self.m.check_hinh([("n", old)])
        self.assertEqual(l1, [])
        self.assertTrue(any("sai khuôn" in x for x in l2))


# ---------------------------------------------------------------- b5_check_similar
class TestSimilar(unittest.TestCase):
    def make_pair(self, new_text):
        tmp = tempfile.TemporaryDirectory()
        root = tmp.name
        old = """
        ## Nhóm 31–33

        **Câu lệnh:** 무엇에 대한 내용입니까?

        ### câu 31 (2점; vừa; đáp án ①)

        아버지가 계십니다. 어머니가 계십니다.

        ① 가족　② 시간　③ 이름　④ 나이

        Nhiễu: ② B1; ③ B4; ④ B1.

        ### câu 32 (2점; vừa; đáp án ②)

        오늘은 비가 옵니다. 내일은 눈이 옵니다.

        ① 시간　② 날씨　③ 요일　④ 계절

        Nhiễu: ① B1.
        """
        write(os.path.join(root, "PBT-T1-0001", "de-nhap.md"), old)
        write(os.path.join(root, "PBT-T1-0002", "de-nhap.md"), new_text)
        for m in ("PBT-T1-0001", "PBT-T1-0002"):
            write_khung(os.path.join(root, m, "khung.tsv"),
                        [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="①"),
                         dict(so_cau="32", nhom_dang="31-33", dap_an_dung="②")])
        return tmp, root

    def test_trung_y_bi_loc_va_khac_y_khong(self):
        new = """
        ## Nhóm 31–33

        **Câu lệnh:** 무엇에 대한 내용입니까?

        ### câu 31 (2점; vừa; đáp án ①)

        아버지가 계십니다. 어머니가 계십니다.

        ① 가족　② 시간　③ 이름　④ 나이

        ### câu 32 (2점; vừa; đáp án ③)

        저는 한국 음식을 좋아합니다.

        ① 시간　② 날씨　③ 음식　④ 계절
        """
        tmp, root = self.make_pair(new)
        with tmp:
            rc, out = run_script("b5_check_similar.py", ["PBT-T1-0002", "--so-de", root])
            rep = open(os.path.join(root, "PBT-T1-0002", "bao-cao-cung-y.md"), encoding="utf-8").read()
            self.assertIn("câu 31 ↔ câu 31", rep)          # giống hệt: bị lọc
            self.assertNotIn("câu 32 ↔", rep)              # khác ý, đáp án ngắn khác nhau: không báo

    def test_doan_van_chung_duoc_ghep_vao_noi_dung(self):
        """Hai đề cùng câu lệnh nhưng đoạn văn chung khác nhau thì KHÔNG được báo trùng."""
        tpl = """
        ## Nhóm 49–50

        **Câu lệnh:** 다음을 읽고 물음에 답하십시오.

        **Đoạn văn (dùng chung câu 49–50; tùy bút ngắn):**

        %s

        ### câu 49 (2점; vừa; đáp án ①)

        **Câu lệnh:** 윗글의 내용과 같은 것을 고르십시오.

        ① 가나다라마바　② 사아자차카타　③ 파하갸냐댜랴　④ 먀뱌샤야쟈챠
        """
        a = tpl % "저는 주말마다 어머니와 같이 시장에 갑니다. 시장에는 과일이 많습니다."
        b = (tpl % "우리 학교 앞에는 큰 도서관이 있습니다. 저는 매일 저녁에 책을 읽습니다.").replace(
            "가나다라마바", "고노도로모보")
        with tempfile.TemporaryDirectory() as root:
            write(os.path.join(root, "PBT-T1-0001", "de-nhap.md"), a)
            write(os.path.join(root, "PBT-T1-0002", "de-nhap.md"), b)
            for m in ("PBT-T1-0001", "PBT-T1-0002"):
                write_khung(os.path.join(root, m, "khung.tsv"),
                            [dict(so_cau="49", nhom_dang="49-50", dap_an_dung="①")])
            run_script("b5_check_similar.py", ["PBT-T1-0002", "--so-de", root])
            rep = open(os.path.join(root, "PBT-T1-0002", "bao-cao-cung-y.md"), encoding="utf-8").read()
            self.assertNotIn("câu 49 ↔ câu 49", rep)

    def test_chua_co_de_khac_thi_dat_mac_nhien(self):
        tmp = tempfile.TemporaryDirectory()
        with tmp:
            root = tmp.name
            write(os.path.join(root, "PBT-T1-0001", "de-nhap.md"),
                  "## Nhóm 31–33\n\n### câu 31 (2점; vừa; đáp án ①)\n\n안녕하세요.\n\n① 가　② 나　③ 다　④ 라\n")
            write_khung(os.path.join(root, "PBT-T1-0001", "khung.tsv"), [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="①")])
            rc, out = run_script("b5_check_similar.py", ["PBT-T1-0001", "--so-de", root])
            rep = open(os.path.join(root, "PBT-T1-0001", "bao-cao-cung-y.md"), encoding="utf-8").read()
            self.assertIn("không có gì để so", rep)


# ---------------------------------------------------------------- b5_check_nhan, mục mềm
class TestNhanVaMucMem(unittest.TestCase):
    def test_chia_duyet_nghe_doc_va_muc_mem_khong_can_phan_xu(self):
        with tempfile.TemporaryDirectory() as root:
            vd = os.path.join(root, "PBT-T1-0009", "vong1")
            lt = os.path.join(vd, "luot")
            write(os.path.join(lt, "chia.json"), json.dumps({"chia": True, "A": [1], "B": [31]}))
            write(os.path.join(lt, "a.json"), json.dumps({"da_kiem": [1], "loi": [], "quyet_dinh": [
                {"ma_muc": "B5", "cau": 1, "quyet_dinh": "chấp nhận", "ly_do": "x"}]}))
            write(os.path.join(lt, "b.json"), json.dumps({"da_kiem": [31], "loi": [
                {"ma_muc": "A7", "cau": 31, "muc": "CẢNH BÁO", "mo_ta": "gượng", "sua": "đổi"}], "quyet_dinh": []}))
            rc, out = run_script("b5_merge_native_review.py", ["PBT-T1-0009", "--a", os.path.join(lt, "a.json"),
                                 "--b", os.path.join(lt, "b.json"), "--chia", os.path.join(lt, "chia.json"), "--so-de", root])
            self.assertEqual(rc, 0, out)      # không cần người phân xử
            t = json.load(open(os.path.join(vd, "tang3.json"), encoding="utf-8"))
            self.assertEqual(t["da_kiem"], [1, 31])
            self.assertEqual([x["muc"] for x in t["loi"]], ["GHI CHÚ"])

    def test_dia_danh_khong_khop_chuoi_con(self):
        import re
        import b5_check_extra as e
        w = "대전"
        kh = lambda line: re.search(r"(?<![가-힣])" + w + e.LOAI_TRU_DIA_DANH, line)
        self.assertIsNone(kh("휴대전화를 바꿀 거예요?"))
        self.assertIsNotNone(kh("대전에 갑니다."))

    def test_nhan_mot_chien_luoc_bi_bao(self):
        import b5_check_nhan as m
        t = """
### câu 7 (3점; khó; đáp án ①)

① 가　② 나　③ 다　④ 라

Nhiễu: ② B1; ③ B1; ④ B1.

### câu 8 (3점; khó; đáp án ①)

① 가　② 나　③ 다　④ 라

Nhiễu: ② B1; ③ B3; ④ B1.
"""
        r = m.kiem(t)
        self.assertEqual([x["cau"] for x in r], [7])
        self.assertEqual(r[0]["muc"], "CẢNH BÁO")

    def test_ho_F_chi_ghi_chu_va_nhan_cho_dap_an_dung_bi_bat(self):
        import b5_check_nhan as m
        t = """
### câu 34 (2점; vừa; đáp án ②)

① 를　② 로　③ 에　④ 가

Nhiễu: ① F2; ③ F2; ④ F2.

### câu 35 (2점; vừa; đáp án ②)

① 가　② 나　③ 다　④ 라

Nhiễu: ① B1; ② B3; ④ B1.
"""
        r = {x["cau"]: x for x in m.kiem(t)}
        self.assertEqual(r[34]["muc"], "GHI CHÚ")
        self.assertIn("đáp án đúng", r[35]["mo_ta"])

    def test_muc_mem_khong_thanh_CHAN(self):
        from b5_merge_native_review import SOFT
        for ma in ("A7", "D3", "D5", "A4"):
            self.assertIn(ma, SOFT)
        for ma in ("A2", "A3", "A5", "B5", "D7", "F4"):
            self.assertNotIn(ma, SOFT)


# ---------------------------------------------------------------- tối ưu chi phí (2026-12-02)
class TestToiUu(unittest.TestCase):
    def test_uoc_thoi_luong_cong_dung(self):
        import b4_gen_scripts as g
        files = [("1-01", "[TỆP 1-01 | rate -30%]", ["(dẫn) 안녕하세요", "(nghỉ 4 s)", "(nam) 가나다", "(nhạc 10 s)"])]
        phut = g.uoc_thoi_luong(files)
        mong = (g.SEC_PER_CHAR_T1_RATE0 * (5 + 3) + 4 + 10) / 60
        self.assertAlmostEqual(phut, mong, places=6)

    def test_dung_trich_chi_giu_nhom_can_test(self):
        import b5_round as r
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as luot:
            write(os.path.join(d, "de-nhap.md"), """
            # Tiêu đề

            ## Nhóm 1–2

            ### câu 1 (3점; dễ; đáp án ①)

            가나다

            ## Nhóm 3–4

            **Đoạn văn (dùng chung câu 3–4; ngắn):**

            라마바

            ### câu 3 (3점; dễ; đáp án ①)

            사아자

            ### câu 4 (3점; dễ; đáp án ①)

            차카타
            """)
            self.assertTrue(r.dung_trich(d, {4}, luot))
            t = open(os.path.join(luot, "de-trich.md"), encoding="utf-8").read()
            self.assertIn("라마바", t)       # đoạn chung của nhóm có câu 4
            self.assertNotIn("가나다", t)    # nhóm 1–2 không cần test

    def test_chuan_bi_tu_choi_khi_luot_chua_gom(self):
        with tempfile.TemporaryDirectory() as root:
            d = os.path.join(root, "PBT-T1-0009")
            write(os.path.join(d, "de-nhap.md"), "## Nhóm 31–33\n\n### câu 31 (2점; vừa; đáp án ①)\n\nx\n")
            write(os.path.join(d, "vong1", "luot", "a.json"), "{}")
            write(os.path.join(d, "vong1", "luot", "trang-thai-luot.json"), '{"tang2": true, "tang3": false}')
            rc, out = run_script("b5_round.py", ["chuan-bi", "PBT-T1-0009", "--so-de", root])
            self.assertNotEqual(rc, 0)
            self.assertIn("chưa gom", out)


# ---------------------------------------------------------------- b5_run_evals
MINI = """
## Nhóm 31–33

**Câu lệnh:** 무엇에 대한 내용입니까?

### câu 31 (2점; vừa; đáp án ①)

아버지가 계십니다. 어머니가 계십니다.

① 가족　② 시간　③ 이름　④ 나이

### câu 32 (2점; vừa; đáp án ②)

오늘은 비가 옵니다. 내일은 눈이 옵니다.

① 시간　② 날씨　③ 요일　④ 계절
"""


class TestRunEvals(unittest.TestCase):
    """Dấu vân từng câu, điều kiện SẴN SÀNG, chữ ký hết hiệu lực khi câu đổi (chạy --chi-tong-hop, không gọi tầng 1)."""

    def setUp(self):
        self.m = importlib.import_module("b5_run_evals")
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "PBT-T1-0001")
        write(os.path.join(self.d, "de-nhap.md"), MINI)
        self.vd = os.path.join(self.d, "vong1")
        os.makedirs(self.vd, exist_ok=True)
        # đặt sẵn: tầng 1 đã pass cho mọi câu, không còn lỗi tầng 1
        h = self.m.hash_cau(open(os.path.join(self.d, "de-nhap.md"), encoding="utf-8").read())
        st = {"cau": {str(n): {"hash": x, "pass": {"1": True, "2": False, "3": False}} for n, x in h.items()},
              "loi": {"1": [], "2": [], "3": []}, "qd": {}}
        json.dump(st, open(os.path.join(self.vd, "trang-thai.json"), "w", encoding="utf-8"))
        json.dump([], open(os.path.join(self.vd, "tang1.json"), "w"))

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, t, obj):
        json.dump(obj, open(os.path.join(self.vd, f"tang{t}.json"), "w", encoding="utf-8"), ensure_ascii=False)

    def run_evals(self, *extra):
        return run_script("b5_run_evals.py", ["PBT-T1-0001", "--so-de", self.root, "--chi-tong-hop"] + list(extra))

    def report(self):
        return open(os.path.join(self.d, "bao-cao-vong1.md"), encoding="utf-8").read()

    KY = {"nguoi": "thử", "ngay": "2026-12-01", "ket_luan": "đạt"}

    def test_hash_chi_doi_khi_cau_doi(self):
        t = open(os.path.join(self.d, "de-nhap.md"), encoding="utf-8").read()
        h1 = self.m.hash_cau(t)
        h2 = self.m.hash_cau(t.replace("내일은 눈이 옵니다", "내일은 눈이 옵니다 아주"))
        self.assertEqual(h1[31], h2[31])
        self.assertNotEqual(h1[32], h2[32])

    def test_phan_loai_loi(self):
        c = self.m.classify
        self.assertEqual(c("câu 21: từ vượt trần trong phương án: 창가(cấp 4)"), "B2")
        self.assertEqual(c("câu 37: nội dung 21 chữ Hàn ngoài khoảng 10–19"), "B9")
        self.assertEqual(c("bản nháp chưa có câu: 49"), "I1")
        self.assertEqual(c("câu 3: đáp án ② khác khung ③"), "A1")
        self.assertEqual(c("câu 58: mẫu vượt cấp 2 -다고/-자고 말하다: …"), "B5")
        self.assertEqual(c("câu 8: mẫu '은데요' xuất hiện đầu ở quyển 3 (> 2): …"), "B5")

    def test_pass_het_thi_san_sang(self):
        self.put(2, {"da_kiem": [31, 32], "loi": []})
        self.put(3, {"da_kiem": [31, 32], "loi": [], "ky_duyet": self.KY})
        rc, out = self.run_evals()
        self.assertEqual(rc, 0, out)
        self.assertIn("ĐẠT EVALS VÒNG 1", self.report())

    def test_mac_dinh_khong_can_chu_ky(self):
        """Người dùng chốt 2026-12-01: người duyệt làm đúng nguyên tắc rồi báo pass là đủ, không bắt buộc chữ ký."""
        self.put(2, {"da_kiem": [31, 32], "loi": []})
        self.put(3, {"da_kiem": [31, 32], "loi": []})
        rc, out = self.run_evals()
        self.assertEqual(rc, 0, out)
        self.assertIn("ĐẠT EVALS VÒNG 1", self.report())

    def test_che_do_nguoi_that_yeu_cau_chu_ky(self):
        self.put(2, {"da_kiem": [31, 32], "loi": []})
        self.put(3, {"da_kiem": [31, 32], "loi": []})
        rc, _ = self.run_evals("--yeu-cau-ky")
        self.assertEqual(rc, 1)
        self.assertIn("CHƯA ĐẠT EVALS VÒNG 1", self.report())

    def test_loi_chan_khong_duoc_chap_nhan(self):
        loi = [{"ma_muc": "A2", "cau": 31, "muc": "CHẶN", "mo_ta": "hai đáp án", "sua": "sửa"}]
        self.put(2, {"da_kiem": [31, 32], "loi": loi,
                     "quyet_dinh": [{"ma_muc": "A2", "cau": 31, "quyet_dinh": "chấp nhận", "ly_do": "thử"}]})
        self.put(3, {"da_kiem": [31, 32], "loi": [], "ky_duyet": self.KY})
        rc, _ = self.run_evals()
        self.assertEqual(rc, 1)  # CHẶN không bao giờ được "chấp nhận"

    def test_canh_bao_can_quyet_dinh(self):
        cb = [{"ma_muc": "D3", "cau": 32, "muc": "CẢNH BÁO", "mo_ta": "lệch mức khó", "sua": "x"}]
        self.put(2, {"da_kiem": [31, 32], "loi": cb})
        self.put(3, {"da_kiem": [31, 32], "loi": [], "ky_duyet": self.KY})
        rc, _ = self.run_evals()
        self.assertEqual(rc, 1)  # còn CẢNH BÁO chưa có quyết định
        # thêm quyết định hợp lệ: ghi lại tầng 2 với quyết định (file cũ đã được áp dụng một lần và chuyển đi)
        self.put(2, {"da_kiem": [], "loi": [],
                     "quyet_dinh": [{"ma_muc": "D3", "cau": 32, "quyet_dinh": "chấp nhận", "ly_do": "đòn bẩy khác bù"}]})
        self.put(3, {"da_kiem": [], "loi": [], "ky_duyet": self.KY})
        rc, out = self.run_evals()
        self.assertEqual(rc, 0, out)

    def test_cau_doi_thi_chi_cau_do_phai_duyet_lai_va_chu_ky_het_hieu_luc(self):
        self.put(2, {"da_kiem": [31, 32], "loi": []})
        self.put(3, {"da_kiem": [31, 32], "loi": [], "ky_duyet": self.KY})
        self.assertEqual(self.run_evals("--yeu-cau-ky")[0], 0)
        p = os.path.join(self.d, "de-nhap.md")
        t = open(p, encoding="utf-8").read().replace("내일은 눈이 옵니다", "내일은 눈이 많이 옵니다")
        open(p, "w", encoding="utf-8").write(t)
        rc, _ = self.run_evals("--yeu-cau-ky")
        self.assertEqual(rc, 1)
        rep = self.report()
        self.assertIn("Tầng 2: mọi câu đã pass (còn 1 câu chưa: 32)", rep)  # chỉ câu 32 bị test lại
        self.assertIn("cần ký lại", rep)  # ở chế độ người thật, chữ ký không còn hiệu lực

    def test_file_tang_chi_ap_dung_mot_lan(self):
        self.put(2, {"da_kiem": [31, 32], "loi": []})
        self.run_evals()
        self.assertFalse(os.path.exists(os.path.join(self.vd, "tang2.json")))
        self.assertTrue(os.listdir(os.path.join(self.vd, "da-xu-ly")))

    def test_phieu_sua_giu_loi_khi_tang1_bi_chan(self):
        self.assert_blocked_review_findings_are_preserved(1)

    def test_phieu_sua_giu_loi_khi_tang2_bi_chan(self):
        self.assert_blocked_review_findings_are_preserved(2)

    def assert_blocked_review_findings_are_preserved(self, blocked_stage):
        """Lỗi tầng trước không được nuốt kết quả vai khác đã nộp cùng lượt."""
        if blocked_stage == 1:
            self.put(1, [{"ma_muc": "B5", "cau": 31, "muc": "CHẶN",
                          "mo_ta": "ngữ pháp vượt cấp", "tang": 1, "sua": "sửa mẫu"}])
        self.put(2, {"da_kiem": [31, 32], "loi": [
            {"ma_muc": "A2", "cau": 31, "muc": "CHẶN",
             "mo_ta": "hai phương án trùng nhau", "sua": "đổi phương án nhiễu"}]})
        self.put(3, {"da_kiem": [31, 32], "loi": [
            {"ma_muc": "A5", "cau": 32, "muc": "CHẶN",
             "mo_ta": "sai trợ từ trong đáp án", "sua": "sửa trợ từ"}]})
        self.assertEqual(self.run_evals()[0], 1)
        report = self.report()
        self.assertIn("hai phương án trùng nhau", report)
        self.assertIn("sai trợ từ trong đáp án", report)
        round_module = importlib.import_module("b5_round")
        repairs, _ = round_module.phieu_sua(self.d)
        self.assertTrue(any("Câu 31 (A2)" in x for x in repairs))
        self.assertTrue(any("Câu 32 (A5)" in x for x in repairs))
        with open(os.path.join(self.vd, "trang-thai.json"), encoding="utf-8") as stream:
            state = json.load(stream)
        self.assertFalse(state["cau"]["32"]["pass"]["3"])
        self.assertTrue(state["loi"]["3"])


# ---------------------------------------------------------------- b5_check_grammar
@unittest.skipUnless(HAS_KIWI and os.path.exists(os.path.join(ROOT, "vocab", "grammar_patterns.tsv")),
                     "thiếu kiwipiepy hoặc vocab/grammar_patterns.tsv (chạy a1d_grammar_levels.py)")
class TestGrammar(unittest.TestCase):
    def run_text(self, body):
        tmp = tempfile.TemporaryDirectory()
        root = tmp.name
        d = os.path.join(root, "PBT-T1-0001")
        write(os.path.join(d, "de-nhap.md"),
              "## Nhóm 31–33\n\n**Câu lệnh:** 무엇에 대한 내용입니까?\n\n### câu 31 (2점; vừa; đáp án ①)\n\n" + body +
              "\n\n① 가족　② 시간　③ 이름　④ 나이\n")
        write_khung(os.path.join(d, "khung.tsv"), [dict(so_cau="31", nhom_dang="31-33", dap_an_dung="①")])
        rc, out = run_script("b5_check_grammar.py", ["PBT-T1-0001", "--so-de", root, "--cau", "31"])
        tmp.cleanup()
        return rc, out

    def test_mau_trong_danh_sach_chan_bi_chan(self):
        for body, ten in (("비가 오더라도 갑니다.", "더라도"), ("친구가 온다고 말했습니다.", "gián tiếp"),
                          ("그 사람은 키가 크잖아요.", "잖아")):
            rc, out = self.run_text(body)
            self.assertEqual(rc, 1, f"{ten}: {out}")

    def test_cau_don_gian_khong_bi_chan(self):
        rc, out = self.run_text("아버지가 계십니다. 어머니가 계십니다.")
        self.assertEqual(rc, 0, out)

    def test_trich_dan_truc_tiep_khong_bi_chan(self):
        rc, out = self.run_text('손님이 "빵을 잘 아시네요."라고 말했습니다.')
        self.assertEqual(rc, 0, out)
        self.assertIn("0 CHẶN", out)

    def test_kinh_ngu_ghep_mau_da_day_khong_bi_canh_bao(self):
        rc, out = self.run_text("다음 주부터 오실 수 있어요.")
        self.assertNotIn("'시+ᆯ+수'", out)


# ---------------------------------------------------------------- b5_make_review_pack
class TestReviewPack(unittest.TestCase):
    def setUp(self):
        self.m = importlib.import_module("b5_run_evals")
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "PBT-T1-0001")
        write(os.path.join(self.d, "de-nhap.md"), MINI)
        self.vd = os.path.join(self.d, "vong1")
        os.makedirs(self.vd, exist_ok=True)
        h = self.m.hash_cau(open(os.path.join(self.d, "de-nhap.md"), encoding="utf-8").read())
        self.st = {"cau": {str(n): {"hash": x, "pass": {"1": True, "2": True, "3": False}} for n, x in h.items()},
                   "loi": {"1": [], "2": [], "3": []}, "qd": {}}
        self.canh = [{"ma_muc": "D3", "cau": 32, "muc": "CẢNH BÁO", "mo_ta": "mức khó lệch", "sua": "chỉnh đòn bẩy", "tang": 1}]
        self.save()

    def tearDown(self):
        self.tmp.cleanup()

    def save(self):
        json.dump(self.st, open(os.path.join(self.vd, "trang-thai.json"), "w", encoding="utf-8"))
        json.dump(self.canh, open(os.path.join(self.vd, "tang1.json"), "w", encoding="utf-8"), ensure_ascii=False)

    def run_pack(self):
        return run_script("b5_make_review_pack.py", ["PBT-T1-0001", "--so-de", self.root, "--doc-ky", "31"])

    def test_goi_co_bang_canh_bao_trich_cau_va_chu_ky(self):
        rc, out = self.run_pack()
        self.assertEqual(rc, 0, out)
        pack = open(os.path.join(self.d, "goi-duyet-ban-ngu.md"), encoding="utf-8").read()
        self.assertIn("| 1 | 32 | D3 | mức khó lệch | chỉnh đòn bẩy | |", pack)
        self.assertIn("#### câu 32", pack)            # có trích câu liên quan
        self.assertIn("오늘은 비가 옵니다", pack)
        self.assertIn("Mã phiên bản nội dung", pack)
        self.assertIn("Kết luận (chữ ký không bắt buộc)", pack)
        self.assertIn("**31**", pack)                  # câu nên đọc kỹ thêm

    def test_cau_da_co_quyet_dinh_khong_dua_vao_goi(self):
        self.st["qd"]["D3|32"] = {"quyet_dinh": "chấp nhận", "ly_do": "ok"}
        self.save()
        rc, out = self.run_pack()
        self.assertEqual(rc, 0, out)
        pack = open(os.path.join(self.d, "goi-duyet-ban-ngu.md"), encoding="utf-8").read()
        self.assertIn("CẢNH BÁO còn mở (0 mục)", pack)

    def test_con_loi_chan_thi_khong_soan_goi(self):
        self.st["loi"]["2"].append({"ma_muc": "A2", "cau": 31, "muc": "CHẶN", "mo_ta": "x", "sua": "y", "tang": 2})
        self.save()
        rc, out = self.run_pack()
        self.assertNotEqual(rc, 0)
        self.assertFalse(os.path.exists(os.path.join(self.d, "goi-duyet-ban-ngu.md")))


# ---------------------------------------------------------------- b2_build_frame
class TestBuildFrame(unittest.TestCase):
    def build(self, seed="12345"):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "khung.tsv")
            rc, text = run_script("b2_build_frame.py", ["1", "--seed", seed, "--out", out])
            self.assertEqual(rc, 0, text)
            with open(out, encoding="utf-8") as fh:
                return list(csv.DictReader(fh, delimiter="\t"))

    def test_co_cot_do_dai_muc_tieu_khop_muc_kho(self):
        rows = self.build()
        self.assertIn("do_dai_muc_tieu", rows[0])
        tien_to = {"dễ": "ngắn", "vừa": "vừa", "khó": "dài"}
        dem = 0
        rk = {"dễ": 0, "vừa": 1, "khó": 2}
        for r in rows:
            v = r["do_dai_muc_tieu"]
            if v:
                dem += 1
                muc = r["muc_kho"]
                if r["nhom_chung"]:   # nhóm chung một văn bản: lấy theo mức khó cao nhất của nhóm
                    muc = max((x["muc_kho"] for x in rows if x["nhom_chung"] == r["nhom_chung"]), key=lambda m: rk[m])
                self.assertTrue(v.startswith(tien_to[muc]), (r["so_cau"], muc, v))
        # mọi câu trong cùng nhóm chung có cùng mục tiêu độ dài
        for g in {r["nhom_chung"] for r in rows if r["nhom_chung"]}:
            self.assertEqual(len({r["do_dai_muc_tieu"] for r in rows if r["nhom_chung"] == g}), 1, g)
        self.assertGreater(dem, 30)  # nhiều nhóm có khoảng chia, gồm cả bảng nhóm 49–70

    def test_nhom_bang_49_70_cung_co_muc_tieu(self):
        rows = {int(r["so_cau"]): r for r in self.build()}
        for n in (49, 61, 69):
            self.assertTrue(rows[n]["do_dai_muc_tieu"], n)

    def test_cung_seed_cung_ket_qua(self):
        a, b = self.build("777"), self.build("777")
        self.assertEqual([(r["muc_kho"], r["dap_an_dung"]) for r in a], [(r["muc_kho"], r["dap_an_dung"]) for r in b])


# ---------------------------------------------------------------- b5_merge_native_review
class TestMergeNative(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "PBT-T1-0001")
        os.makedirs(os.path.join(self.d, "vong1"), exist_ok=True)

    def tearDown(self):
        self.tmp.cleanup()

    def j(self, name, obj):
        p = os.path.join(self.tmp.name, name)
        json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        return p

    def merge(self, a, b, c=None):
        args = ["PBT-T1-0001", "--so-de", self.root, "--a", self.j("a.json", a), "--b", self.j("b.json", b)]
        if c is not None:
            args += ["--c", self.j("c.json", c)]
        return run_script("b5_merge_native_review.py", args)

    def tang3(self):
        return json.load(open(os.path.join(self.d, "vong1", "tang3.json"), encoding="utf-8"))

    QD = lambda self, q, ma="B5", cau=8: {"ma_muc": ma, "cau": cau, "quyet_dinh": q, "ly_do": "lý do"}

    def test_hai_nguoi_cung_chap_nhan(self):
        rc, out = self.merge({"da_kiem": [8, 9], "quyet_dinh": [self.QD("chấp nhận")]},
                             {"da_kiem": [8, 10], "quyet_dinh": [self.QD("chấp nhận")]})
        self.assertEqual(rc, 0, out)
        t = self.tang3()
        self.assertEqual(t["da_kiem"], [8])                 # chỉ câu cả hai đã đọc
        self.assertEqual(t["quyet_dinh"][0]["quyet_dinh"], "chấp nhận")
        self.assertEqual(t["ky_duyet"]["ket_luan"], "đạt")
        self.assertIn("mô phỏng", t["ky_duyet"]["nguoi"])

    def test_hai_nguoi_cung_sua_thanh_loi_chan(self):
        rc, _ = self.merge({"da_kiem": [8], "quyet_dinh": [self.QD("sửa")]}, {"da_kiem": [8], "quyet_dinh": [self.QD("sửa")]})
        self.assertEqual(rc, 0)
        t = self.tang3()
        self.assertEqual([x["muc"] for x in t["loi"]], ["CHẶN"])
        self.assertEqual(t["ky_duyet"]["ket_luan"], "không đạt")

    def test_bat_dong_thi_dung_va_khong_ghi_tang3(self):
        rc, out = self.merge({"da_kiem": [8], "quyet_dinh": [self.QD("chấp nhận")]}, {"da_kiem": [8], "quyet_dinh": [self.QD("sửa")]})
        self.assertEqual(rc, 3, out)
        self.assertFalse(os.path.exists(os.path.join(self.d, "vong1", "tang3.json")))
        bd = json.load(open(os.path.join(self.d, "vong1", "nguoi-duyet-ao", "bat-dong.json"), encoding="utf-8"))
        self.assertEqual(bd[0]["cau"], 8)

    def test_nguoi_phan_xu_quyet_theo_da_so(self):
        a = {"da_kiem": [8], "quyet_dinh": [self.QD("chấp nhận")]}
        b = {"da_kiem": [8], "quyet_dinh": [self.QD("sửa")]}
        rc, _ = self.merge(a, b, {"quyet_dinh": [self.QD("chấp nhận")]})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang3()["quyet_dinh"][0]["quyet_dinh"], "chấp nhận")
        rc, _ = self.merge(a, b, {"quyet_dinh": [self.QD("sửa")]})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang3()["loi"][0]["muc"], "CHẶN")

    def test_loi_ca_hai_cung_neu_duoc_giu_muc_cao(self):
        la = {"ma_muc": "A5", "cau": 12, "muc": "CẢNH BÁO", "mo_ta": "nghi lỗi"}
        lb = {"ma_muc": "A5", "cau": 12, "muc": "CHẶN", "mo_ta": "sai ngữ pháp"}
        rc, _ = self.merge({"da_kiem": [12], "loi": [la]}, {"da_kiem": [12], "loi": [lb]})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang3()["loi"][0]["muc"], "CHẶN")

    def test_loi_chi_mot_nguoi_neu_phai_phan_xu_va_ghi_chu_bi_bo(self):
        chan = {"ma_muc": "F4", "cau": 20, "muc": "CHẶN", "mo_ta": "định kiến giới"}
        ghi = {"ma_muc": "E2", "cau": 21, "muc": "GHI CHÚ", "mo_ta": "bình thường"}
        rc, _ = self.merge({"da_kiem": [20, 21], "loi": [chan, ghi]}, {"da_kiem": [20, 21]})
        self.assertEqual(rc, 3)  # lỗi CHẶN chỉ một người nêu: cần phân xử; ghi chú một người thì bỏ qua
        rc, _ = self.merge({"da_kiem": [20, 21], "loi": [chan, ghi]}, {"da_kiem": [20, 21]},
                           {"xet_lai": [{"ma_muc": "F4", "cau": 20, "y_kien": "không đồng ý", "ly_do": "chưa đủ căn cứ"}]})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang3()["loi"], [])
        rc, _ = self.merge({"da_kiem": [20, 21], "loi": [chan, ghi]}, {"da_kiem": [20, 21]},
                           {"xet_lai": [{"ma_muc": "F4", "cau": 20, "y_kien": "đồng ý", "ly_do": "đúng"}]})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang3()["loi"][0]["ma_muc"], "F4")


# ---------------------------------------------------------------- b5_make_blind_copy
BLIND_DRAFT = """
# PBT-T1-0001: Bản nháp tổng

Ghi chú soạn: đáp án đúng nằm ở khung.

---
## Nhóm 1–2

**Câu lệnh:** 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.

### câu 1 (4점; khó; đáp án ③)

```
[VOICE | câu 1]
여자 : 이 신발은 얼마예요?
```
① 네　② 삼월이에요　③ 삼만 원이에요　④ 편해요

Nhiễu: ① A2; ② A2; ④ A6.

### câu 2 (3점; vừa; đáp án ④)

```
[HÌNH | câu 2 | loại A | tệp 2_1.png | 715x475 px]
Phần AI vẽ: cảnh
Đáp án đúng: ④ (khớp cột dap_an_dung)
Chiến lược nhiễu: J1
```

Ghi chú: ảnh khớp đáp án ④.

---

## Nhóm 3–3

**Câu lệnh:** 읽고 고르십시오.

### câu 3 (2점; dễ; đáp án ①)

본문입니다.

① 가　② 나　③ 다　④ 라

Nhiễu: ② B1.

<!-- BẮT ĐẦU TỰ SINH -->
## Kịch bản voice theo tệp (tự sinh)
[TỆP 1-01] đáp án ③
<!-- HẾT TỰ SINH -->
"""


class TestBlindCopy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "X")
        write(os.path.join(self.d, "de-nhap.md"), BLIND_DRAFT)

    def tearDown(self):
        self.tmp.cleanup()

    def blind(self, *extra):
        rc, out = run_script("b5_make_blind_copy.py", ["X", "--so-de", self.root] + list(extra))
        txt = open(os.path.join(self.d, "vong1", "ban-mu.md"), encoding="utf-8").read() if rc == 0 else ""
        return rc, out, txt

    def test_bo_dap_an_nhieu_va_ghi_chu(self):
        rc, out, t = self.blind()
        self.assertEqual(rc, 0, out)
        t = t.split("\n", 1)[1]                        # bỏ dòng tiêu đề của bản mù
        for bad in ("đáp án","Nhiễu", "Đáp án đúng", "Chiến lược", "Ghi chú", "tự sinh", "khó", "TỆP"):
            self.assertNotIn(bad, t)
        self.assertIn("### câu 1 (4점)", t)
        self.assertIn("[VOICE | câu 1]", t)          # giữ lời đọc
        self.assertIn("Phần AI vẽ: cảnh", t)           # giữ mô tả hình
        self.assertIn("③ 삼만 원이에요", t)             # giữ phương án

    def test_loc_theo_cau_giu_ca_nhom(self):
        rc, out, t = self.blind("--cau", "3")
        self.assertEqual(rc, 0, out)
        self.assertIn("### câu 3 (2점)", t)
        self.assertNotIn("### câu 1", t)


# ---------------------------------------------------------------- b5_merge_tang2
class TestMergeTang2(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "X")
        write_khung(os.path.join(self.d, "khung.tsv"),
                    [{"so_cau": "1", "dap_an_dung": "③"}, {"so_cau": "2", "dap_an_dung": "①"}])

    def tearDown(self):
        self.tmp.cleanup()

    def j(self, name, obj):
        p = os.path.join(self.tmp.name, name)
        json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        return p

    def merge(self, giai, giai2=None, doc=None):
        doc = doc or {"da_kiem": [1, 2], "loi": [], "quyet_dinh": []}
        args = ["X", "--so-de", self.root, "--doc", self.j("d.json", doc), "--giai", self.j("g.json", {"giai": giai})]
        if giai2 is not None:
            args += ["--giai2", self.j("g2.json", {"giai": giai2})]
        return run_script("b5_merge_tang2.py", args)

    def tang2(self):
        return json.load(open(os.path.join(self.d, "vong1", "tang2.json"), encoding="utf-8"))

    G = lambda self, n, c, **kw: dict({"cau": n, "chon": c, "chac_chan": "cao"}, **kw)

    def test_khop_het_khong_loi(self):
        rc, out = self.merge([self.G(1, 3), self.G(2, 1)])
        self.assertEqual(rc, 0, out)
        t = self.tang2()
        self.assertEqual(t["loi"], [])
        self.assertEqual(t["da_kiem"], [1, 2])

    def test_khop_nhung_nghi_ngo_thanh_canh_bao(self):
        rc, _ = self.merge([self.G(1, 3, chac_chan="thấp"), self.G(2, 1, co_dap_an_thu_hai=True)])
        self.assertEqual(rc, 0)
        self.assertEqual([(x["cau"], x["muc"]) for x in self.tang2()["loi"]], [(1, "CẢNH BÁO"), (2, "CẢNH BÁO")])

    def test_lech_la_chan_a3_khong_can_nguoi_giai_thu_hai(self):
        rc, out = self.merge([self.G(1, 2), self.G(2, 1)])
        self.assertEqual(rc, 0, out)
        t = self.tang2()
        self.assertEqual([(x["ma_muc"], x["cau"], x["muc"]) for x in t["loi"]], [("A3", 1, "CHẶN")])
        self.assertFalse(os.path.exists(os.path.join(self.d, "vong1", "can-giai-lai.json")))

    def test_giai2_bi_bo_qua(self):
        # tệp giai2 cũ không còn đổi kết quả: lệch vẫn là CHẶN dù giai2 khớp khai báo
        rc, out = self.merge([self.G(1, 2), self.G(2, 1)], [self.G(1, 3)])
        self.assertEqual(rc, 0, out)
        self.assertEqual([(x["ma_muc"], x["muc"]) for x in self.tang2()["loi"]], [("A3", "CHẶN")])

    def test_chap_nhan_ky_hieu_tron_va_chi_tinh_cau_ca_hai_kiem(self):
        rc, _ = self.merge([self.G(1, "③")], doc={"da_kiem": [1, 2], "loi": [], "quyet_dinh": []})
        self.assertEqual(rc, 0)
        self.assertEqual(self.tang2()["da_kiem"], [1])

    def test_viet_khong_can_bia_ket_qua_giai_mu_nhung_van_can_nguoi_doc(self):
        write_khung(os.path.join(self.d, "khung.tsv"), [
            {"so_cau": "1", "dap_an_dung": "③"},
            {"so_cau": "2", "dap_an_dung": "①"},
            {"so_cau": "51", "ky_nang": "Viết", "dap_an_dung": ""},
            {"so_cau": "52", "ky_nang": "Viết", "dap_an_dung": ""},
            {"so_cau": "53", "ky_nang": "Viết", "dap_an_dung": ""},
            {"so_cau": "54", "ky_nang": "Viết", "dap_an_dung": ""},
            {"so_cau": "55", "ky_nang": "Đọc", "dap_an_dung": ""},
        ])
        chan = {"ma_muc": "A8", "cau": 53, "muc": "CHẶN", "mo_ta": "số liệu sai", "sua": "sửa bảng"}
        rc, out = self.merge([self.G(1, 3), self.G(2, 1)],
                             doc={"da_kiem": [1, 51, 52, 53, 55], "loi": [chan], "quyet_dinh": []})
        self.assertEqual(rc, 0, out)
        # 54 chưa được đọc; 2 chưa được đọc dù có giải; 55 thiếu đáp án không được giả làm Viết.
        self.assertEqual(self.tang2()["da_kiem"], [1, 51, 52, 53])
        self.assertEqual(self.tang2()["loi"], [chan])


# ---------------------------------------------------------------- b5_check_extra
EXTRA_DRAFT = """
# PBT-T1-0001: Bản nháp tổng

---
## Nhóm 31–32

**Câu lệnh:** 무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.

### câu 31 (2점; vừa; đáp án ①)

```
[HÌNH | câu 31 | loại B | tệp 31_ve.png | 100x100 px]
Lớp chữ (code ghép):
  [1] "5월 16일 (토)" | vị trí: a
  [2] "5월 18일 (화)" | vị trí: b
```

① 가　② 나　③ 다　④ 라

Nhiễu: ② B1.

### câu 32 (2점; vừa; đáp án ②)

저는 열 월에 한국에 갑니다. 정치 이야기를 합니다. 삼십 개가 있습니다.

① 가가　② 나나　③ 다다　④ 라라

Nhiễu: ① B1.

---
## Nhóm 1–4

**Câu lệnh:** 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.

### câu 1 (4점; khó; đáp án ③)

```
[VOICE | câu 1]
여자 : 이거 3,000원이에요?
```
① 가가　② 나나　③ 다다　④ 라라

Nhiễu: ① A2.
"""


class TestCheckExtra(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, "PBT-T1-0001")
        write(os.path.join(self.d, "de-nhap.md"), EXTRA_DRAFT)
        write_khung(os.path.join(self.d, "khung.tsv"), [{"so_cau": "1", "dap_an_dung": "③"}, {"so_cau": "31", "dap_an_dung": "①"},
                                                         {"so_cau": "32", "dap_an_dung": "②"}])
        rc, out = run_script("b5_check_extra.py", ["PBT-T1-0001", "--so-de", self.root, "--json"])
        self.rc = rc
        self.items = json.loads(out)

    def tearDown(self):
        self.tmp.cleanup()

    def has(self, ma, cau, muc=None):
        return any(x["ma_muc"] == ma and x["cau"] == cau and (muc is None or x["muc"] == muc) for x in self.items)

    def test_ngay_thu_khong_nhat_quan_la_chan(self):
        # 5/16 là thứ Bảy thì 5/18 phải là Hai, không phải Ba
        self.assertTrue(self.has("A8", 31, "CHẶN"))
        self.assertEqual(self.rc, 1)

    def test_chu_de_cam_va_don_vi_dem(self):
        self.assertTrue(self.has("F1", 32, "CHẶN"))          # 정치
        self.assertTrue(self.has("B8", 32, "CẢNH BÁO"))      # 열 월 (thuần Hàn + 월), 삼십 개 (Hán Hàn + 개)
        self.assertEqual(sum(1 for x in self.items if x["ma_muc"] == "B8" and x["cau"] == 32), 2)

    def test_chu_so_trong_loi_doc(self):
        self.assertTrue(self.has("G3", 1, "CẢNH BÁO"))

    def test_kiem_cap_de_khong_chay_khi_khung_nho(self):
        self.assertFalse(any(x["ma_muc"] in ("D1", "D4", "G6", "C6") for x in self.items))


# ---------------------------------------------------------------- b5_round + file vai trò (dùng lại cho mọi đề)
class TestRound(unittest.TestCase):
    def setUp(self):
        import b5_round as RD
        self.RD = RD

    BASE = dict(MA_DE="PBT-T1-0001", THU_MUC_DU_AN="/x", LOAI_DE="TOPIK I (PBT)", TRINH_DO="cấp 1–2", DESIGN_GUIDE="g")

    def test_moi_file_vai_dien_het_bien(self):
        """Mỗi file vai phải điền được hết biến với bộ biến mà b5_round.py cung cấp: đổi tên biến ở một nơi mà quên nơi kia sẽ bị bắt."""
        riêng = dict(CAU_GIAI="1", CAU_DOC="1", CAU_DUYET="1", GHI_CHU_MU="m", KET_QUA_JSON="k", BAT_DONG="không có", CANH_BAO_MO="-")
        for f in ("02-giai-mu.md", "03-doc-noi-dung.md", "04-duyet-ban-ngu.md", "05-phan-xu.md"):
            out = self.RD.fill(self.RD.role_body(f), **self.BASE, **riêng)
            self.assertNotIn("{MA_DE}", out)

    def test_file_vai_khong_gan_de_cu_the(self):
        for f in sorted(os.listdir(self.RD.VAI)):
            t = open(os.path.join(self.RD.VAI, f), encoding="utf-8").read()
            self.assertNotRegex(t, r"PBT-T\d-\d{4}", f"{f} gắn với một mã đề cụ thể")

    def test_loai_de_theo_ma(self):
        self.assertIn("TOPIK I", self.RD.loai_de("PBT-T1-0007")["LOAI_DE"])
        self.assertIn("TOPIK II", self.RD.loai_de("PBT-T2-0001")["LOAI_DE"])
        with self.assertRaises(SystemExit):
            self.RD.loai_de("ABC")

    def test_bien_thieu_thi_dung(self):
        with self.assertRaises(SystemExit):
            self.RD.fill("xin chào {MA_DE} {KHONG_CO}", MA_DE="x")


# ---------------------------------------------------------------- xuất agent và chế độ tự chứa
class TestAgentsExport(unittest.TestCase):
    def test_vai_json_tro_dung_file_vai(self):
        v = json.load(open(os.path.join(ROOT, "skill", "agents", "vai.json"), encoding="utf-8"))["vai"]
        for x in v:
            self.assertTrue(os.path.exists(os.path.join(ROOT, x["file_vai"])), x["file_vai"])
            self.assertIn(x["bac"], ("nhe", "manh", "khac"))

    def test_xuat_claude_code_va_markdown_va_json(self):
        with tempfile.TemporaryDirectory() as t:
            rc, out = run_script("b5_export_agents.py", ["claude-code", "--out", t, "--model-map", "nhe=haiku"])
            self.assertEqual(rc, 0, out)
            gm = open(os.path.join(t, "evals-giai-mu.md"), encoding="utf-8").read()
            self.assertIn("model: haiku", gm)
            self.assertIn("tools: Read, Write\n", gm)
            rc, out = run_script("b5_export_agents.py", ["markdown", "--out", t + "/md"])
            self.assertEqual(rc, 0, out)
            self.assertFalse(open(os.path.join(t, "md", "evals-giai-mu.md"), encoding="utf-8").read().startswith("---"))
            rc, out = run_script("b5_export_agents.py", ["json", "--out", t + "/v.json"])
            self.assertEqual(len(json.load(open(t + "/v.json", encoding="utf-8"))["vai"]), 5)

    def test_model_map_sai_thi_dung(self):
        rc, _ = run_script("b5_export_agents.py", ["json", "--out", "/tmp/x.json", "--model-map", "xx=a"])
        self.assertNotEqual(rc, 0)

    def test_tu_chua_chay_lai_khong_dinh_trung(self):
        import b5_round as RD
        with tempfile.TemporaryDirectory() as t:
            luot = os.path.join(t, "vong1", "luot")
            os.makedirs(luot)
            write(os.path.join(t, "de-nhap.md"), "# x\n## Nhóm 1–1\nnội dung đề\n" + RD.BD + "\nNỘI DUNG TỰ SINH\n")
            write(os.path.join(t, "vong1", "ban-mu.md"), "bản mù\n")
            write(os.path.join(luot, "giai-mu.md"), "lời giao\n")
            write(os.path.join(luot, "doc.md"), "lời giao\n")
            RD.tu_chua(t, luot, True)
            RD.tu_chua(t, luot, True)
            g = open(os.path.join(luot, "giai-mu.md"), encoding="utf-8").read()
            self.assertEqual(g.count("Phụ lục"), 1)
            self.assertIn("bản mù", g)
            d = open(os.path.join(luot, "doc.md"), encoding="utf-8").read()
            self.assertIn("nội dung đề", d)
            self.assertNotIn("NỘI DUNG TỰ SINH", d)   # phần kịch bản tự sinh không đính vào



# ---------------------------------------------------------------- bước 7: audio và ảnh
class TestStep7(unittest.TestCase):
    def test_audio_doc_so_va_ten_ky_thi(self):
        import b7_make_audio as A
        self.assertEqual(A.sino(30), "삼십"); self.assertEqual(A.sino(11), "십일"); self.assertEqual(A.sino(1), "일")
        self.assertEqual(A.doc_duoc("정답은 1번입니다. TOPIK II"), "정답은 일 번입니다. 토픽 투")

    def test_audio_parse_kich_ban_tu_sinh(self):
        import b7_make_audio as A
        t = ("x\n" + A.BD + "\n```\n[TỆP 1-02 | rate -30% | nghỉ giữa lượt 1,5 s]\n(dẫn) 2번.\n(nghỉ 2,3 s)\n(nam) 안녕?\n(nữ) 네.\n(nghỉ chọn đáp án 24 s)\n```\n" + A.HD)
        f = A.parse(t)[0]
        self.assertEqual((f["name"], f["rate"]), ("1-02", "-30%"))
        kinds = [i[0] for i in f["items"]]
        self.assertEqual(kinds, ["noi", "nghi", "noi", "nghi", "noi", "nghi"])   # giữa nam và nữ có nghỉ giữa lượt; sau (nữ) là nghỉ chọn đáp án
        self.assertEqual(f["items"][0][2], "이 번.")
        self.assertAlmostEqual(f["items"][3][1], 1.5)

    def test_anh_chu_parse_va_dung_hinh(self):
        import b7_make_text_images as T
        t = ('[HÌNH | câu 40 | loại B | tệp 40_ve.png | 400x200 px]\nCấu trúc: x\nLớp chữ (code ghép):\n'
             '  [1] "영화표" | vị trí: trên cùng, giữa | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
             '  [2] "값 : 12,000원" | vị trí: dòng 1, căn trái | cỡ: thân | đậm: không | gạch chân: không\n```\n')
        b = T.parse(t)
        self.assertEqual((b[0]["cau"], b[0]["loai"], len(b[0]["layers"])), (40, "B", 2))
        with tempfile.TemporaryDirectory() as d:
            try:
                T.render(b[0], os.path.join(d, "a.png"))
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
            from PIL import Image
            self.assertEqual(Image.open(os.path.join(d, "a.png")).size, (400, 200))

    def test_anh_chu_loai_d_ve_du_moi_lop(self):
        """Hồi quy 2026-12-03: loại D từng bỏ qua lớp có vị trí 'dòng N', 'thân thư', 'thanh tiêu đề, giữa', 'góc dưới'."""
        import b7_make_text_images as T
        email = ('[HÌNH | câu 63 | loại D | tệp 63_e.png | 1090x515 px]\nCấu trúc: x\nLớp chữ (code ghép):\n'
                 '  [1] "이메일" | vị trí: thanh trên cùng, giữa | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
                 '  [2] "받는 사람 : 가" | vị trí: dưới thanh tiêu đề, dòng 1 | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                 '  [3] "보낸 사람 : 나" | vị trí: dòng 2 | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                 '  [4] "제목 : 책" | vị trí: dòng 3 | cỡ: nhỏ | đậm: có | gạch chân: không\n'
                 + "".join(f'  [{5 + i}] "본문 {i}" | vị trí: thân thư, dòng {i + 1} | cỡ: thân | đậm: không | gạch chân: không\n' for i in range(5))
                 + '  [10] "나" | vị trí: dưới cùng, căn phải | cỡ: nhỏ | đậm: không | gạch chân: không\n```\n')
        msg = ('[HÌNH | câu 63 | loại D | tệp 63_m.png | 1090x515 px]\nCấu trúc: x\nLớp chữ (code ghép):\n'
               '  [1] "수미" | vị trí: thanh tiêu đề, giữa | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
               '  [2] "안녕" | vị trí: bong bóng 1, căn trái | cỡ: thân | đậm: không | gạch chân: không\n'
               '  [3] "오후 4:10" | vị trí: góc dưới bên phải | cỡ: nhỏ | đậm: không | gạch chân: không\n```\n')
        with tempfile.TemporaryDirectory() as d:
            for t in (email, msg):
                b = T.parse(t)[0]
                try:
                    n = T.render(b, os.path.join(d, b["tep"]))
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
                self.assertEqual(n, len(b["layers"]))

    def test_doan_thu_dai_xuong_dong_khong_mat_chu_cuoi(self):
        import b7_make_text_images as T
        from PIL import ImageDraw
        from unittest.mock import patch
        paragraph = ("사진을 먼저 보내 주십시오. 크기를 비교할 수 있도록 자를 함께 놓으십시오. " * 12) + "마지막 표시 ㉡"
        block = dict(w=1654, h=945, loai="D", tep="long.png", layers=[
            dict(text="사진 안내", pos="trên", size="tiêu đề", bold=True, ul=False),
            dict(text=paragraph, pos="giữa", size="thân", bold=False, ul=False)])
        with tempfile.TemporaryDirectory() as d:
            original = ImageDraw.ImageDraw.text
            with patch.object(ImageDraw.ImageDraw, "text", autospec=True, side_effect=original) as painted:
                try:
                    self.assertEqual(T.render(block, os.path.join(d, "long.png")), 2)
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
            lines = [c for c in painted.call_args_list if c.kwargs.get("anchor") != "mm"]
            self.assertGreater(len(lines), 1)
            self.assertEqual(" ".join(c.args[2] for c in lines), paragraph)
            self.assertIn("㉡", lines[-1].args[2])
            for c in lines:
                draw, (x, y), text = c.args[:3]
                f = c.kwargs["font"]
                self.assertLessEqual(x + draw.textlength(text, font=f), block["w"] - 36)
                self.assertLess(y + f.size * 1.3, block["h"] - 18)

    def test_anh_ai_ke_thua_canh_va_nhan_vat(self):
        import b7_make_scene_images as S
        t = ('[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]\nPhần AI vẽ:\n  Cảnh: tiệm bánh\n  Nhân vật: cô gái\n  Chi tiết cần đo: nhìn điện thoại\n```\n'
             '```\n[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]\nPhần AI vẽ:\n  Cảnh chung: như tranh ①\n  Nhân vật: như tranh ①\n  Chi tiết cần đo: chỉ bánh mì\n```\n')
        b = S.parse(t)
        self.assertEqual((b[1]["canh"], b[1]["nv"], b[1]["ct"]), ("tiệm bánh", "cô gái", "chỉ bánh mì"))
        pr = S.prompt_of(b[1], S.style_block())
        self.assertTrue(pr.startswith("NO TEXT") and pr.rstrip().endswith("NO TEXT: no letters, numbers, Hangul, logos, labels or readable signs anywhere."))


class TestChartImages(unittest.TestCase):
    BLOCK = ("```\n[HÌNH | câu 3 | loại E | tệp 03_1.png | 400x300 px]\nLoại đồ thị: cột\nTiêu đề: 제목\nĐơn vị: %\nChuỗi: 가 | 나\nSố liệu:\n  a | 1 | 2\n  b | 3 | 4\nĐáp án đúng: ①\n```\n")

    def test_parse_va_ve_dung_kich_thuoc(self):
        import b7_make_chart_images as C
        b = C.parse(self.BLOCK)[0]
        self.assertEqual((b["loai"], b["chuoi"], b["rows"][1]), ("cột", ["가", "나"], ["b", "3", "4"]))
        with tempfile.TemporaryDirectory() as t:
            try:
                C.render(b, os.path.join(t, "a.png"))
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
            from PIL import Image
            self.assertEqual(Image.open(os.path.join(t, "a.png")).size, (400, 300))

    def test_tron_tong_phai_100_va_hang_thieu_so(self):
        import b7_make_chart_images as C
        pie = self.BLOCK.replace("loại đồ thị: cột", "").replace("Loại đồ thị: cột", "Loại đồ thị: tròn").replace("Chuỗi: 가 | 나\n", "").replace("  a | 1 | 2\n  b | 3 | 4", "  a | 60\n  b | 30")
        with self.assertRaises(C.DataError):
            C.validate(C.parse(pie)[0])                      # tổng 90 khác 100
        bad = self.BLOCK.replace("  b | 3 | 4", "  b | 3")
        with self.assertRaises(C.DataError):
            C.validate(C.parse(bad)[0])                      # hàng thiếu một giá trị

    def test_nhan_dai_khong_chong_nhau_hoac_bi_cat(self):
        import b7_make_chart_images as C
        import matplotlib.pyplot as plt
        from unittest.mock import patch
        labels = ["다른 사람에게 소리가 들리지 않게 하려고", "주변 소리를 피하려고", "외국어를 학습하려고", "기타"]
        block = dict(cau=53, tep="long.png", w=1654, h=945, loai="cột", tieu_de="사용 이유",
                     don_vi="%", ngang="사용 이유", doc="응답 비율", chuoi=["비율"],
                     rows=[[label, str(value)] for label, value in zip(labels, [45, 30, 15, 10])])
        with tempfile.TemporaryDirectory() as d:
            for kind in ("cột", "tròn"):
                block["loai"] = kind
                try:
                    with patch.object(plt, "close"):
                        C.render(block, os.path.join(d, kind + ".png"))
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
                fig = plt.gcf()
                fig.canvas.draw()
                texts = fig.axes[0].get_xticklabels() if kind == "cột" else fig.axes[0].texts
                boxes = [t.get_window_extent(fig.canvas.get_renderer()) for t in texts]
                for box in boxes:
                    self.assertGreaterEqual(box.x0, 0)
                    self.assertLessEqual(box.x1, block["w"])
                    self.assertGreaterEqual(box.y0, 0)
                self.assertFalse(any(a.overlaps(b) for i, a in enumerate(boxes) for b in boxes[i + 1:]))
                if kind == "cột":
                    self.assertEqual(["".join(t.get_text().split()) for t in texts], ["".join(x.split()) for x in labels])
                    self.assertTrue(any("(%)" in t.get_text() for t in fig.axes[0].texts))
                plt.close(fig)

    def test_kiem_khuon_E_trong_b4(self):
        import b4_gen_scripts as G
        blocks, loi = G.check_hinh([("x", "```\n[HÌNH | câu 3 | loại E | tệp 03_1.png | 400x300 px]\nLoại đồ thị: cột\n```\n")])
        self.assertTrue(any("Số liệu" in x for x in loi))


class TestBuildPdf(unittest.TestCase):
    DRAFT = ("## Nhóm 1–2\n\n**Câu lệnh:** 다음을 듣고 고르십시오.\n\n<보기>\n가 : 우산이에요?\n나 : ____\n❶ 네　② 아니요　③ 몰라요　④ 좋아요\n\n"
             "### câu 1 (4점; khó; đáp án ③)\n\n```\n[VOICE | câu 1]\n여자 : 얼마예요?\n```\n① 가　② 나　③ 다　④ 라\n\nNhiễu: ① A2.\n\n"
             "### câu 2 (3점; vừa; đáp án ①)\n\n① 가　② 나　③ 다　④ 라\n\nNhiễu: ② A1.\n\n---\n\n"
             "## Nhóm 59–60\n\n**Câu lệnh:** 읽고 답하십시오.\n\n**Đoạn văn (dùng chung):**\n\n저는 ( ㉠ ) 갑니다.\n\n### câu 59 (2점; vừa; đáp án ②)\n\n**Câu lệnh:** 문장을 고르십시오.\n\n> 그 이유는 비가 왔기 때문입니다.\n\n① ㉠　② ㉡　③ ㉢　④ ㉣\n\nNhiễu: ① x.\n")

    def test_parse_nhom_boki_doan_van_va_bo_nhieu(self):
        import b8_build_pdf as B
        g = B.parse(self.DRAFT)
        self.assertEqual([(x["a"], x["b"]) for x in g], [(1, 2), (59, 59 + 1)])
        self.assertEqual(g[0]["boki"][0], "가 : 우산이에요?")
        self.assertEqual(g[0]["items"][0]["dap_an"], "③")
        self.assertEqual(g[0]["items"][0]["voice"], ["여자 : 얼마예요?"])
        self.assertEqual([m for m, _ in g[0]["items"][1]["opts"]], ["①", "②", "③", "④"])
        self.assertEqual(g[1]["passage"], ["저는 ( ㉠ ) 갑니다."])         # đoạn văn sau dòng trống vẫn được giữ
        self.assertEqual(g[1]["items"][0]["stem"], ["> 그 이유는 비가 왔기 때문입니다."])
        self.assertFalse(any("Nhiễu" in s for x in g for c in x["items"] for s in c["stem"]))

    def test_esc_giu_gach_chan_va_thoat_boki(self):
        import b8_build_pdf as B
        self.assertEqual(B.esc("맞지 <u>않는</u> <보기> & x"), "맞지 <u>않는</u> &lt;보기&gt; &amp; x")

    def test_nhan_cau_hoi_khong_lot_vao_de_in(self):
        import b8_build_pdf as B
        draft = self.DRAFT.replace("**Câu lệnh:** 문장을 고르십시오.", "**Câu hỏi:** 문장을 고르십시오.")
        item = B.parse(draft)[1]["items"][0]
        self.assertEqual(item["lenh"], "문장을 고르십시오.")
        self.assertEqual(item["stem"], ["> 그 이유는 비가 왔기 때문입니다."])

    def test_font_giu_glyph_nhan_co_dinh_khong_co_trong_de(self):
        import b8_build_pdf as B
        from fontTools.ttLib import TTFont
        import io
        try:
            data, _ = B.font_bytes(False, "한")
        except SystemExit:
            self.skipTest("thiếu font Noto Sans CJK")
        cmap = TTFont(io.BytesIO(data)).getBestCmap()
        for char in "Ý채점기준×":
            self.assertIn(ord(char), cmap)
            self.assertNotEqual(cmap[ord(char)], ".notdef")

    def test_hinh_khong_fence_duoc_in_va_khong_lo_ghi_chu(self):
        import b8_build_pdf as B
        draft = ("## Nhóm 40–42\n### câu 40 (3점; dễ; đáp án ①)\n"
                 "[HÌNH | câu 40 | loại C | tệp 40_1.png | 1654x811 px]\n"
                 "Lớp chữ:\n  [1] \"점심 배달\" | vị trí: giữa | cỡ: thân\n\n"
                 "안내를 읽으십시오.\n① 가 ② 나 ③ 다 ④ 라\n"
                 "Nhiễu: ② I1.\n### câu 41 (3점; dễ; đáp án ②)\n다음 안내입니다.\n")
        first, second = B.parse(draft)[0]["items"]
        self.assertEqual([x["tep"] for x in first["imgs"]], ["40_1.png"])
        self.assertEqual(first["stem"], ["안내를 읽으십시오."])
        self.assertEqual(first["opts"], [("①", "가"), ("②", "나"), ("③", "다"), ("④", "라")])
        self.assertEqual(second["stem"], ["다음 안내입니다."])

    def test_doan_chung_thieu_nhan_van_duoc_giu_lai(self):
        import b8_build_pdf as B
        draft = self.DRAFT.replace("**Đoạn văn (dùng chung):**\n\n", "")
        group = B.parse(draft)[1]
        self.assertEqual(group["passage"], ["저는 ( ㉠ ) 갑니다."])
        self.assertFalse(any("저는" in line for line in group["skipped"]))

    def test_hinh_cuoi_nhom_duoc_gan_theo_so_cau_khai_bao(self):
        import b8_build_pdf as B
        draft = "## Nhóm 15–16\n### câu 15 (4점; dễ; đáp án ①)\n### câu 16 (4점; dễ; đáp án ②)\n"
        for question in (15, 16):
            for option in range(1, 5):
                draft += f"```\n[HÌNH | câu {question} | loại A | tệp {question}_{option}.png | 715x475 px]\n```\n"
        items = B.parse(draft)[0]["items"]
        self.assertEqual([im["tep"] for im in items[0]["imgs"]], [f"15_{n}.png" for n in range(1, 5)])
        self.assertEqual([im["tep"] for im in items[1]["imgs"]], [f"16_{n}.png" for n in range(1, 5)])

    def test_tranh_chi_in_luoi_hinh_khong_in_nhan_giu_cho(self):
        import b8_build_pdf as B
        draft = "## Nhóm 15–16\n### câu 15 (4점; dễ; đáp án ①)\n"
        draft += "① [tranh ①]　② [tranh ②]　③ [tranh ③]　④ [tranh ④]\n"
        for n in range(1, 5):
            draft += f"```\n[HÌNH | câu 15 | loại A | tệp 15_{n}.png | 715x475 px]\nCảnh: phòng học.\n```\n"
        draft += "### câu 16 (4점; dễ; đáp án ②)\n① 가　② 나　③ 다　④ 라\n"
        first, second = B.parse(draft)[0]["items"]
        self.assertEqual(len(first["imgs"]), 4)
        self.assertEqual(first["opts"], [])
        self.assertEqual(second["opts"], [("①", "가"), ("②", "나"), ("③", "다"), ("④", "라")])

    def test_bon_do_thi_khong_lo_nhan_giu_cho_nhung_bang_doc_van_co_dap_an_chu(self):
        import b8_build_pdf as B
        draft = "# PHẦN NGHE\n## Nhóm 3\n### câu 3 (2점; dễ; đáp án ①)\n"
        draft += "① (đồ thị ①)　② (đồ thị ②)　③ (đồ thị ③)　④ (đồ thị ④)\n"
        for n in range(1, 5):
            draft += f"```\n[HÌNH | câu 3 | loại E | tệp 3_{n}.png | 715x477 px]\n```\n"
        draft += "# PHẦN ĐỌC\n## Nhóm 64\n### câu 64 (2점; dễ; đáp án ②)\n"
        draft += "```\n[HÌNH | câu 64 | loại E | tệp 64.png | 1090x650 px]\n```\n① 가　② 나　③ 다　④ 라\n"
        groups = B.parse(draft, "T2")
        self.assertEqual(len(groups[0]["items"][0]["imgs"]), 4)
        self.assertEqual(groups[0]["items"][0]["opts"], [])
        self.assertEqual(groups[1]["items"][0]["opts"], [("①", "가"), ("②", "나"), ("③", "다"), ("④", "라")])


class TestExportOutput(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.tmp.name, "exams")
        self.out = os.path.join(self.tmp.name, "ouput")
        d = os.path.join(self.root, "PBT-T1-0009")
        write(os.path.join(d, "de-nhap.md"), "```\n[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]\n```\n<!-- BẮT ĐẦU TỰ SINH -->\n```\n[TỆP 1-00 | rate -30% | tệp mở đầu]\n(dẫn) x\n```\n")
        for sub, name in (("pdf", "de-thi.pdf"), ("pdf", "dap-an.pdf"), ("pdf", "script-nghe.pdf"), ("images", "15_1.png"), ("audio", "1-00.mp3")):
            write(os.path.join(d, sub, name), "x")
        os.makedirs(os.path.join(d, "images", "_raw"))
        self.d = d

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self):
        return run_script("b10_export_output.py", ["PBT-T1-0009", "--so-de", self.root, "--ouput", self.out])

    def test_xuat_dung_cau_truc_va_lam_sach_tep_cu(self):
        os.makedirs(os.path.join(self.out, "PBT-T1-0009", "voice"))
        write(os.path.join(self.out, "PBT-T1-0009", "voice", "cu.mp3"), "cu")
        rc, o = self.run_it()
        self.assertEqual(rc, 0, o)
        base = os.path.join(self.out, "PBT-T1-0009")
        self.assertEqual(sorted(os.listdir(base)), ["anh", "dap-an.pdf", "de-thi.pdf", "script-nghe.pdf", "voice"])
        self.assertEqual(os.listdir(os.path.join(base, "voice")), ["1-00.mp3"])          # tệp cũ bị dọn
        self.assertEqual(os.listdir(os.path.join(base, "anh")), ["15_1.png"])             # không chép _raw

    def test_thieu_media_thi_dung_va_noi_thieu_gi(self):
        os.remove(os.path.join(self.d, "audio", "1-00.mp3"))
        rc, o = self.run_it()
        self.assertNotEqual(rc, 0)
        self.assertIn("thiếu audio/1-00.mp3", o)
        self.assertFalse(os.path.exists(os.path.join(self.out, "PBT-T1-0009")))


class TestLessonTitle(unittest.TestCase):
    def test_tieu_de_theo_quy_tac(self):
        import b10_lesson_title as T
        with tempfile.TemporaryDirectory() as t:
            from reportlab.pdfgen import canvas
            os.makedirs(os.path.join(t, "PBT-T1-0012", "pdf"))
            try:
                c = canvas.Canvas(os.path.join(t, "PBT-T1-0012", "pdf", "de-thi.pdf"))
                c.setFont("Helvetica", 14); c.drawString(100, 700, "Test Exam Title"); c.save()
            except Exception:
                self.skipTest("không dựng được PDF thử")
            self.assertEqual(T.title_of("PBT-T1-0012", t), "[PBT-T1-0012] Đề tham khảo số 12 - Test Exam Title")   # TOPIK I không hậu tố
            with self.assertRaises(SystemExit):
                T.title_of("ABC", t)


class TestBuildDeck(unittest.TestCase):
    def test_the_viet_giu_noi_dung_hinh_khong_fence_va_don_vi_khong_lo_dap_an(self):
        import b10_build_deck as D
        body51 = ('[HÌNH | câu 51 | loại D | tệp 51.png | 100x100 px]\nLớp chữ:\n'
                  '  [1] "안내 ㉠(   ) ㉡(   )" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không\n')
        body53 = ('[HÌNH | câu 53 | loại E | tệp 53.png | 100x100 px]\nLoại đồ thị: cột\nTiêu đề: 이용 비율\n'
                  'Đơn vị: %\nChuỗi: 비율\nSố liệu:\n  아침 | 40\n  저녁 | 60\n')
        outputs = []
        for fenced in (False, True):
            fence = (lambda s: "```\n" + s + "```\n") if fenced else (lambda s: s)
            raw = '# PHẦN VIẾT\n## Nhóm 51\n### câu 51 (10점)\n' + fence(body51)
            raw += 'Đáp án mẫu:\n답안을 이곳에 씁니다.\n## Nhóm 53\n### câu 53 (30점)\n' + fence(body53)
            raw += 'Đáp án mẫu:\n비밀 정답입니다.\n# PHẦN ĐỌC\n'
            first, chart = D.hinh_thanh_chu(raw, 51), D.hinh_thanh_chu(raw, 53)
            self.assertIn('안내 ㉠(   ) ㉡(   )', first)
            self.assertIn('단위: %', chart)
            self.assertIn('아침 | 40', chart)
            self.assertIn('저녁 | 60', chart)
            self.assertNotIn('답안', first + chart)
            self.assertNotIn('정답', first + chart)
            outputs.append((first, chart))
        self.assertEqual(outputs[0], outputs[1])

    def test_audio_cau_sau_dung_doan_nghe_trong_cau_dau_cap(self):
        import b10_build_deck as D
        draft = ("## Nhóm 25–26\n### câu 25 (3점; dễ; đáp án ①)\n"
                 "```\n[VOICE | câu 25]\n여자 : 학교에서 알려 드립니다.\n```\n"
                 "### câu 26 (4점; dễ; đáp án ②)\n")
        group = D.B.parse(draft)[0]
        self.assertEqual(D.listening_source(group, group["items"][1]), (25, ["여자 : 학교에서 알려 드립니다."]))
        group["items"][1]["voice"] = ["남자 : 별도 내용입니다."]
        self.assertEqual(D.listening_source(group, group["items"][1]), (26, ["남자 : 별도 내용입니다."]))

    def test_thong_bao_63_64_chia_se_anh_khi_khong_co_nhan_phu(self):
        import b10_build_deck as D
        draft = ("## Nhóm 63–64\n### câu 63 (2점; dễ; đáp án ①)\n"
                 "```\n[HÌNH | câu 63 | loại D | tệp 63_message.png | 1090x515 px]\n```\n"
                 "### câu 64 (3점; dễ; đáp án ②)\n")
        groups = D.B.parse(draft)
        own = {c["n"]: c["imgs"] for g in groups for c in g["items"]}
        shared = D.shared_picture_sources(groups, {}, "T1")
        self.assertEqual(own[shared[64]][0]["tep"], "63_message.png")
        self.assertEqual(D.shared_picture_sources([{"a": 40, "b": 42}], {}, "T1"), {})
        self.assertEqual(D.shared_picture_sources(groups, {64: 60}, "T1")[64], 60)

    def test_lines_of_gom_cau_lenh_boki_doan_van(self):
        import b10_build_deck as D
        g = dict(a=59, b=60, lenh="읽고 답하십시오.", boki=[], passage=["저는 ( ㉠ ) 갑니다."])
        c = dict(n=59, lenh="<u>맞지 않는</u> 것", stem=["> 문장"], opts=[], imgs=[], voice=[])
        q = D.lines_of(g, c)
        self.assertIn("※ [59~60] 읽고 답하십시오.", q)
        self.assertIn("저는 ( ㉠ ) 갑니다.", q)
        self.assertIn("59. 맞지 않는 것", q)          # thẻ <u> bị bỏ
        self.assertNotIn("<u>", q)

    def test_boki_bo_dong_phuong_an_mau(self):
        import b10_build_deck as D
        g = dict(a=1, b=4, lenh="고르십시오.", boki=["가 : 우산이에요?", "나 : ____", "❶ 네, 우산이에요.  ② 네, 우산이 많아요.  ③ 아니요  ④ 아니요, 작아요."], passage=[])
        c = dict(n=1, lenh="", stem=[], opts=[], imgs=[], voice=[])
        q = D.lines_of(g, c)
        self.assertIn("가 : 우산이에요?", q)
        self.assertIn("나 : ____", q)
        self.assertNotIn("❶", q)                      # phương án mẫu là đáp án, không đưa vào câu hỏi
        self.assertNotIn("우산이 많아요", q)

    def test_ten_bo_the_chen_nghe_doc_sau_so_de(self):
        import re
        spec = open(os.path.join(ROOT, "skill", "scripts", "b10_build_deck.py"), encoding="utf-8").read()
        title = "[PBT-T1-0001] Đề tham khảo số 1 - 한국어능력시험 TOPIK I"
        m = re.match(r"^(\[.+?\] Đề tham khảo số \d+) - (.+)$", title)
        self.assertEqual(f"{m.group(1)} - Nghe - {m.group(2)}", "[PBT-T1-0001] Đề tham khảo số 1 - Nghe - 한국어능력시험 TOPIK I")
        self.assertIn("bo-the-{key}.json", spec)

    def test_boki_cung_dong_khong_lo_phuong_an_mau_vao_the(self):
        import b10_build_deck as D
        draft = ("## Nhóm 31–33\n**Câu lệnh:** 고르십시오.\n"
                 "<보기> 동생은 아홉 살입니다. 저는 열 살입니다.\n"
                 "❶ 나이 ② 날씨 ③ 음식 ④ 운동\n\n"
                 "### câu 31 (2점; dễ; đáp án ③)\n책은 만 원입니다.\n"
                 "① 나라 ② 이름 ③ 값 ④ 집\n")
        group = D.B.parse(draft)[0]
        item = group["items"][0]
        question = D.lines_of(group, item)
        self.assertIn("동생은 아홉 살입니다", question)
        self.assertIn("책은 만 원입니다", question)
        self.assertNotIn("❶", question)
        self.assertNotIn("② 날씨", question)
        self.assertEqual(item["opts"], [("①", "나라"), ("②", "이름"), ("③", "값"), ("④", "집")])

    def test_tieu_de_bai_hoc_bat_buoc_dung_cau_truc(self):
        import re
        spec = open(os.path.join(ROOT, "skill", "miwiz", "automation", "tests", "lesson-pdf-create.spec.ts"), encoding="utf-8").read()
        self.assertIn("TITLE_RE", spec)
        self.assertIn("Đề tham khảo số", spec)
        self.assertIn("DECK_JSON", spec)


class TestU1Miwiz(unittest.TestCase):
    def test_u1_gop_ket_qua_va_so_anh_theo_noi_dung(self):
        import json, b9_check_media as M
        from PIL import Image
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "exams", "X"); out = os.path.join(M.ROOT, "ouput", "PBT-T1-ZZZZ")
            self.addCleanup(lambda: shutil.rmtree(out, ignore_errors=True))
            os.makedirs(os.path.join(d, "vong2", "miwiz-anh", "nghe")); os.makedirs(os.path.join(out, "anh"))
            a, b = Image.new("L", (64, 64), 0), Image.new("L", (64, 64), 255)
            for i in range(32): a.putpixel((i, i), 255); b.putpixel((i, i), 0)       # hai ảnh khác nhau rõ
            a.save(os.path.join(out, "anh", "a.png")); b.save(os.path.join(out, "anh", "b.png"))
            json.dump({"cards": [{"cau": 15, "type": 8, "answers": [{"image": "anh/a.png"}, {"image": "anh/b.png"}]}]}, open(os.path.join(out, "bo-the-nghe.json"), "w"))
            a.save(os.path.join(d, "vong2", "miwiz-anh", "nghe", "15_1.bin"), "PNG")
            a.save(os.path.join(d, "vong2", "miwiz-anh", "nghe", "15_2.bin"), "PNG")   # ảnh 2 trên Miwiz lại là ảnh a: sai thứ tự
            json.dump({"rows": [{"ma": "U1", "muc": "GHI CHÚ", "mo_ta": "ok"}]}, open(os.path.join(d, "vong2", "u1-bai.json"), "w"))
            rep = M.Rep()
            M.check_u1(d, rep, "PBT-T1-ZZZZ")
            muc = [(r[1]) for r in rep.rows]
            self.assertIn("CHẶN", muc)                              # ảnh 2 không khớp ảnh gốc
            self.assertTrue(any("ok" == r[2] for r in rep.rows))   # kết quả spec được gộp

    def test_chua_co_ket_qua_u1_thi_canh_bao(self):
        import b9_check_media as M
        with tempfile.TemporaryDirectory() as t:
            rep = M.Rep(); M.check_u1(t, rep, "PBT-T1-ZZZZ")
            self.assertEqual(rep.rows[0][1], "CẢNH BÁO")


if __name__ == "__main__":
    unittest.main()

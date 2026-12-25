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
    def test_source_order_and_duplicate_ids_are_not_hidden_by_question_map(self):
        import b5_check_structure as S
        source = '## Nhóm 55–56\n### câu 55 (2점)\n## Nhóm 79–81\n### câu 79 (2점)\n### câu 56 (2점)\n### câu 79 (2점)\n'
        errors = S.layout_errors(source)
        self.assertTrue(any('câu 56:' in e and 'sai thứ tự câu' in e for e in errors))
        self.assertTrue(any('câu 56:' in e and 'nằm ngoài nhóm 79–81' in e for e in errors))
        self.assertTrue(any('câu 79:' in e and 'trùng số câu' in e for e in errors))
        self.assertEqual(S.layout_errors('## Nhóm 55–56\n### câu 55 (2점)\n### câu 56 (2점)\n'), [])
        self.assertEqual(S.layout_errors(source, (55, 55)), [])

    def test_question_outside_group_blocks_structure_and_has_hard_eval_code(self):
        import b5_run_evals as E
        tmp, root = self.make('① 가족 ② 시간 ③ 이름 ④ 나이')
        with tmp:
            path = os.path.join(root, 'PBT-T1-0001', 'de-nhap.md')
            write(path, open(path, encoding='utf-8').read().replace('## Nhóm 31–33', '## Nhóm 34–35'))
            rc, out = run_script('b5_check_structure.py', ['PBT-T1-0001', '--so-de', root, '--cau', '31'])
            self.assertNotEqual(rc, 0, out)
            self.assertIn('nằm ngoài nhóm 34–35', out)
            self.assertEqual(E.classify('câu 31: nằm ngoài nhóm 34–35; sửa thứ tự câu'), 'I1')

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

    def test_reading_insertion_bogi_is_not_a_listening_example(self):
        reading = ("\n## Nhóm 93–95\n\n**Câu lệnh:** 주어진 문장이 들어갈 곳을 고르십시오.\n"
                   "### câu 93 (2점; vừa; đáp án ④)\n<보기>\n이 두 줄은 다르다.\n"
                   "본문 (㉠) 문장 (㉡) 문장 (㉢) 문장 (㉣).\n"
                   "① ㉠ ② ㉡ ③ ㉢ ④ ㉣\n### câu 94\n다음 문장\n")
        groups, errors = self.m.parse_nghe(NGHE + reading)
        self.assertEqual(errors, [])
        files = {n: body for n, _, body in self.m.build_files("T1", groups)}
        self.assertEqual(set(files), set(self.files))
        self.assertIn("정답은 1번입니다", "\n".join(files["1-01"]))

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
        body = ["(dẫn) 안녕하세요", "(nghỉ 4 s)", "(nam) 가나다", "(nhạc 10 s)"]
        # rate 0%: thời gian nói = số chữ × hằng số; quãng nghỉ và nhạc cộng nguyên
        phut = g.uoc_thoi_luong([("1-01", "[TỆP 1-01 | rate +0%]", body)])
        self.assertAlmostEqual(phut, (g.SEC_PER_CHAR_T1_RATE0 * (5 + 3) + 4 + 10) / 60, places=6)
        # rate -30%: chỉ thời gian nói bị chia cho 0,7; nghỉ và nhạc không đổi (chuẩn âm thanh mới 2026-12-23)
        phut = g.uoc_thoi_luong([("1-01", "[TỆP 1-01 | rate -30%]", body)])
        self.assertAlmostEqual(phut, (g.SEC_PER_CHAR_T1_RATE0 * (5 + 3) / 0.7 + 4 + 10) / 60, places=6)

    def test_chuan_am_thanh_moi_chi_ap_tu_de_moi(self):
        import b4_gen_scripts as g
        self.assertFalse(g.chuan_moi("PBT-T1-0087"))
        self.assertTrue(g.chuan_moi("PBT-T1-0088"))
        self.assertFalse(g.chuan_moi("PBT-T2-0088"))
        self.assertTrue(g.chuan_moi("PBT-T2-0089"))
        self.assertFalse(g.chuan_moi("ABC"))
        self.assertEqual(g.RATE_MOI, {"T1": "+0%", "T2": "+0%"})
        self.assertEqual((g.rate_t1(5), g.rate_t1(5, True)), ("+0%", "+0%"))
        # nghỉ chọn đáp án: cũ 24/25/45 và 13/15/17; mới 19/22/40 và 11/10
        self.assertEqual([g.nghi_cuoi("T1", n) for n in (1, 17, 30)], [24, 25, 45])
        self.assertEqual([g.nghi_cuoi("T1", n, True) for n in (1, 16, 17, 29, 30)], [19, 19, 22, 22, 40])
        self.assertEqual([g.nghi_cuoi("T2", n) for n in (5, 14, 15)], [13, 15, 17])
        self.assertEqual([g.nghi_cuoi("T2", n, True) for n in (1, 20, 21, 50)], [11, 11, 10, 10])

    def test_build_files_chuan_moi_dat_rate_va_nghi(self):
        import b4_gen_scripts as g
        groups = [dict(a=1, b=1, lenh="x", gioi_thieu="", boki=None, dap_boki=None, voices={1: (1, [("nam", "가"), ("nu", "나")])})]
        cu = {n: (h, b) for n, h, b in g.build_files("T1", groups)}
        moi = {n: (h, b) for n, h, b in g.build_files("T1", groups, True)}
        self.assertIn("rate +0%", cu["1-01"][0])
        self.assertIn("rate +0%", moi["1-01"][0])
        self.assertIn("(nghỉ chọn đáp án 24 s)", cu["1-01"][1])
        self.assertIn("(nghỉ chọn đáp án 19 s)", moi["1-01"][1])
        self.assertIn("rate +0%", moi["1-00"][0])           # tệp mở đầu giữ nguyên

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

    def test_paired_question_inherits_first_questions_shared_media_hash(self):
        for kind in ("VOICE", "HÌNH"):
            raw = ("## Nhóm 29–30\n### câu 29 (3점; đáp án ①)\n"
                   "```\n[" + kind + " | câu 29]\nSHARED_OLD\n```\n① 가 ② 나 ③ 다 ④ 라\n"
                   "### câu 30 (4점; đáp án ②)\n① 가 ② 나 ③ 다 ④ 라\n")
            before = self.m.hash_cau(raw)
            after = self.m.hash_cau(raw.replace("SHARED_OLD", "SHARED_NEW"))
            self.assertNotEqual(before[29], after[29])
            self.assertNotEqual(before[30], after[30])
            own_answer_changed = self.m.hash_cau(raw.replace("đáp án ①", "đáp án ④"))
            self.assertEqual(before[30], own_answer_changed[30])
            separate = raw + "```\n[" + kind + " | câu 30]\nOWN_MEDIA\n```\n"
            self.assertEqual(self.m.hash_cau(separate)[30], self.m.hash_cau(separate.replace("SHARED_OLD", "SHARED_NEW"))[30])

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

    def test_other_question_failure_does_not_erase_completed_native_review(self):
        self.put(2, {"da_kiem": [31, 32], "loi": [
            {"ma_muc": "A2", "cau": 31, "muc": "CHẶN", "mo_ta": "hai đáp án", "sua": "sửa"}]})
        self.put(3, {"da_kiem": [31, 32], "loi": []})
        rc, out = self.run_evals()
        self.assertEqual(rc, 1, out)
        with open(os.path.join(self.vd, "trang-thai.json"), encoding="utf-8") as source:
            state = json.load(source)
        self.assertTrue(state["cau"]["32"]["pass"]["3"])
        self.assertFalse(state["cau"]["31"]["pass"]["3"])
        self.assertIn("CHƯA ĐẠT EVALS VÒNG 1", self.report())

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

    def test_nghe_t1_khong_day_quota_kho_len_dau_bai(self):
        import random
        import b2_build_frame as g
        for seed in range(100):
            rows = g.add_random_tier("1", g.rows_for("1"), random.Random(seed))
            self.assertEqual(g.check_random("1", rows), [])
            nghe = [r for r in rows if r[1] == "Nghe"]
            self.assertTrue(all(r[8] == "dễ" for r in nghe[:4]))
            self.assertTrue(all(r[8] in ("dễ", "vừa") for r in nghe[4:14]))
            self.assertLess(sum(r[8] == "khó" for r in nghe), 10)
            nghe[0][8] = "khó"
            self.assertTrue(g.check_random("1", rows))

    def test_keep_from_giu_nguyen_nhan_cu(self):
        import random
        import b2_build_frame as g
        rows = g.add_random_tier("1", g.rows_for("1"), random.Random(1))
        rows[0][8] = "khó"
        keep = {r[0]: (r[8], r[10]) for r in rows}
        rebuilt = g.add_random_tier("1", g.rows_for("1"), random.Random(2), keep)
        self.assertEqual([(r[8], r[10]) for r in rebuilt],
                         [(r[8], r[10]) for r in rows])
        self.assertEqual(g.check_random("1", rebuilt, keep_existing=True), [])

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
                if r["nhom_chung"]:   # nhóm chung một văn bản: TOPIK I lấy mức trung bình của nhóm, làm tròn xuống (từ 2026-12-18)
                    ds = [rk[x["muc_kho"]] for x in rows if x["nhom_chung"] == r["nhom_chung"]]
                    muc = ["dễ", "vừa", "khó"][sum(ds) // len(ds)]
                self.assertTrue(v.startswith(tien_to[muc]), (r["so_cau"], muc, v))
        # mọi câu trong cùng nhóm chung có cùng mục tiêu độ dài
        for g in {r["nhom_chung"] for r in rows if r["nhom_chung"]}:
            self.assertEqual(len({r["do_dai_muc_tieu"] for r in rows if r["nhom_chung"] == g}), 1, g)
        # còn các nhóm có bậc độ dài: Nghe 5–6, 11–14, 15–16; Đọc 31–48, 57–60. Nghe 17–30 (2026-12-24) và Đọc 49–56, 61–70 (2026-12-23) đã bỏ bậc
        self.assertGreater(dem, 10)

    def test_nhom_bang_49_70_cung_co_muc_tieu(self):
        rows = {int(r["so_cau"]): r for r in self.build()}
        # 59–60 vẫn có bậc độ dài; các nhóm đoạn dài có chỗ trống ㉠ (49–56, 61–62, 65–70) KHÔNG còn từ 2026-12-23
        # (độ dài bám bảng trung bình 8 kỳ thật ở design-guide/pbt/topik1-doc-doan.md, máy kiểm D11)
        self.assertTrue(rows[59]["do_dai_muc_tieu"])
        for n in (49, 61, 69):
            self.assertEqual(rows[n]["do_dai_muc_tieu"], "", n)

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

    def test_same_code_multiple_warnings_do_not_lose_repair_or_reasons(self):
        repair = dict(self.QD("sửa"), ly_do="đoạn văn dùng mẫu vượt cấp")
        accept = dict(self.QD("chấp nhận"), ly_do="câu lệnh chuẩn phải giữ")
        for decisions in ([repair, accept], [accept, repair]):
            with self.subTest(decisions=decisions):
                review = {"da_kiem": [8], "quyet_dinh": decisions}
                rc, out = self.merge(review, review)
                self.assertEqual(rc, 0, out)
                report = self.tang3()
                self.assertEqual(len(report["loi"]), 1)
                self.assertEqual(report["loi"][0]["muc"], "CHẶN")
                self.assertIn(repair["ly_do"], report["loi"][0]["mo_ta"])
                self.assertIn(accept["ly_do"], report["loi"][0]["mo_ta"])
                self.assertFalse(report["quyet_dinh"])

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

    def merge_mot_nguoi(self, a, cau):
        chia = self.j("chia.json", {"chia": True, "A": cau, "B": [], "mot_nguoi": True})
        args = ["PBT-T1-0001", "--so-de", self.root, "--a", self.j("a.json", a), "--chia", chia]
        return run_script("b5_merge_native_review.py", args)

    def test_mot_nguoi_duyet_loi_chan_vao_phieu_sua_khong_can_phan_xu(self):
        chan = {"ma_muc": "F4", "cau": 20, "muc": "CHẶN", "mo_ta": "định kiến giới"}
        ghi = {"ma_muc": "E2", "cau": 21, "muc": "GHI CHÚ", "mo_ta": "bình thường"}
        rc, out = self.merge_mot_nguoi({"da_kiem": [20, 21], "loi": [chan, ghi]}, [20, 21])
        self.assertEqual(rc, 0, out)  # trước đây (hai người) lỗi một người nêu phải chờ phân xử, mã thoát 3
        report = self.tang3()
        self.assertEqual([x["ma_muc"] for x in report["loi"]], ["F4"])
        self.assertEqual(report["loi"][0]["muc"], "CHẶN")
        self.assertEqual(report["da_kiem"], [20, 21])

    def test_mot_nguoi_duyet_quyet_dinh_cua_nguoi_do_la_quyet_dinh_cuoi(self):
        accept = {"da_kiem": [8], "quyet_dinh": [self.QD("chấp nhận")]}
        rc, out = self.merge_mot_nguoi(accept, [8])
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.tang3()["quyet_dinh"][0]["quyet_dinh"], "chấp nhận")
        repair = {"da_kiem": [8], "quyet_dinh": [self.QD("sửa")]}
        rc, out = self.merge_mot_nguoi(repair, [8])
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.tang3()["loi"][0]["muc"], "CHẶN")

    def test_mot_nguoi_duyet_cau_chua_doc_duoc_bao(self):
        rc, out = self.merge_mot_nguoi({"da_kiem": [8]}, [8, 9])
        self.assertEqual(rc, 0, out)
        self.assertIn("chưa đọc: 9", out)
        self.assertEqual(self.tang3()["da_kiem"], [8])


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

    def test_explanations_never_reach_blind_solver(self):
        for label in ("Giải thích:", "**Giải thích:**", "  Giải thích:"):
            write(os.path.join(self.d, "de-nhap.md"), BLIND_DRAFT.replace(
                "Nhiễu: ① A2;", label + " SECRET_CORRECT_ANSWER\n\nNhiễu: ① A2;"))
            rc, out, t = self.blind()
            self.assertEqual(rc, 0, out)
            self.assertNotIn("SECRET_CORRECT_ANSWER", t)
            self.assertIn("③ 삼만 원이에요", t)

    def test_pdf_excludes_explanations_from_question_text(self):
        from b8_build_pdf import parse
        raw = BLIND_DRAFT.replace("Nhiễu: ① A2;", "Giải thích: SECRET_CORRECT_ANSWER\n\n**Giải thích:** SECRET_BOLD\nNhiễu: ① A2;")
        groups = parse(raw)
        rendered = json.dumps(groups, ensure_ascii=False)
        self.assertNotIn("SECRET_CORRECT_ANSWER", rendered)
        self.assertNotIn("SECRET_BOLD", rendered)
        self.assertIn("삼만 원이에요", rendered)

    def test_compromised_blind_evidence_invalidated_without_erasing_native_pass(self):
        from b5_round import invalidate_blind_review
        vd = os.path.join(self.d, "vong1")
        state = {"cau": {"1": {"hash": "unchanged", "pass": {"1": True, "2": True, "3": True}}}, "loi": {}}
        write(os.path.join(vd, "trang-thai.json"), json.dumps(state))
        write(os.path.join(vd, "ban-mu.md"), "LEAKED_EXPLANATION")
        audit = invalidate_blind_review(vd)
        with open(os.path.join(vd, "trang-thai.json")) as f:
            updated = json.load(f)
        self.assertEqual(updated["cau"]["1"]["pass"], {"1": True, "2": False, "3": True})
        with open(os.path.join(audit, "previous-state.json")) as f:
            self.assertEqual(json.load(f), state)
        with open(os.path.join(audit, "ban-mu.md")) as f:
            self.assertEqual(f.read(), "LEAKED_EXPLANATION")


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

    def test_explicit_regom_reloads_corrected_reviewer_results(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            folder = os.path.join(temp, "PBT-T1-0001", "vong1", "luot")
            os.makedirs(folder)
            write(os.path.join(folder, "trang-thai-luot.json"), json.dumps({"tang2": True, "tang3": True, "cbm": True}))
            for name in ("giai.json", "doc.json", "a.json", "b.json"):
                write(os.path.join(folder, name), '{}')
            args = SimpleNamespace(root=temp, ma_de="PBT-T1-0001", thu_muc=ROOT, lai_gom=True, noi_tuyen=False)
            with patch.object(self.RD, "run", return_value=(0, "merged")) as run, \
                 patch.object(self.RD, "open_warnings", return_value=[]), \
                 patch.object(self.RD, "load_state", return_value={"loi": {}}), \
                 patch.object(self.RD, "tu_chua"), \
                 patch.object(self.RD, "conclusion", return_value="CHƯA ĐẠT"), \
                 patch.object(self.RD, "phieu_sua", return_value=([], [])), \
                 patch.object(self.RD, "da_chap_nhan", return_value=[]):
                self.RD.gom(args)
            invoked = [call.args[0] for call in run.call_args_list]
            self.assertIn("b5_merge_tang2.py", invoked)
            self.assertIn("b5_merge_native_review.py", invoked)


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
    def test_abbreviated_ad_and_notice_layers_render_every_original_line(self):
        import b7_make_text_images as T
        from unittest.mock import patch
        for kind in ("B", "C"):
            source = ('[HÌNH | câu 59 | loại ' + kind + ' | tệp notice.png | 1654x945 px]\n'
                      'Phần AI vẽ: Không có.\nLớp chữ:\n'
                      '  [trên] 제품 안내\n  [giữa] 첫째 줄입니다.\n'
                      '  [giữa] 둘째 줄입니다.\n  [dưới] 마지막 줄도 그대로 남깁니다.\n```\n')
            block = T.parse(source)[0]
            expected = ["제품 안내", "첫째 줄입니다.", "둘째 줄입니다.", "마지막 줄도 그대로 남깁니다."]
            self.assertEqual([x["text"] for x in block["layers"]], expected)
            with tempfile.TemporaryDirectory() as directory:
                try:
                    from PIL import ImageDraw
                    original = ImageDraw.ImageDraw.text
                    seen = []
                    def capture(draw, xy, text, *args, **kwargs):
                        seen.append(text)
                        return original(draw, xy, text, *args, **kwargs)
                    with patch.object(ImageDraw.ImageDraw, "text", capture):
                        self.assertEqual(T.render(block, os.path.join(directory, "notice.png")), 4)
                    self.assertEqual(seen, expected)
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")

    def test_writing_blank_spaces_survive_wrapping_as_a_single_field(self):
        import b7_make_text_images as T
        from PIL import Image, ImageDraw
        blank = "㉠(" + " " * 28 + ")"
        text = "그래서 " + blank + ". 답변 부탁드립니다."
        draw = ImageDraw.Draw(Image.new("RGB", (1000, 500), "white"))
        try:
            f = T.font(42, False)
        except SystemExit:
            self.skipTest("thiếu font Noto Sans CJK")
        lines = T.wrap(draw, text, f, 500)
        self.assertIn(blank, "\n".join(lines))
        self.assertEqual(" ".join(lines), text)
        self.assertTrue(all(draw.textlength(line, font=f) <= 500 for line in lines))

    def test_ad_background_removes_outer_rule_without_cropping_illustration(self):
        import b7_make_scene_images as S
        from PIL import Image, ImageDraw
        original = Image.new("RGB", (1536, 1024), "white")
        draw = ImageDraw.Draw(original)
        draw.rectangle((12, 12, 1523, 1011), outline="black", width=4)
        draw.rectangle((600, 800, 900, 990), fill="red")
        actual = S.ad_background(original, 1654, 886)
        self.assertEqual(actual.size, (1654, 886))
        self.assertEqual(actual.crop((0, 0, 1654, 400)).getextrema(), ((255, 255),) * 3)
        colors = actual.crop((0, 600, 1654, 886)).getcolors(1654 * 286)
        self.assertTrue(any(color == (255, 0, 0) and count > 1000 for count, color in colors))

    def test_transparent_ad_is_composited_on_white(self):
        import b7_make_scene_images as S
        from PIL import Image, ImageDraw
        source = Image.new("RGBA", (1536, 1024), (0, 0, 0, 0))
        ImageDraw.Draw(source).rectangle((600, 800, 900, 990), fill=(255, 0, 0, 255))
        actual = S.ad_background(source, 1654, 886)
        self.assertEqual(actual.crop((0, 0, 1654, 400)).getextrema(), ((255, 255),) * 3)
        self.assertEqual(actual.mode, "RGB")

    def test_object_only_ad_overrides_generic_people_style(self):
        import b7_make_scene_images as S
        source = ('[HÌNH | câu 61 | loại B | tệp 61_ad.png | 1654x886 px]\nPhần AI vẽ:\n'
                  '  Cảnh: Quần gấp gọn trên nền trắng; không vẽ thắt lưng.\n'
                  '  Nhân vật: Không có.\n'
                  '  Chi tiết cần đo: Không dùng hình để lộ đáp án.\n```\n')
        block = S.parse(source)[0]
        prompt = S.prompt_of(block, S.style_block())
        self.assertIn("no human figures anywhere", prompt)
        self.assertIn("Required subject and setting: Quần gấp gọn", prompt)
        self.assertIn("không vẽ thắt lưng", prompt)
        block["nv"] = ""
        self.assertIn("no human figures anywhere", S.prompt_of(block, S.style_block()))
        block["nv"] = "Hai người đứng cạnh cửa."
        self.assertNotIn("CHARACTER OVERRIDE", S.prompt_of(block, S.style_block()))

    def test_fully_blank_notice_never_gets_unrequested_ai_illustration(self):
        import b7_make_scene_images as S
        import b7_make_text_images as T
        source = ('[HÌNH | câu 63 | loại B | tệp 63_notice.png | 1654x945 px]\nPhần AI vẽ:\n'
                  '  Cảnh: Tờ thông báo giấy trên nền trơn, mặt giấy trống.\n'
                  '  Chi tiết cần đo: Không có tranh gợi đáp án.\n'
                  '  Vùng để trống cho chữ: toàn bộ.\nLớp chữ:\n'
                  '  [1] "안내" | vị trí: trên | cỡ: tiêu đề | đậm: có | gạch chân: không\n```\n')
        self.assertEqual(S.parse(source), [])
        block = T.parse(source)[0]
        self.assertFalse(block["ai"])
        with tempfile.TemporaryDirectory() as d:
            try:
                self.assertEqual(T.render(block, os.path.join(d, "63.png")), 1)
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")

    def test_multiline_ad_preserves_illustration_and_keeps_text_inside_rows(self):
        import b7_make_text_images as T
        from PIL import Image, ImageDraw
        from unittest.mock import patch
        source = ('[HÌNH | câu 59 | loại B | tệp 59_1.png | 1654x886 px]\nPhần AI vẽ:\n'
                  '[1] "긴 머리를 예쁘게!" | vị trí: trên | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
                  '[2] "가볍고 부드러워요.\\n머리에 자국이 남지 않아요." | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không\n```\n')
        block = T.parse(source)[0]
        with tempfile.TemporaryDirectory() as directory:
            background = os.path.join(directory, "background.png")
            output = os.path.join(directory, "ad.png")
            im = Image.new("RGB", (1654, 886), "white")
            ImageDraw.Draw(im).rectangle((600, 650, 1000, 850), fill="red")
            im.save(background)
            with self.assertRaisesRegex(ValueError, "thiếu nền"):
                T.render(block, output)
            original = ImageDraw.ImageDraw.text
            with patch.object(ImageDraw.ImageDraw, "text", autospec=True, side_effect=original) as painted:
                try:
                    self.assertEqual(T.render(block, output, background=background), 2)
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
            with Image.open(output) as actual:
                self.assertEqual(actual.getpixel((800, 750)), (255, 0, 0))
            self.assertEqual([c.args[2] for c in painted.call_args_list if "\n" not in c.args[2]],
                             ["긴 머리를 예쁘게!", "가볍고 부드러워요.", "머리에 자국이 남지 않아요."])
            for call in painted.call_args_list:
                if "font" not in call.kwargs:
                    continue
                draw, xy, text = call.args[:3]
                box = draw.multiline_textbbox(xy, text, font=call.kwargs["font"], anchor="lm")
                self.assertLess(box[3], 886 * 2 / 3)

    def test_scene_parser_includes_requested_ad_background_and_its_blank_region(self):
        import b7_make_scene_images as S
        source = ('[HÌNH | câu 59 | loại B | tệp 59_1.png | 1654x886 px]\nPhần AI vẽ:\n'
                  'Cảnh: Vòng vải buộc mái tóc.\nChi tiết cần đo: Vòng vải, không phải nhẫn.\n'
                  'Vùng để trống cho chữ: Hai phần ba phía trên.\n```\n'
                  '[HÌNH | câu 60 | loại B | tệp 60_1.png | 1654x886 px]\nPhần AI vẽ: Không có.\n```\n')
        blocks = S.parse(source)
        self.assertEqual(len(blocks), 1)
        self.assertEqual((blocks[0]["loai"], blocks[0]["tep"]), ("B", "59_1.png"))
        prompt = S.prompt_of(blocks[0], S.style_block())
        self.assertIn("Hai phần ba phía trên.", prompt)
        self.assertIn("lower third", prompt)
        self.assertIn("Vòng vải, không phải nhẫn.", prompt)

    def test_pocket_action_keeps_the_named_subpart_visible(self):
        import b7_make_scene_images as S
        block = dict(canh="Áo mưa trên ghế.", nv="Hai người.",
                     ct="Nữ giữ hai mép túi rách của áo mưa; nam dán băng dính.", loai="A")
        prompt = S.prompt_of(block, S.style_block())
        self.assertIn(block["ct"], prompt)
        self.assertIn("sewn outline", prompt)
        self.assertIn("surrounding garment intact", prompt)

    def test_email_escaped_line_break_and_top_left_fields_render_in_their_regions(self):
        import b7_make_text_images as T
        from PIL import ImageDraw
        from unittest.mock import patch
        source = ('[HÌNH | câu 51 | loại D | tệp 51_email.png | 1654x945 px]\n'
                  '[1] "제목: 문의" | vị trí: trên, trái | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
                  '[2] "받는 사람: 담당자" | vị trí: trên, trái | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                  '[3] "담당자님께\\n안녕하세요?" | vị trí: giữa, trái | cỡ: thân | đậm: không | gạch chân: không\n```\n')
        block = T.parse(source)[0]
        with tempfile.TemporaryDirectory() as directory:
            original = ImageDraw.ImageDraw.text
            with patch.object(ImageDraw.ImageDraw, "text", autospec=True, side_effect=original) as painted:
                try:
                    self.assertEqual(T.render(block, os.path.join(directory, "email.png")), 3)
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
        calls = painted.call_args_list
        self.assertEqual([c.args[2] for c in calls], ["제목: 문의", "받는 사람: 담당자", "담당자님께", "안녕하세요?"])
        self.assertEqual(calls[0].kwargs.get("anchor"), "mm")
        self.assertLess(calls[0].args[1][1], calls[1].args[1][1])
        self.assertLess(calls[2].args[1][1], calls[3].args[1][1])

    def test_multiline_email_fields_do_not_overlap_subject_or_body(self):
        import b7_make_text_images as T
        from PIL import ImageDraw
        from unittest.mock import patch
        source = ('[HÌNH | câu 51 | loại D | tệp 51_email.png | 1654x945 px]\n'
                  '[1] "전자 우편" | vị trí: trên, trái | cỡ: tiêu đề | đậm: có | gạch chân: không\n'
                  '[2] "보낸 사람: 운영진\\n받는 사람: 회원" | vị trí: trên, trái | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                  '[3] "제목: 대본 의견" | vị trí: trên, trái | cỡ: thân | đậm: có | gạch chân: không\n'
                  '[4] "안녕하세요?" | vị trí: giữa, trái | cỡ: thân | đậm: không | gạch chân: không\n```\n')
        with tempfile.TemporaryDirectory() as directory:
            original = ImageDraw.ImageDraw.text
            with patch.object(ImageDraw.ImageDraw, "text", autospec=True, side_effect=original) as painted:
                try:
                    T.render(T.parse(source)[0], os.path.join(directory, "email.png"))
                except SystemExit:
                    self.skipTest("thiếu font Noto Sans CJK")
        calls = [c for c in painted.call_args_list if c.kwargs.get("anchor") != "mm"]
        self.assertEqual([c.args[2] for c in calls],
                         ["보낸 사람: 운영진", "받는 사람: 회원", "제목: 대본 의견", "안녕하세요?"])
        for previous, following in zip(calls, calls[1:]):
            self.assertGreaterEqual(following.args[1][1],
                                    previous.args[1][1] + previous.kwargs["font"].size + 6)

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

    def test_long_notice_wraps_without_losing_the_last_sentence(self):
        import b7_make_text_images as T
        from PIL import Image, ImageDraw
        from unittest.mock import patch
        paragraph = ("이번 금요일 모임은 작은 방에서 진행합니다. " * 8) + "참가비는 없습니다."
        block = dict(w=1654, h=945, loai="B", tep="63.png", layers=[
            dict(text="장소 변경 안내", pos="trên", size="tiêu đề", bold=True, ul=False),
            dict(text=paragraph, pos="giữa", size="thân", bold=False, ul=False)])
        original, rendered = ImageDraw.ImageDraw.text, []
        def capture(draw, xy, text, *args, **kwargs):
            rendered.append(text)
            return original(draw, xy, text, *args, **kwargs)
        with tempfile.TemporaryDirectory() as d:
            bg = os.path.join(d, "background.png")
            Image.new("RGB", (1654, 945), "white").save(bg)
            try:
                with patch.object(ImageDraw.ImageDraw, "text", capture):
                    self.assertEqual(T.render(block, os.path.join(d, "63.png"), background=bg), 2)
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
        multiline = next(t for t in rendered if "참가비는 없습니다." in t and "\n" in t)
        self.assertEqual("".join(multiline.split()), "".join(paragraph.split()))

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

    def test_anh_ai_mo_ta_cung_dong_khong_bi_bo_qua(self):
        import b7_make_scene_images as S
        description = "Chổi treo trên móc cạnh cửa, cán hướng trên."
        block = "[HÌNH | câu 2 | loại A | tệp 2_1.png | 715x477 px]\n"
        parsed = S.parse(block + "Phần AI vẽ: " + description + "\n```\n")[0]
        self.assertEqual(parsed["ct"], description)
        self.assertIn(description, S.prompt_of(parsed, S.style_block()))
        with self.assertRaises(ValueError):
            S.parse(block + "Phần AI vẽ:\n```\n")

    def test_numbered_picture_actions_reach_prompt_without_cross_option_leak(self):
        import b7_make_scene_images as S
        actions = ("nữ mở hộp", "nam đóng cửa", "nữ cất sách", "nam kéo ghế")
        for labels in ("①②③④", "1234"):
            text = ""
            for i, (label, action) in enumerate(zip(labels, actions), 1):
                text += (f"[HÌNH | câu 2 | loại A | tệp 2_{i}.png | 715x475 px]\n"
                         "Phần AI vẽ:\nCảnh chung: "
                         + ("phòng khách; nữ áo xanh, nam áo nâu." if i == 1 else "như tranh ①.")
                         + f"\nTranh {label}: {action}\n```\n")
            blocks = S.parse(text)
            self.assertEqual(len(blocks), 4)
            for block, action in zip(blocks, actions):
                prompt = S.prompt_of(block, S.style_block())
                self.assertEqual(block["ct"], action)
                self.assertIn("nữ áo xanh, nam áo nâu", prompt)
                self.assertIn(action, prompt)
                for other in set(actions) - {action}:
                    self.assertNotIn(other, prompt)

    def test_korean_same_people_reference_keeps_clothes_and_local_action(self):
        import b7_make_scene_images as S
        text = ("[HÌNH | câu 2 | loại A | tệp 2_1.png | 715x477 px]\n"
                "Cảnh chung: 교실\nNhân vật: 초록 셔츠의 여자와 베이지 셔츠의 남자.\n"
                "Chi tiết cần đo: 칠판 위를 닦는다.\n```\n"
                "[HÌNH | câu 2 | loại A | tệp 2_2.png | 715x477 px]\n"
                "Cảnh chung: như tranh ①.\nNhân vật: 같은 두 사람, 같은 옷.\n"
                "Chi tiết cần đo: 창문을 닦는다.\n```\n")
        second = S.parse(text)[1]
        prompt = S.prompt_of(second, S.style_block())
        self.assertIn("초록 셔츠의 여자와 베이지 셔츠의 남자", prompt)
        self.assertIn("창문을 닦는다", prompt)
        self.assertNotIn("칠판 위를 닦는다", prompt)

    def test_inline_shared_scene_preserves_object_colours_not_answer_positions(self):
        import b7_make_scene_images as S
        text = ("[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]\n"
                "Phần AI vẽ: Cảnh chung: phòng có ghế gỗ\nNhân vật: nữ áo xanh\n"
                "Chi tiết cần đo: khăn trắng trên mặt ghế; hộp vuông nâu dưới ghế.\n```\n"
                "[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]\n"
                "Phần AI vẽ: Cảnh chung: như tranh ①\n"
                "Chi tiết cần đo: hộp trên ghế; khăn dưới ghế\n```\n")
        second = S.parse(text)[1]
        self.assertEqual(second["canh"], "phòng có ghế gỗ")
        self.assertEqual(second["shared_appearance"], "khăn trắng; hộp vuông nâu")
        prompt = S.prompt_of(second, S.style_block())
        self.assertIn("hộp trên ghế; khăn dưới ghế", prompt)
        self.assertNotIn("khăn trắng trên mặt ghế", prompt)

    def test_vietnamese_same_people_reference_resolves_without_copying_answer(self):
        import b7_make_scene_images as S
        first = ("[HÌNH | câu 2 | loại A | tệp 2_1.png | 715x477 px]\n"
                 "Cảnh: quầy bánh\nNhân vật: nam áo trắng tạp dề nâu; nữ áo vàng.\n"
                 "Chi tiết cần đo: bánh lớn vào túi; bánh nhỏ trên giấy.\n```\n")
        for reference in ("Cùng người và quần áo như tranh ①.", "Cùng nhân vật như tranh 1."):
            second = ("[HÌNH | câu 2 | loại A | tệp 2_2.png | 715x477 px]\n"
                      "Cảnh chung: như tranh ①.\nNhân vật: " + reference + "\n"
                      "Chi tiết cần đo: hai bánh trên đĩa.\n```\n")
            block = S.parse(first + second)[1]
            prompt = S.prompt_of(block, S.style_block())
            self.assertIn("nam áo trắng tạp dề nâu; nữ áo vàng", prompt)
            self.assertIn("hai bánh trên đĩa", prompt)
            self.assertNotIn("bánh lớn vào túi", prompt)
        explicit = second.replace(reference, "Nữ áo đỏ; nam áo xanh.")
        self.assertEqual(S.parse(first + explicit)[1]["nv"], "Nữ áo đỏ; nam áo xanh.")

    def test_shared_inventory_keeps_count_and_bread_type_without_positions(self):
        import b7_make_scene_images as S
        for original, expected in (
                ("Trên kệ chỉ có đúng ba đồ chơi gỗ: ô tô tầng trên, thuyền tầng giữa, tàu hỏa dài tầng dưới.", "ba đồ chơi gỗ: ô tô; thuyền; tàu hỏa dài"),
                ("Nam đặt một ổ bánh lớn vào túi; một ổ bánh nhỏ nằm riêng trên giấy.", "ổ bánh lớn; ổ bánh nhỏ")):
            text = ("[HÌNH | câu 1 | loại A | tệp 1_1.png | 715x477 px]\n"
                    "Cảnh: cửa hàng\nNhân vật: nữ áo xanh\nChi tiết cần đo: " + original + "\n```\n"
                    "[HÌNH | câu 1 | loại A | tệp 1_2.png | 715x477 px]\n"
                    "Chi tiết cần đo: các đồ vật vào hộp; kệ trống.\n```\n")
            second = S.parse(text)[1]
            self.assertEqual(second["shared_inventory"], expected)
            prompt = S.prompt_of(second, S.style_block())
            self.assertIn("các đồ vật vào hộp; kệ trống", prompt)
            self.assertNotIn(original, prompt)
            if expected.startswith("ba đồ chơi"):
                changed_count = text.replace("các đồ vật vào hộp; kệ trống", "Chỉ có hai đồ chơi trên kệ.")
                self.assertEqual(S.parse(changed_count)[1]["shared_inventory"], "")

    def test_shared_prop_shape_and_single_cloth_survive_changed_actions(self):
        import b7_make_scene_images as S
        mirror = ("[HÌNH | câu 1 | loại A | tệp 1_1.png | 715x477 px]\n"
                  "Cảnh chung: phòng có bàn\nNhân vật: nữ áo xanh\n"
                  "Chi tiết cần đo: gương hình bầu dục có chân đế dựng trên bàn; hộp bên trái.\n```\n"
                  "[HÌNH | câu 1 | loại A | tệp 1_4.png | 715x477 px]\n"
                  "Chi tiết cần đo: gương có chân đế trên sàn; hộp trên bàn.\n```\n")
        prompt = S.prompt_of(S.parse(mirror)[1], S.style_block())
        self.assertIn("gương hình bầu dục", prompt)
        self.assertIn("gương có chân đế trên sàn", prompt)
        self.assertNotIn("hộp bên trái", prompt)
        cloth = mirror.replace("phòng có bàn", "phòng có sàn gỗ; một tấm vải trải sàn màu xanh sẫm.")
        cloth = cloth.replace("gương hình bầu dục có chân đế dựng trên bàn; hộp bên trái.", "vải gấp phẳng trên ghế.")
        cloth = cloth.replace("gương có chân đế trên sàn; hộp trên bàn.", "hai người đặt cuộn vải trên ghế.")
        prompt = S.prompt_of(S.parse(cloth)[1], S.style_block())
        self.assertIn("exactly one tấm vải", prompt)
        self.assertIn("navy blue", prompt)
        self.assertIn("Do not add a second copy", prompt)
        self.assertNotIn("vải gấp phẳng", prompt)

    def test_map_positions_use_adjacent_wall_without_inheriting_other_options(self):
        import b7_make_scene_images as S
        actions = (
            "nữ treo bản đồ mở toàn bộ ở phía trên bảng.",
            "nữ treo bản đồ trên tường bên phải bảng, nửa dưới gấp lên.",
            "nữ treo bản đồ mở toàn bộ bên trái bảng.",
            "nữ đặt bản đồ trên bảng, che một phần mặt bảng.")
        text = ""
        for i, action in enumerate(actions, 1):
            text += (f"[HÌNH | câu 2 | loại A | tệp 2_{i}.png | 715x477 px]\n"
                     + ("Cảnh: lớp học có bảng đen.\nNhân vật: nữ áo xanh, nam áo trắng.\n" if i == 1 else "Cảnh chung: như tranh ①.\n")
                     + "Chi tiết cần đo: " + action + "\n```\n")
        prompts = [S.prompt_of(b, S.style_block()) for b in S.parse(text)]
        for i, position in enumerate(("ABOVE", "RIGHT", "LEFT")):
            self.assertIn(position, prompts[i])
            self.assertIn("exposed wall", prompts[i])
            self.assertIn(actions[i], prompts[i])
            for other in {"ABOVE", "RIGHT", "LEFT"} - {position}:
                self.assertNotIn(other, prompts[i])
        self.assertIn("nửa dưới gấp lên", prompts[1])
        self.assertNotIn("SPATIAL REQUIREMENT", prompts[3])

    def test_shared_scene_survives_local_scene_without_inheriting_first_action(self):
        import b7_make_scene_images as S
        text = ("[HÌNH | câu 1 | loại A | tệp 1_1.png | 715x477 px]\n"
                "Cảnh chung: tường bên trái; nam áo xanh, nữ áo vàng.\n"
                "Cảnh: hai người đứng hai đầu tấm gỗ.\n"
                "Chi tiết cần đo: cùng nâng gỗ\n```\n"
                "[HÌNH | câu 1 | loại A | tệp 1_2.png | 715x477 px]\n"
                "Cảnh chung: như tranh ①, bàn ở bên phải.\n"
                "Cảnh: nam đứng cách xa.\n"
                "Chi tiết cần đo: nữ nâng một mình\n```\n")
        first, second = S.parse(text)
        for block in (first, second):
            prompt = S.prompt_of(block, S.style_block())
            self.assertIn("tường bên trái", prompt)
            self.assertIn("nam áo xanh, nữ áo vàng", prompt)
        self.assertIn("hai người đứng hai đầu", first["canh"])
        self.assertNotIn("hai người đứng hai đầu", second["canh"])
        self.assertIn("bàn ở bên phải", second["canh"])
        self.assertIn("nam đứng cách xa", second["canh"])


class TestChartImages(unittest.TestCase):
    BLOCK = ("```\n[HÌNH | câu 3 | loại E | tệp 03_1.png | 400x300 px]\nLoại đồ thị: cột\nTiêu đề: 제목\nĐơn vị: %\nChuỗi: 가 | 나\nSố liệu:\n  a | 1 | 2\n  b | 3 | 4\nĐáp án đúng: ①\n```\n")

    def test_long_table_title_remains_complete_inside_canvas(self):
        import b7_make_chart_images as C
        from PIL import Image, ImageDraw
        from unittest.mock import patch
        title = "마을 행사 참여 조사 (성인 백 명이 각자 가장 관심 있는 활동 한 가지를 선택한 결과)"
        block = dict(cau=64, tep="table.png", w=900, h=600, loai="bảng",
                     tieu_de=title, don_vi="명", ngang="", doc="", layers=[],
                     chuoi=["참여자"], rows=[["활동 가", "40"], ["활동 나", "60"]])
        original, rendered = ImageDraw.ImageDraw.text, []
        def capture(draw, xy, text, *args, **kwargs):
            rendered.append((text, draw.textbbox(xy, text, font=kwargs.get("font"))))
            return original(draw, xy, text, *args, **kwargs)
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "table.png")
            try:
                with patch.object(ImageDraw.ImageDraw, "text", capture):
                    C.render(block, out)
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
            self.assertEqual(Image.open(out).size, (900, 600))
        self.assertEqual("".join(title.split()),
                         "".join("".join(text.split()) for text, _ in rendered))
        self.assertGreater(len(rendered), 1)
        for _, (left, top, right, bottom) in rendered:
            self.assertGreaterEqual(left, 0)
            self.assertGreaterEqual(top, 0)
            self.assertLessEqual(right, block["w"])
            self.assertLessEqual(bottom, block["h"])

    def test_explicit_axis_scale_is_not_visible_text(self):
        import b7_make_chart_images as C
        self.assertEqual(C.axis_scale("대여 수 (0–30, bước 6)"),
                         ("대여 수", (0, 30, 6)))
        self.assertEqual(C.axis_scale("응답 비율 (%)"), ("응답 비율 (%)", None))
        with self.assertRaises(ValueError):
            C.axis_scale("대여 수 (0–30, bước 0)")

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

    def test_pie_keeps_survey_and_cause_layers_outside_plot(self):
        import b7_make_chart_images as C
        from PIL import Image, ImageDraw
        from unittest.mock import patch
        source = ('[HÌNH | câu 53 | loại E | tệp 53.png | 1654x945 px]\n'
                  'Loại đồ thị: tròn\nTiêu đề: 참여 목적\nĐơn vị: %\nSố liệu:\n'
                  '  선물 제작 | 42\n  취미 개발 | 28\n  교류 | 18\n  취업 준비 | 12\nLớp chữ:\n'
                  '  [1] "참여자 500명 대상 조사" | vị trí: trên giữa | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                  '  [2] "선물 제작 목적이 가장 많은 이유" | vị trí: dưới trái | cỡ: thân | đậm: có | gạch chân: không\n'
                  '  [3] "받는 사람의 취향에 맞게 만들 수 있음 → 만족도를 높일 수 있음" | vị trí: dưới trái | cỡ: thân | đậm: không | gạch chân: không\n```\n')
        block = C.parse(source)[0]
        self.assertEqual(len(block["rows"]), 4)
        self.assertEqual(len(block["layers"]), 3)
        original, rendered = ImageDraw.ImageDraw.text, []
        def capture(draw, xy, text, *args, **kwargs):
            rendered.append((xy, text))
            return original(draw, xy, text, *args, **kwargs)
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "53.png")
            try:
                with patch.object(ImageDraw.ImageDraw, "text", capture):
                    C.render(block, out)
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
            self.assertEqual(Image.open(out).size, (1654, 945))
        all_text = "".join("".join(t.split()) for _, t in rendered)
        for text in [block["tieu_de"]] + [x["text"] for x in block["layers"]]:
            self.assertIn("".join(text.split()), all_text)
        top = [xy[1] for xy, text in rendered if "500명" in text]
        bottom = [xy[1] for xy, text in rendered if "이유" in text]
        self.assertLess(max(top), min(bottom))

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

    def test_pie_multiline_labels_stay_outside_wedges(self):
        import b7_make_chart_images as C
        import matplotlib.pyplot as plt
        from unittest.mock import patch
        block = dict(cau=53, tep="pie.png", w=1100, h=900, loai="tròn",
                     tieu_de="이용 이유", don_vi="%", ngang="", doc="", chuoi=[],
                     rows=[["이용 비용이 저렴함", "60"], ["시간 절약", "25"],
                           ["다른 방법으로 이용하기 어려움", "15"]])
        with tempfile.TemporaryDirectory() as d:
            try:
                with patch.object(plt, "close"):
                    C.render(block, os.path.join(d, "pie.png"))
            except SystemExit:
                self.skipTest("thiếu font Noto Sans CJK")
            fig = plt.gcf()
            fig.canvas.draw()
            ax = fig.axes[0]
            cx, cy = ax.transData.transform((0, 0))
            radius = ax.transData.transform((1, 0))[0] - cx
            for label in ax.texts:
                box = label.get_window_extent(fig.canvas.get_renderer())
                dx = max(box.x0 - cx, cx - box.x1, 0)
                dy = max(box.y0 - cy, cy - box.y1, 0)
                self.assertGreater(dx * dx + dy * dy, radius * radius)
                self.assertGreaterEqual(box.x0, 0)
                self.assertGreaterEqual(box.y0, 0)
                self.assertLessEqual(box.x1, block["w"])
                self.assertLessEqual(box.y1, block["h"])
            plt.close(fig)

    def test_kiem_khuon_E_trong_b4(self):
        import b4_gen_scripts as G
        blocks, loi = G.check_hinh([("x", "```\n[HÌNH | câu 3 | loại E | tệp 03_1.png | 400x300 px]\nLoại đồ thị: cột\n```\n")])
        self.assertTrue(any("Số liệu" in x for x in loi))


class TestBuildPdf(unittest.TestCase):
    def test_writing_blank_width_and_parentheses_survive_cjk_paragraph_wrap(self):
        import b8_build_pdf as B
        import re
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.platypus import Paragraph
        paragraph = Paragraph(B.esc("앞 문장 " * 20 + "㉡(" + " " * 25 + ")."),
                              ParagraphStyle("blank", fontName="Helvetica", fontSize=10, wordWrap="CJK"))
        paragraph.wrap(140, 1000)
        plain = paragraph.getPlainText()
        self.assertEqual(len(re.search(r"\((\s+)\)", plain).group(1)), 25)
        for line in paragraph.blPara.lines:
            text = "".join(getattr(word, "text", "") for word in line.words)
            if "(" in text or ")" in text:
                self.assertIn("㉡(", text)
                self.assertIn(")", text)

    def test_fenced_writing_keeps_model_separate_from_exam_and_following_image(self):
        import b8_build_pdf as B
        body = ("[VIẾT | câu 51 | điểm 10]\nCâu lệnh: 빈칸을 완성하시오.\n"
                "Văn bản: 아래 편지를 읽으십시오.\nĐáp án mẫu:\n"
                "㉠ 참여하고 싶습니다.\n㉡ 늦게 와도 되겠습니까?\n"
                "Lỗi thường gặp: Không in ghi chú.\nÝ chính:\n- 참여 신청\n- 시간 문의\n")
        image = ("```\n[HÌNH | câu 51 | loại D | tệp 51_email.png | 1654x945 px]\n"
                 "Phần AI vẽ: Không có.\n```\n")
        parsed = []
        for fenced in (False, True):
            draft = "# PHẦN VIẾT\n## Nhóm 51\n### câu 51 (10점)\n"
            draft += ("```\n" + body + "```\n") if fenced else body
            item = B.parse(draft + image, "T2")[0]["items"][0]
            self.assertEqual(item["stem"], ["아래 편지를 읽으십시오."])
            self.assertEqual(item["mau"], ["㉠ 참여하고 싶습니다.", "㉡ 늦게 와도 되겠습니까?"])
            self.assertEqual(item["y"], ["참여 신청", "시간 문의"])
            self.assertEqual([im["tep"] for im in item["imgs"]], ["51_email.png"])
            parsed.append(item)
        self.assertEqual(parsed[0], parsed[1])

    def test_blank_type_authoring_metadata_never_enters_student_content(self):
        import b8_build_pdf as B
        draft = MINI.replace("아버지가 계십니다.", "Loại chỗ trống: danh từ\n아버지가 계십니다.")
        groups = B.parse(draft)
        self.assertNotIn("Loại chỗ trống", str(groups))
        self.assertIn("아버지가 계십니다.", str(groups))
        self.assertIn("가족", str(groups))

    def test_t2_writing_editorial_notes_never_enter_pdf_text(self):
        import b8_build_pdf as B
        draft = ("# PHẦN VIẾT\n## Nhóm 53\n### câu 53 (30점)\n"
                 "[VIẾT | câu 53 | điểm 30]\n"
                 "Tài liệu: hình 53.png; số liệu giả định.\n"
                 "Ghi chú: Barem: nội dung 7 điểm.\n"
                 "Barem: tổ chức 7 điểm.\n한국어 본문\n"
                 "Đáp án mẫu:\n한국어 모범 답안\n"
                 "Ghi chú: chỉ dùng khi soạn.\n"
                 "Lỗi thường gặp: ghi chú\n")
        item = B.parse(draft, "T2")[0]["items"][0]
        self.assertEqual(item["stem"], ["한국어 본문"])
        self.assertEqual(item["mau"], ["한국어 모범 답안"])
        for label in ("Câu lệnh:", "**Câu lệnh:**"):
            command = "다음 자료를 보고 글을 쓰시오."
            with self.subTest(label=label):
                item = B.parse(draft.replace("[VIẾT | câu 53 | điểm 30]\n",
                                             "[VIẾT | câu 53 | điểm 30]\n" + label + " " + command + "\n"),
                               "T2")[0]["items"][0]
                self.assertEqual(item["lenh"], command)
                self.assertEqual(item["stem"], ["한국어 본문"])

    def test_t2_bo_ghi_chu_hinh_co_va_khong_co_ngoac(self):
        import b8_build_pdf as B
        for label in ("Văn bản", "Tài liệu"):
            for note in ("xem hình 51.png.", "(xem hình 51.png)",
                         "xem hai hình 53a.png và 53b.png. Số liệu giả định."):
                with self.subTest(label=label, note=note):
                    draft = ("# PHẦN VIẾT\n## Nhóm 51\n### câu 51 (10점)\n"
                             "[VIẾT | câu 51 | điểm 10]\n"
                             + label + ": " + note + "\n한국어 본문은 유지한다.\n"
                             "Đáp án mẫu:\n정답\n")
                    item = B.parse(draft, "T2")[0]["items"][0]
                    self.assertEqual(item["stem"], ["한국어 본문은 유지한다."])

    def test_writing_compound_source_label_preserves_inline_and_next_line_korean(self):
        import b8_build_pdf as B
        for source in ("Văn bản / Tài liệu / Đề: 아래 전자 우편을 읽으십시오.",
                       "Văn bản / Tài liệu / Đề:\n아래 전자 우편을 읽으십시오."):
            with self.subTest(source=source):
                draft = ("# PHẦN VIẾT\n## Nhóm 51\n### câu 51 (10점)\n"
                         "[VIẾT | câu 51 | điểm 10]\n" + source + "\n"
                         "Đáp án mẫu:\n한국어 정답\n")
                item = B.parse(draft, "T2")[0]["items"][0]
                self.assertEqual(item["stem"], ["아래 전자 우편을 읽으십시오."])
                self.assertEqual(item["mau"], ["한국어 정답"])

    def test_t1_phan_doc_khong_lot_vao_cau_nghe_cuoi(self):
        import b8_build_pdf as B
        draft = ("# PHẦN NGHE\n## Nhóm 30\n### câu 30 (4점; đáp án ①)\n"
                 "들은 내용과 같은 것을 고르십시오.\n① 가 ② 나 ③ 다 ④ 라\n"
                 "# PHẦN ĐỌC\n## Nhóm 31\n### câu 31 (2점; đáp án ②)\n"
                 "무엇에 대한 이야기입니까?\n① 가 ② 나 ③ 다 ④ 라\n")
        groups = B.parse(draft, "T1")
        self.assertEqual([g["items"][0]["n"] for g in groups], [30, 31])
        self.assertTrue(all(g["part"] is None for g in groups))
        self.assertNotIn("PHẦN", str(groups))
        self.assertEqual(groups[0]["items"][0]["stem"], ["들은 내용과 같은 것을 고르십시오."])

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
        self.assertEqual(B.esc("__부르는 동안__ ____"), "<u>부르는 동안</u> ____")
        self.assertEqual(B.esc("**넣을 문장:** <보기>"), "<b>넣을 문장:</b> &lt;보기&gt;")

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
            self.assertEqual(T.title_of("PBT-T1-0012", t), "Đề luyện thi TOPIK I số 12 - Test Exam Title")   # TOPIK I không hậu tố
            with self.assertRaises(SystemExit):
                T.title_of("ABC", t)


class TestBuildDeck(unittest.TestCase):
    def test_the_viet_giu_noi_dung_hinh_khong_fence_va_don_vi_khong_lo_dap_an(self):
        import b10_build_deck as D
        body51 = ('[HÌNH | câu 51 | loại D | tệp 51.png | 100x100 px]\nLớp chữ:\n'
                  '  [1] "안내 ㉠(   ) ㉡(   )" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không\n')
        body53 = ('[HÌNH | câu 53 | loại E | tệp 53.png | 100x100 px]\nLoại đồ thị: cột\nTiêu đề: 이용 비율\n'
                  'Đơn vị: %\nChuỗi: 비율\nSố liệu:\n  아침 | 40\n  저녁 | 60\nLớp chữ:\n'
                  '  [1] "참여자 500명 조사" | vị trí: trên | cỡ: nhỏ | đậm: không | gạch chân: không\n'
                  '  [2] "사용 이유: 시간을 줄일 수 있음" | vị trí: dưới | cỡ: thân | đậm: không | gạch chân: không\n')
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
            self.assertIn('참여자 500명 조사', chart)
            self.assertIn('사용 이유: 시간을 줄일 수 있음', chart)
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

    def test_ten_bo_the_khong_ma_de_dung_ky_nang(self):
        import b10_lesson_title
        from exam_naming import deck_title
        self.assertEqual(deck_title('PBT-T1-0001', 'nghe'), 'Luyện nghe TOPIK I số 1 - TOPIK I 듣기')
        self.assertEqual(deck_title('PBT-T2-0001', 'doc'), 'Luyện đọc TOPIK II số 1 - TOPIK II 읽기')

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

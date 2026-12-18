"""Kiểm thử sửa lõi 2026-12-10: b5_check_similar (đoạn chung nhóm, đoạn nghe chung, đáp án ngắn, <보기>), b4_gop_phan (thứ tự T1, tiêu đề nhóm),
thư mục đề rỗng không làm hỏng các script so trùng."""
import os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SCRIPTS = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SCRIPTS)
import b5_check_similar as S  # noqa: E402
import b4_gop_phan as G  # noqa: E402
import b1_da_dung as D  # noqa: E402
import b1_init_exam as INIT  # noqa: E402
import b4_gen_scripts as GS  # noqa: E402
import kiem_tai_lieu as KT  # noqa: E402


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


DOC_NHOM = """# PBT-T1-9001

## Nhóm 49–50

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

지난달에 저는 작은 나무를 선물로 받았습니다. 물을 많이 주면 잘 자랄 것 같았습니다.

### câu 49 (2점; khó; đáp án ①)

㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.

① 그래서　② 그리고　③ 그런데　④ 그러면

### câu 50 (3점; khó; đáp án ②)

윗글의 내용과 같은 것을 고르십시오.

① 저는 나무를 팔았습니다.　② 저는 나무에 물을 주었습니다.　③ 나무는 크지 않습니다.　④ 나무를 못 받았습니다.
"""

NGHE_NHOM = """# PBT-T1-9002

## Nhóm 25–26

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

### câu 25 (3점; vừa; đáp án ②)

```
[VOICE | câu 25–26]
여자 : 이번 주 일요일 아침 아홉 시에 시청 앞에서 가족 걷기 대회가 열립니다.
```

① 길이 막히는 것을 알리려고　② 대회를 알리려고　③ 신청을 받으려고　④ 길을 묻으려고

### câu 26 (4점; vừa; đáp án ③)

들은 내용과 같은 것을 고르십시오.

① 대회는 저녁에 열립니다.　② 신청은 일요일까지 받습니다.　③ 대회는 시청 앞에서 시작합니다.　④ 대회는 이미 끝났습니다.
"""


HINH_CHUNG = """## Nhóm 63–64

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

Hình dùng chung câu 63–64 (khối [HÌNH] đặt ở câu 63).

### câu 63 (2점; dễ; đáp án ④)

```
[HÌNH | câu 63 | loại B | tệp 63_x.png | 1090x515 px]
Lớp chữ (code ghép):
  [1] "가을 음악회" | vị trí: trên cùng
  [2] "돈 : 무료" | vị trí: dòng thông tin 4
Đáp án đúng: ④
```

**Câu lệnh:** 왜 윗글을 썼는지 맞는 것을 고르십시오.

① 선생님을 소개하려고　② 표 값을 알려 주려고　③ 방을 안내하려고　④ 음악회에 초대하려고

### câu 64 (3점; dễ; đáp án ③)

**Câu lệnh:** 윗글의 내용과 같은 것을 고르십시오.

① 일요일에 합니다.　② 아침에 시작합니다.　③ 돈을 내지 않아도 됩니다.　④ 선생님이 옵니다.
"""


class TestSimilar(unittest.TestCase):
    def test_writing_prompts_and_samples_are_compared_without_fake_choices(self):
        import b5_check_similar as S
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "de-nhap.md")
            source = ("## Nhóm 53\n### câu 53 (30점; tự luận)\n"
                      "[VIẾT | câu 53 | điểm 30]\nCâu lệnh: 이 내용을 200~300자의 글로 쓰시오.\n"
                      "Tài liệu:\n연령별 의자 위치를 조사하였다.\nĐáp án mẫu:\n나무 그늘을 선호했다.\n"
                      "Lỗi thường gặp: 숫자를 잘못 읽지 않는다.\nÝ chính:\n- 다른 설명\n"
                      "## Nhóm 54\n### câu 54 (50점; tự luận)\n"
                      "[VIẾT | câu 54 | điểm 50]\nVăn bản:\n물건을 오래 보관하는 이유는 무엇인가?\n"
                      "Đáp án mẫu:\n기억을 남길 수 있다.\n"
                      "## Nhóm 55\n### câu 55 (2점; vừa)\n미완성 객관식\n")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(source)
            questions = S.parse_exam(directory)
            self.assertEqual(set(questions), {53, 54})
            self.assertIn("연령별 의자 위치", questions[53]["noi_dung"])
            self.assertNotIn("200~300", questions[53]["noi_dung"])
            self.assertNotIn("나무 그늘", questions[53]["noi_dung"])
            self.assertEqual(questions[53]["dap_an"], "나무 그늘을 선호했다.")
            self.assertEqual(questions[54]["dap_an"], "기억을 남길 수 있다.")

    def parse(self, text):
        with tempfile.TemporaryDirectory() as t:
            write(os.path.join(t, "de-nhap.md"), text)
            return S.parse_exam(t)

    def test_doan_chung_dat_sau_cau_lenh_duoc_ghep_vao_moi_cau_cua_nhom(self):
        q = self.parse(DOC_NHOM)
        for n in (49, 50):
            self.assertIn("작은 나무를 선물로", q[n]["noi_dung"], f"câu {n} phải mang đoạn văn chung")
        self.assertNotIn("다음을 읽고 물음에 답하십시오", q[49]["noi_dung"])  # câu lệnh chuẩn không được tính

    def test_hinh_dung_chung_cau_sau_van_lay_lai_chu_cua_hinh(self):
        """Hồi quy 2026-12-10: dòng 'khối [HÌNH] đặt ở câu 63' không được làm câu 64 tưởng đã có hình riêng."""
        q = self.parse(HINH_CHUNG)
        self.assertIn("가을 음악회", q[64]["noi_dung"])
        self.assertIn("가을 음악회", q[63]["noi_dung"])
        self.assertNotIn("Hình dùng chung", q[64]["noi_dung"])

    def test_doan_nghe_chung_cho_cau_thu_hai(self):
        q = self.parse(NGHE_NHOM)
        self.assertIn("가족 걷기 대회", q[26]["noi_dung"])
        self.assertIn("가족 걷기 대회", q[25]["noi_dung"])

    def test_cau_thu_hai_khac_doan_chung_thi_khong_bao_trung(self):
        a = self.parse(DOC_NHOM)
        b = self.parse(DOC_NHOM.replace("작은 나무를 선물로 받았습니다. 물을 많이 주면 잘 자랄 것 같았습니다.", "도서관에서 책을 빌렸습니다. 이번 주말까지 돌려주어야 합니다."))
        sc = S.jac(S.bigrams(a[50]["noi_dung"]), S.bigrams(b[50]["noi_dung"]))
        self.assertLess(sc, 0.45, "khác đoạn chung thì không được giống như chỉ cùng câu lệnh")

    def test_cung_doan_chung_thi_van_bat_trung(self):
        a = self.parse(DOC_NHOM)
        sc = S.jac(S.bigrams(a[50]["noi_dung"]), S.bigrams(self.parse(DOC_NHOM)[50]["noi_dung"]))
        self.assertGreaterEqual(sc, 0.9)

    def test_vi_du_bo_gi_khong_tinh(self):
        text = DOC_NHOM.replace("**Câu lệnh:** 다음을 읽고 물음에 답하십시오.\n", "**Câu lệnh:** 다음을 읽고 물음에 답하십시오.\n\n<보기>\n가 : 이름이 뭐예요?\n나 : 김민수예요.\n\n")
        q = self.parse(text)
        self.assertNotIn("이름이 뭐예요", q[49]["noi_dung"])

    def test_dap_an_mot_am_tiet_khong_du_de_bao_trung(self):
        with tempfile.TemporaryDirectory() as t:
            def de(ma, cau):
                write(os.path.join(t, ma, "de-nhap.md"), f"### câu 34 (2점; dễ; đáp án ①)\n\n{cau}\n\n① 에　② 을　③ 가　④ 는\n")
            de("PBT-T1-9101", "물( ) 얼음이 있습니다. 아주 차갑습니다.")
            de("PBT-T1-9102", "동생은 지금 방( ) 있습니다.")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_similar.py"), "PBT-T1-9101", "--so-de", t],
                               capture_output=True, text=True)
            rep = open(os.path.join(t, "PBT-T1-9101", "bao-cao-cung-y.md"), encoding="utf-8").read()
            self.assertIn("Cặp nghi ngờ: 0", rep, r.stdout + r.stderr)

    def test_thu_muc_de_rong_khong_lam_hong_so_sanh(self):
        with tempfile.TemporaryDirectory() as t:
            write(os.path.join(t, "PBT-T1-9201", "de-nhap.md"), DOC_NHOM)
            write(os.path.join(t, "PBT-T1-9202", "de-nhap.md"), DOC_NHOM)
            os.makedirs(os.path.join(t, "PBT-T1-9203"))              # đề giữ chỗ rỗng
            os.makedirs(os.path.join(t, "PBT-T1-9204", "parts"))     # có parts/ nhưng rỗng
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_similar.py"), "PBT-T1-9201", "--so-de", t], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_check_part_voi_thu_muc_de_rong_khong_loi(self):
        with tempfile.TemporaryDirectory() as t:
            write(os.path.join(t, "PBT-T1-9301", "parts", "doc-a.md"), DOC_NHOM)
            write(os.path.join(t, "PBT-T1-9302", "de-nhap.md"), DOC_NHOM)
            os.makedirs(os.path.join(t, "PBT-T1-9303"))
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_part.py"), "PBT-T1-9301", "doc-a", "--so-de", t], capture_output=True, text=True)
            self.assertNotIn("Traceback", r.stderr, r.stderr)


class TestGopPhan(unittest.TestCase):
    def gop(self, files):
        with tempfile.TemporaryDirectory() as t:
            for name, txt in files.items():
                write(os.path.join(t, "PBT-T1-9401", "parts", name), txt)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b4_gop_phan.py"), "PBT-T1-9401", "--so-de", t], capture_output=True, text=True)
            out = os.path.join(t, "PBT-T1-9401", "de-nhap.gop.md")
            return r, (open(out, encoding="utf-8").read() if os.path.exists(out) else "")

    def test_t1_nghe_truoc_doc_du_ten_file_xep_nguoc(self):
        r, txt = self.gop({"doc-a.md": DOC_NHOM.split("\n", 2)[2], "nghe-a.md": NGHE_NHOM.split("\n", 2)[2]})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertLess(txt.index("### câu 25"), txt.index("### câu 49"))

    def test_t1_hai_file_nghe_doc_duoc_gop_co_tieu_de_phan(self):
        r, txt = self.gop({"doc.md": DOC_NHOM.split("\n", 2)[2], "nghe.md": NGHE_NHOM.split("\n", 2)[2]})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertLess(txt.index("# PHẦN NGHE"), txt.index("### câu 25"))
        self.assertLess(txt.index("### câu 25"), txt.index("# PHẦN ĐỌC"))
        self.assertLess(txt.index("# PHẦN ĐỌC"), txt.index("### câu 49"))

    def test_t1_tieu_de_phan_chi_khi_dung_ten_nghe_doc(self):
        r, txt = self.gop({"doc-a.md": DOC_NHOM.split("\n", 2)[2], "nghe-a.md": NGHE_NHOM.split("\n", 2)[2]})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("# PHẦN", txt)        # tên cũ giữ hành vi cũ

    def test_t1_cau_ngoai_khoang_phan_bi_chan(self):
        r, _ = self.gop({"nghe.md": DOC_NHOM.split("\n", 2)[2]})      # câu 49 nằm trong file nghe
        self.assertEqual(r.returncode, 1)
        self.assertIn("ngoài khoảng", r.stdout)

    def test_thieu_tieu_de_nhom_bi_chan(self):
        r, _ = self.gop({"nghe-a.md": NGHE_NHOM.split("\n", 2)[2].replace("## Nhóm 25–26\n", "")})
        self.assertEqual(r.returncode, 1)
        self.assertIn("## Nhóm", r.stdout)

    def test_cau_truoc_nhom_bi_chan(self):
        txt = "### câu 5 (2점; dễ; đáp án ①)\n\nx\n\n① a　② b\n\n## Nhóm 6–7\n\n### câu 6 (2점; dễ; đáp án ①)\n\ny\n"
        self.assertTrue(G.kiem_cau_truc_phan("a.md", txt))


def de_loai(ma_dap_an, nhom="7-10", so_cau=7):
    """Một đề T1 tối giản: khung.tsv + de-nhap.md có một câu với đáp án đúng cho trước."""
    khung = "so_cau\tky_nang\tnhom_dang\n" + f"{so_cau}\tNghe\t{nhom}\n"
    txt = (f"## Nhóm {nhom.replace('-', '–')}\n\n### câu {so_cau} (4점; dễ; đáp án ①)\n\n```\n[VOICE | câu {so_cau}]\n여자 : 안녕하세요.\n```\n\n"
           f"① {ma_dap_an}　② 은행　③ 학교　④ 공원\n")
    return khung, txt


class TestDaDung(unittest.TestCase):
    def tao_so(self, t, cac_de, nhom="7-10", so_cau=7):
        for ma, dap_an in cac_de.items():
            khung, txt = de_loai(dap_an, nhom, so_cau)
            write(os.path.join(t, ma, "khung.tsv"), khung)
            write(os.path.join(t, ma, "de-nhap.md"), txt)

    def test_kiem_bat_dap_an_da_dung_nhieu_de(self):
        with tempfile.TemporaryDirectory() as t:
            # nhóm 15–16: Nghe 1–14 của đề từ PBT-T1-0088 được miễn (khuôn đề thật, 2026-12-18; xem test_b5_check_nghe_t1)
            self.tao_so(t, {"PBT-T1-9501": "우체국", "PBT-T1-9502": "우체국", "PBT-T1-9503": "우체국", "PBT-T1-9599": "우체국"}, "15-16", 15)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b1_da_dung.py"), "kiem", "PBT-T1-9599", "--so-de", t, "--so-lan", "2"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("우체국", r.stdout)
            self.assertIn("PBT-T1-9501", r.stdout)

    def test_kiem_khong_tinh_chinh_de_dang_soan_va_khong_bao_khi_chua_dung(self):
        with tempfile.TemporaryDirectory() as t:
            self.tao_so(t, {"PBT-T1-9501": "우체국", "PBT-T1-9599": "경찰서"})
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b1_da_dung.py"), "kiem", "PBT-T1-9599", "--so-de", t], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_loai_t2_khong_lan_voi_t1(self):
        with tempfile.TemporaryDirectory() as t:
            self.tao_so(t, {"PBT-T2-9501": "우체국", "PBT-T2-9502": "우체국", "PBT-T1-9599": "우체국"})
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b1_da_dung.py"), "kiem", "PBT-T1-9599", "--so-de", t], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)

    def test_khong_tinh_tro_tu_mot_am_tiet_tu_chuc_nang_va_hoan_vi(self):
        for h in ("에", "그래서", "에서", "다라가나", "가나다라"):
            self.assertFalse(D.la_thong_tin(S.hangul(h)), h)
        for h in ("우체국", "과일", "약국"):
            self.assertTrue(D.la_thong_tin(S.hangul(h)), h)

    def test_tao_goi_y_dap_an_it_dung_cho_nhom_dong(self):
        with tempfile.TemporaryDirectory() as t:
            self.tao_so(t, {f"PBT-T1-95{i:02d}": "우체국" for i in range(1, 5)} | {"PBT-T1-9510": "경찰서"})
            out = os.path.join(t, "dd.md")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b1_da_dung.py"), "tao", "T1", "--so-de", t, "--ghi", out], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            txt = open(out, encoding="utf-8").read()
            self.assertIn("우체국 (4)", txt)
            self.assertIn("ÍT DÙNG NHẤT", txt)
            self.assertLess(txt.index("경찰서 (1)", txt.index("ÍT DÙNG")), len(txt))

    def test_init_exam_reserve_ghi_da_dung_vao_thu_muc_de(self):
        with tempfile.TemporaryDirectory() as t:
            for rel in INIT.required_files("pbt", "1"):
                write(os.path.join(t, rel), "x")
            khung, txt = de_loai("우체국")
            for ma in ("PBT-T1-0001", "PBT-T1-0002"):   # bảng chỉ liệt kê đáp án đã dùng từ 2 đề trở lên
                write(os.path.join(t, "exams", "pbt", ma, "khung.tsv"), khung)
                write(os.path.join(t, "exams", "pbt", ma, "de-nhap.md"), txt)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b1_init_exam.py"), t, "pbt", "1", "--reserve"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            f = os.path.join(t, "exams", "pbt", "PBT-T1-0003", "da-dung.md")
            self.assertTrue(os.path.isfile(f), r.stdout)
            self.assertIn("우체국", open(f, encoding="utf-8").read())


class TestBoKiDapAnMau(unittest.TestCase):
    """Hồi quy 2026-12-10: đáp án mẫu <보기> viết dòng riêng 'Đáp án: ❶' bị đọc ra None (lời dẫn '정답은 None번입니다' vào audio)."""

    def test_hai_cach_ghi_dap_an_mau(self):
        self.assertEqual(GS.parse_boki("가 : 이름이 뭐예요?\n나 : ____\n❶ 민수예요.　② 학생이에요.　③ a　④ b")[1], 1)
        self.assertEqual(GS.parse_boki("여자 : 지금?\n남자 : 네.\n①네.　②학교.　③책.　④오늘.\n정답: ❶")[1], 1)
        self.assertEqual(GS.parse_boki("가 : x\n나 : y\n정답: ②")[1], 2)
        self.assertEqual(GS.parse_boki("가 : x\n나 : y\n정답：❸")[1], 3)   # dấu hai chấm toàn chiều

    def test_thieu_dap_an_mau_bao_loi_khong_sinh_none(self):
        text = "## Nhóm 1–2\n\n**Câu lệnh:** 다음을 듣고 물음에 답하십시오.\n\n<보기>\n가 : x\n나 : y\n\n### câu 1 (4점; dễ; đáp án ①)\n\n```\n[VOICE | câu 1]\n남자 : 안녕하세요.\n```\n"
        groups, loi = GS.parse_nghe(text)
        self.assertTrue(any("không có đáp án mẫu" in x for x in loi), loi)

    def test_separate_answer_marker_fills_actual_spoken_response(self):
        for marker, expected in (("①", "네, 수업이 있어요."), ("❸", "학교 앞이에요.")):
            voice, answer = GS.parse_boki("남자 : 오늘 수업이 있어요?\n여자 : ____\n"
                                         "① 네, 수업이 있어요. ② 내일 샀어요. ③ 학교 앞이에요. ④ 책을 읽어요.\n정답: " + marker)
            self.assertEqual(voice[-1], ("nu", expected))
            self.assertIn(answer, (1, 3))

    def test_inline_nonfirst_correct_option_fills_response(self):
        voice, answer = GS.parse_boki("가 : 어디예요?\n나 : ____\n①책　❷학교예요.　③오늘　④내일")
        self.assertEqual(answer, 2)
        self.assertEqual(voice[-1], ("nu", "학교예요."))

    def test_missing_selected_response_blocks_script_generation(self):
        text = "## Nhóm 1–2\n**Câu lệnh:** 다음을 듣고 물음에 답하십시오.\n<보기>\n남자 : 어디예요?\n여자 : ____\n정답: ②\n### câu 1 (4점; dễ; đáp án ①)\n"
        _, errors = GS.parse_nghe(text)
        self.assertTrue(any("thiếu văn bản đáp án đọc" in error for error in errors), errors)


class TestKiemTaiLieu(unittest.TestCase):
    def test_bao_duong_dan_khong_ton_tai_va_bo_qua_mau_va_thu_muc_du_lieu(self):
        with tempfile.TemporaryDirectory() as t:
            write(os.path.join(t, "skill", "co.md"), "x")
            write(os.path.join(t, "doc.md"),
                  "`skill/co.md` `skill/mat.md` `skill/<mau>/x.md` `skill/*.md` `exams/pbt/x` `vocab/by-level/a.tsv` `tests/`")
            os.makedirs(os.path.join(t, "tests"))
            loi = KT.kiem(["doc.md"], root=t)
            self.assertEqual(loi, [("doc.md", "skill/mat.md")])

    def test_tai_lieu_khong_ton_tai_bi_bao(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(KT.kiem(["khong-co.md"], root=t), [("khong-co.md", "(tài liệu không tồn tại)")])

    def test_tai_lieu_that_cua_project_khong_tro_toi_file_da_xoa(self):
        self.assertEqual(KT.kiem(KT.DOCS), [], "tài liệu trỏ tới đường dẫn không tồn tại")


if __name__ == "__main__":
    unittest.main()

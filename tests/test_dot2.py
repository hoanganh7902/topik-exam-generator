"""Kiểm thử các script đợt 1 (cải tiến tốc độ): b5_check_mo_ho, b5_check_part, pipeline."""
import json, os, subprocess, sys, tempfile, textwrap, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SCRIPTS = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SCRIPTS)
import b5_check_mo_ho as mo_ho  # noqa: E402
import pipeline  # noqa: E402
sys.path.insert(0, SCRIPTS)

SAP_XEP_TOT = textwrap.dedent("""\
    ### câu 67 (2점; dễ; đáp án ③)

    (가) 그럴 때는 우산을 활짝 편 채로 말려야 한다.
    (나) 비 오는 날 쓴 우산을 접어 두면 냄새가 난다.
    (다) 그렇게 하면 우산을 오래 쓸 수 있다.
    (라) 우산 속에 물이 남아 곰팡이가 생기기 때문이다.

    ① (나)-(가)-(라)-(다)　② (가)-(나)-(라)-(다)　③ (나)-(라)-(가)-(다)　④ (나)-(라)-(다)-(가)

    Nhiễu: ...
    """)

CHEN_TOT = textwrap.dedent("""\
    ### câu 93 (2점; dễ; đáp án ②)

    > 이처럼 거리는 크게 늘어났다.

    등대는 건물이다. ( ㉠ ) 처음에는 불을 피웠다. ( ㉡ ) 그런데 어려웠다. ( ㉢ ) 그래서 정했다. ( ㉣ ) 알 수 있게 되었다.

    ① ㉠　② ㉡　③ ㉢　④ ㉣

    Nhiễu: ① H3 (chỉ ㉡ hợp lý; ( ㉡ ) nhắc lại trong ghi chú không được tính)
    """)


class TestMoHo(unittest.TestCase):
    def test_sap_xep_tot(self):
        self.assertEqual(mo_ho.kiem_text(SAP_XEP_TOT), [])

    def test_dap_an_mo_dau_bang_lien_tu(self):
        t = SAP_XEP_TOT.replace("đáp án ③", "đáp án ②")   # đáp án ② bắt đầu bằng (가) "그럴 때는"
        out = mo_ho.kiem_text(t)
        self.assertTrue(any(lv == "CHẶN" and "tiền ngữ" in m for _, lv, m in out), out)

    def test_phuong_an_trung(self):
        t = SAP_XEP_TOT.replace("② (가)-(나)-(라)-(다)", "② (나)-(라)-(가)-(다)")
        out = mo_ho.kiem_text(t)
        self.assertTrue(any("giống nhau" in m for _, _, m in out), out)

    def test_phuong_an_khong_du_nhan(self):
        t = SAP_XEP_TOT.replace("④ (나)-(라)-(다)-(가)", "④ (나)-(라)-(다)")
        self.assertTrue(any("hoán vị" in m for _, _, m in mo_ho.kiem_text(t)))

    def test_buoc_dau_sau_buoc_giua(self):
        t = textwrap.dedent("""\
            ### câu 68 (2점; dễ; đáp án ①)

            (가) 그다음에 목록을 보며 물건을 넣는다.
            (나) 먼저 물건을 종이에 적는다.
            (다) 여행 전날 가방을 싼다.

            ① (다)-(가)-(나)　② (다)-(나)-(가)　③ (나)-(다)-(가)　④ (가)-(다)-(나)
            """)
        out = mo_ho.kiem_text(t)
        self.assertTrue(any("먼저" in m for _, _, m in out), out)

    def test_chen_tot_va_ghi_chu_khong_tinh(self):
        self.assertEqual(mo_ho.kiem_text(CHEN_TOT), [])

    def test_chen_thieu_vi_tri(self):
        out = mo_ho.kiem_text(CHEN_TOT.replace("( ㉢ )", ""))
        self.assertTrue(any("ký hiệu vị trí" in m for _, _, m in out), out)

    def test_chen_phuong_an_trung_vi_tri(self):
        out = mo_ho.kiem_text(CHEN_TOT.replace("③ ㉢", "③ ㉡"))
        self.assertTrue(any("bốn vị trí" in m for _, _, m in out), out)


def _de(root, ma, noi_dung):
    d = os.path.join(root, ma)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8").write(noi_dung)
    return d


CAU = textwrap.dedent("""\
    # {ma}

    ## Nhóm 1–1

    **Câu lệnh:** 다음은 무엇에 대한 글인지 고르십시오.

    ### câu 1 (2점; dễ; đáp án ③)

    따뜻한 점심이 문 앞으로 전화로 주문하면 사십 분 안에 가져다 드려요

    ① 학교　② 병원　③ 도시락 배달　④ 우체국
    """)


class TestCheckPart(unittest.TestCase):
    def _run(self, part_text, old_text):
        with tempfile.TemporaryDirectory() as tmp:
            _de(tmp, "PBT-T2-0001", old_text)
            _de(tmp, "PBT-T2-0002", "# x\n")
            os.makedirs(os.path.join(tmp, "PBT-T2-0002", "parts"))
            open(os.path.join(tmp, "PBT-T2-0002", "parts", "doc-a.md"), "w", encoding="utf-8").write(part_text)
            return subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_part.py"), "PBT-T2-0002", "doc-a", "--so-de", tmp],
                                  capture_output=True, text=True), tmp

    def test_bat_cau_trung(self):
        r, tmp = self._run(CAU.format(ma="m"), CAU.format(ma="c"))
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("1 cặp nghi ngờ", r.stdout)
        # không ghi gì vào thư mục đề đang soạn
        self.assertFalse(os.path.exists(os.path.join(tmp, "PBT-T2-0002", "bao-cao-cung-y.md")))

    def test_cau_khac_khong_bao(self):
        khac = CAU.format(ma="m").replace("따뜻한 점심이 문 앞으로 전화로 주문하면 사십 분 안에 가져다 드려요",
                                          "도서관에서 책을 빌리고 반납하는 날짜를 확인해 주세요").replace("③ 도시락 배달", "③ 도서관 이용")
        r, _ = self._run(khac, CAU.format(ma="c"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class TestCheckPartDeSongSong(unittest.TestCase):
    def test_bat_trung_voi_de_dang_soan_chua_gop(self):
        # đề kia mới có parts/ (chưa có de-nhap.md): vẫn phải bị so
        with tempfile.TemporaryDirectory() as tmp:
            _de(tmp, "PBT-T2-0002", "# x\n")
            os.makedirs(os.path.join(tmp, "PBT-T2-0002", "parts"))
            open(os.path.join(tmp, "PBT-T2-0002", "parts", "doc-a.md"), "w", encoding="utf-8").write(CAU.format(ma="m"))
            kia = os.path.join(tmp, "PBT-T2-0003", "parts"); os.makedirs(kia)
            open(os.path.join(kia, "doc-a.md"), "w", encoding="utf-8").write(CAU.format(ma="c"))
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_part.py"), "PBT-T2-0002", "doc-a", "--so-de", tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("1 đề đang soạn song song", r.stdout)
            self.assertFalse(os.path.exists(os.path.join(tmp, "PBT-T2-0003", "de-nhap.md")))   # không ghi vào đề kia


class TestPipelineSomVaHash(unittest.TestCase):
    def test_ad_background_is_available_when_text_composition_runs(self):
        from unittest.mock import patch
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(self._de(tmp, dat=True, texts="[HÌNH | câu 59 | loại B | tệp 59_1.png | 1654x886 px]\n"))
            background = directory / "images/_background/59_1.png"
            composed = directory / "images/59_1.png"
            def stage(step, *args):
                if step == "b7_scene":
                    background.parent.mkdir(parents=True)
                    background.write_bytes(b"synthetic background")
                if step == "b7_text":
                    self.assertTrue(background.exists(), "Nền minh họa phải tạo trước khi ghép chữ")
                    composed.write_bytes(background.read_bytes() + b" + exact text")
                if step == "b8_pdf":
                    self.assertTrue(composed.exists(), "PDF phải dùng ảnh đã ghép xong")
                return "xong", "synthetic stage"
            with patch.object(pipeline.sys, "argv", ["pipeline", "PBT-T1-0098", "--so-de", tmp]), \
                 patch.object(pipeline, "chay_buoc", side_effect=stage):
                pipeline.main()
            self.assertEqual(composed.read_bytes(), b"synthetic background + exact text")

    def _de(self, tmp, ma="PBT-T1-0098", dat=False, texts="# x\n"):
        d = os.path.join(tmp, ma); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8").write(texts)
        open(os.path.join(d, "khung.tsv"), "w", encoding="utf-8").write("so_cau\n1\n")
        if dat:
            open(os.path.join(d, "bao-cao-vong1.md"), "w", encoding="utf-8").write("## Kết luận: ĐẠT EVALS VÒNG 1\n")
        return d

    def _chay(self, tmp, *args):
        return subprocess.run([sys.executable, os.path.join(SCRIPTS, "pipeline.py"), "PBT-T1-0098", "--so-de", tmp, *args],
                              capture_output=True, text=True)

    def test_dau_van_tay_doi_khi_de_doi(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp)
            h1 = pipeline.dau_van_tay(d)
            self.assertEqual(h1, pipeline.dau_van_tay(d))
            open(os.path.join(d, "de-nhap.md"), "a", encoding="utf-8").write("thêm\n")
            self.assertNotEqual(h1, pipeline.dau_van_tay(d))

    def test_buoc_xong_nhung_de_doi_thi_chay_lai(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp, dat=True)
            h = pipeline.dau_van_tay(d)
            st = {s: {"trang_thai": "xong", "ghi_chu": "", "giay": 1, "hash": h} for s in pipeline.STEPS}
            json.dump(st, open(os.path.join(d, "trang-thai-pipeline.json"), "w", encoding="utf-8"))
            r = self._chay(tmp, "--dry-run")
            self.assertIn("đã xong, bỏ qua b7_audio", r.stdout)
            open(os.path.join(d, "de-nhap.md"), "a", encoding="utf-8").write("sửa\n")
            r = self._chay(tmp, "--dry-run")
            self.assertIn("đề đã đổi hoặc chưa có hash, chạy lại b7_audio", r.stdout)
            self.assertNotIn("đã xong, bỏ qua", r.stdout)

    def test_trang_thai_cu_khong_hash_thi_chay_lai(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp, dat=True)
            json.dump({s: {"trang_thai": "xong"} for s in pipeline.STEPS}, open(os.path.join(d, "trang-thai-pipeline.json"), "w", encoding="utf-8"))
            self.assertIn("chạy lại b8_pdf", self._chay(tmp, "--dry-run").stdout)

    def test_som_khong_can_dat_va_chi_3_buoc(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._de(tmp, dat=False)
            self.assertNotEqual(self._chay(tmp, "--dry-run").returncode, 0)      # không --som: chặn
            r = self._chay(tmp, "--dry-run", "--som")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            for s in ("b7_audio", "b7_text", "b7_chart"):
                self.assertIn(s, r.stdout)
            for s in ("b7_scene", "b8_pdf", "b9_check", "b10_export"):
                self.assertNotIn(s, r.stdout)

    def test_som_tranh_chi_cho_cau_da_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp)
            r = self._chay(tmp, "--dry-run", "--som-tranh")
            self.assertNotIn("b7_scene:", r.stdout)                              # chưa có trạng thái: bỏ qua tranh
            os.makedirs(os.path.join(d, "vong1"))
            json.dump({"cau": {"1": {"pass": {"1": True, "2": True, "3": True}}, "2": {"pass": {"1": True, "2": False, "3": True}}}},
                      open(os.path.join(d, "vong1", "trang-thai.json"), "w", encoding="utf-8"))
            self.assertEqual(pipeline.cau_da_pass(d), [1])
            self.assertIn("--cau 1", self._chay(tmp, "--dry-run", "--som-tranh").stdout)
            json.dump({"cau": {"2": {"pass": {"1": True, "2": False, "3": True}}}}, open(os.path.join(d, "vong1", "trang-thai.json"), "w", encoding="utf-8"))
            self.assertNotIn("b7_scene:", self._chay(tmp, "--dry-run", "--som-tranh").stdout)   # [] rỗng: không tạo cả đề

    def test_trang_thai_som_khong_lam_buoc_chinh_thuc_bi_bo_qua(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp, dat=True)
            h = pipeline.dau_van_tay(d)
            json.dump({"som-b7_scene": {"trang_thai": "xong", "hash": h}}, open(os.path.join(d, "trang-thai-pipeline.json"), "w", encoding="utf-8"))
            self.assertIn("sẽ chạy b7_scene", self._chay(tmp, "--dry-run").stdout)


class TestLessonTitleKhongCoPdftotext(unittest.TestCase):
    """Máy không có pdftotext: tiêu đề lấy từ bộ thẻ ĐÚNG phần (lỗi cũ: bài Nghe + Viết T2 ra tiêu đề của bài Đọc)."""
    def test_t2_dung_bo_the_theo_phan(self):
        from unittest import mock
        import b10_lesson_title as lt
        with tempfile.TemporaryDirectory() as tmp:
            root = os.path.join(tmp, "exams", "pbt"); d = os.path.join(root, "PBT-T2-0098", "pdf"); os.makedirs(d)
            for f in ("de-thi-nghe-viet.pdf", "de-thi-doc.pdf"): open(os.path.join(d, f), "w").close()
            od = os.path.join(tmp, "ouput", "Topik2", "PBT-T2-0098"); os.makedirs(od)
            json.dump({"deckName": "[PBT-T2-0098] Đề tham khảo số 98 - Nghe - 한국어능력시험 TOPIK II 듣기 · 쓰기"}, open(os.path.join(od, "bo-the-nghe.json"), "w", encoding="utf-8"))
            json.dump({"deckName": "[PBT-T2-0098] Đề tham khảo số 98 - Đọc - 한국어능력시험 TOPIK II 읽기"}, open(os.path.join(od, "bo-the-doc.json"), "w", encoding="utf-8"))
            with mock.patch.object(lt.subprocess, "run", side_effect=FileNotFoundError):
                nv = lt.title_of("PBT-T2-0098", root, "nghe-viet"); dc = lt.title_of("PBT-T2-0098", root, "doc")
        self.assertEqual(nv, "Đề luyện thi TOPIK II số 98 - 한국어능력시험 TOPIK II 듣기 · 쓰기 - Nghe + Viết")
        self.assertEqual(dc, "Đề luyện thi TOPIK II số 98 - 한국어능력시험 TOPIK II 읽기 - Đọc")


class TestPipeline(unittest.TestCase):
    def test_da_dat_vong1(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(pipeline.da_dat_vong1(d))
            open(os.path.join(d, "bao-cao-vong1.md"), "w", encoding="utf-8").write("# x\n## Kết luận: ĐẠT EVALS VÒNG 1\n")
            self.assertTrue(pipeline.da_dat_vong1(d))
            open(os.path.join(d, "bao-cao-vong1.md"), "w", encoding="utf-8").write("## Kết luận: CHƯA ĐẠT EVALS VÒNG 1\n")
            self.assertFalse(pipeline.da_dat_vong1(d))

    def test_tu_choi_de_chua_dat(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = _de(tmp, "PBT-T1-0099", "# x\n")
            open(os.path.join(d, "bao-cao-vong1.md"), "w", encoding="utf-8").write("## Kết luận: CHƯA ĐẠT EVALS VÒNG 1\n")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "pipeline.py"), "PBT-T1-0099", "--so-de", tmp],
                               capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("chưa ghi ĐẠT", r.stderr)
            self.assertFalse(os.path.exists(os.path.join(d, "trang-thai-pipeline.json")))

    def test_dry_run_va_bo_qua_buoc_da_xong(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = _de(tmp, "PBT-T1-0099", "# x\n")
            open(os.path.join(d, "bao-cao-vong1.md"), "w", encoding="utf-8").write("## Kết luận: ĐẠT EVALS VÒNG 1\n")
            # từ 2026-12-07 bước chỉ được bỏ qua khi hash đề khớp (đề không đổi kể từ lúc bước đó chạy)
            json.dump({"b7_audio": {"trang_thai": "xong", "hash": pipeline.dau_van_tay(d)}}, open(os.path.join(d, "trang-thai-pipeline.json"), "w"))
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "pipeline.py"), "PBT-T1-0099", "--so-de", tmp, "--dry-run"],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("đã xong, bỏ qua b7_audio", r.stdout)
            self.assertIn("sẽ chạy b8_pdf", r.stdout)


if __name__ == "__main__":
    unittest.main()



class TestPipelineMiwiz(unittest.TestCase):
    """Giai đoạn Miwiz của pipeline.py (không dùng mạng, không chạy script thật)."""

    def test_moi_truong_dung_env_mac_dinh_khi_thieu_tai_khoan(self):
        with tempfile.TemporaryDirectory() as t:
            f = os.path.join(t, ".env"); open(f, "w").write("x=1")
            self.assertEqual(pipeline.moi_truong_miwiz({}, f)["DOTENV_CONFIG_PATH"], f)
            self.assertNotIn("DOTENV_CONFIG_PATH", pipeline.moi_truong_miwiz({"MIWIZ_USER": "a", "MIWIZ_PASS": "b"}, f))
            self.assertEqual(pipeline.moi_truong_miwiz({"DOTENV_CONFIG_PATH": "/x"}, f)["DOTENV_CONFIG_PATH"], "/x")
            self.assertNotIn("DOTENV_CONFIG_PATH", pipeline.moi_truong_miwiz({}, os.path.join(t, "khong-co")))

    def test_thong_bao_thanh_cong_va_loi(self):
        rec = {"url": {"bai": "https://miwiz.net/lesson/1"}, "so_the": {"nghe": 30, "doc": 40}, "thoi_gian": {"tổng": 31.2}}
        m = pipeline.thong_bao_miwiz("PBT-T1-0001", True, rec)
        for x in ("PBT-T1-0001", "https://miwiz.net/lesson/1", "nghe 30 thẻ", "doc 40 thẻ", "31.2"):
            self.assertIn(x, m)
        self.assertIn("LỖI", pipeline.thong_bao_miwiz("PBT-T1-0001", False, loi="boom"))
        self.assertLess(len(pipeline.thong_bao_miwiz("PBT-T1-0001", False, loi="x" * 5000)), 1000)

    def test_gui_telegram_loi_khong_nem_ngoai_le(self):
        class R: returncode = 1; stdout = ""; stderr = "Lỗi: Chưa đọc được token trong Keychain."
        with mock.patch.dict(os.environ, {"TOPIK_SCHEDULED_RUN": "1", "TOPIK_BATCH_RUN_ID": ""}), mock.patch.object(pipeline.subprocess, "run", return_value=R):
            self.assertFalse(pipeline.gui_telegram("PBT-T1-0001", "x", True))
        with mock.patch.dict(os.environ, {"TOPIK_SCHEDULED_RUN": "1"}), mock.patch.object(pipeline.subprocess, "run", side_effect=OSError("khong co")):
            self.assertFalse(pipeline.gui_telegram("PBT-T1-0001", "x", False))

    def test_gui_telegram_chon_muc_theo_loai_de(self):
        seen = []
        class R: returncode = 0; stdout = "Đã gửi, message_id=1"; stderr = ""
        def fake(cmd, **kw):
            seen.append((cmd, kw.get("input"))); return R
        with mock.patch.dict(os.environ, {"TOPIK_SCHEDULED_RUN": "1", "TOPIK_BATCH_RUN_ID": ""}), mock.patch.object(pipeline.subprocess, "run", side_effect=fake):
            pipeline.gui_telegram("PBT-T2-0001", "nd", True); pipeline.gui_telegram("PBT-T1-0001", "nd", False)
        self.assertEqual(seen[0][0][-4:], ["--level", "2", "--event", "complete"])
        self.assertEqual(seen[1][0][-4:], ["--level", "1", "--event", "failed"])
        self.assertEqual(seen[0][1], "nd")

    def test_phien_thu_cong_van_gui_va_xep_hang_khi_khong_gui_duoc(self):
        calls = []
        class R: returncode = 1; stdout = ""; stderr = "Lỗi: Keychain"
        class Q: returncode = 0; stdout = "Đã xếp hàng: x"; stderr = ""
        def fake(cmd, **kw):
            calls.append(cmd[2]); return R if cmd[2] == "send" else Q
        with mock.patch.dict(os.environ, {"TOPIK_SCHEDULED_RUN": "0", "TOPIK_BATCH_RUN_ID": ""}), mock.patch.object(pipeline.subprocess, "run", side_effect=fake):
            self.assertFalse(pipeline.gui_telegram("PBT-T1-0001", "x", True))
        self.assertEqual(calls, ["send", "enqueue"])

    def test_khong_gui_tien_do_tung_de_trong_lo(self):
        with mock.patch.object(pipeline.subprocess, "run") as run:
            with mock.patch.dict(os.environ, {"TOPIK_SCHEDULED_RUN": "1", "TOPIK_BATCH_RUN_ID": "lo-1"}):
                self.assertFalse(pipeline.gui_telegram("PBT-T1-0001", "x", True))
            run.assert_not_called()

    def test_de_da_len_miwiz_ma_de_doi_thi_dung_khong_nap_lai(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "PBT-T1-0097"); os.makedirs(d)
            open(os.path.join(d, "de-nhap.md"), "w").write("cũ"); open(os.path.join(d, "khung.tsv"), "w").write("")
            st = {"b10_deck": {"trang_thai": "xong", "hash": pipeline.dau_van_tay(d)}, "b11_miwiz": {"trang_thai": "xong", "hash": "cu"}}
            sp = os.path.join(d, "trang-thai-pipeline.json")
            with mock.patch.object(pipeline.subprocess, "run") as run:
                self.assertFalse(pipeline.giai_doan_miwiz("PBT-T1-0097", d, st, sp, False))
                run.assert_not_called()

    def test_de_da_len_miwiz_ma_khong_doi_thi_bo_qua(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "PBT-T1-0097"); os.makedirs(d)
            open(os.path.join(d, "de-nhap.md"), "w").write("moi"); open(os.path.join(d, "khung.tsv"), "w").write("")
            h = pipeline.dau_van_tay(d)
            st = {b: {"trang_thai": "xong", "hash": h} for b in pipeline.STEPS_MIWIZ}
            with mock.patch.object(pipeline.subprocess, "run") as run:
                self.assertTrue(pipeline.giai_doan_miwiz("PBT-T1-0097", d, st, os.path.join(d, "s.json"), False))
                run.assert_not_called()

    def test_thieu_tai_khoan_dung_va_khong_goi_script_nap(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "PBT-T1-0097"); os.makedirs(d)
            open(os.path.join(d, "de-nhap.md"), "w").write("a"); open(os.path.join(d, "khung.tsv"), "w").write("")
            st = {"b10_deck": {"trang_thai": "xong", "hash": pipeline.dau_van_tay(d)}}
            calls = []
            with mock.patch.object(pipeline, "moi_truong_miwiz", return_value={}), \
                 mock.patch.object(pipeline.subprocess, "run", side_effect=lambda *a, **k: calls.append(a)):
                ok = pipeline.giai_doan_miwiz("PBT-T1-0097", d, st, os.path.join(d, "s.json"), False)
            self.assertFalse(ok); self.assertEqual(calls, []); self.assertEqual(st["b11_miwiz"]["trang_thai"], "thieu-khoa")

    def test_chi_gui_link_cuoi_khi_co_thumbnail_verified(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, 'exam'); os.makedirs(d)
            open(os.path.join(d, 'de-nhap.md'), 'w').write('synthetic')
            open(os.path.join(d, 'khung.tsv'), 'w').write('')
            class R: returncode = 0; stdout = 'synthetic upload'; stderr = ''
            for ready, deck_ready in ((False, True), (True, False), (True, True)):
                receipt = {'thumbnail2_verified': ready, 'thumbnails': {'bai': 'thumb'}, 'url': {'bai': 'url'},
                           'deck_thumbnails_verified': deck_ready, 'deck_thumbnails': {'nghe': 'n', 'doc': 'd'}}
                with open(os.path.join(t, 'PBT-T1-0097.json'), 'w') as f:
                    json.dump(receipt, f)
                st = {'b10_deck': {'trang_thai': 'xong', 'hash': pipeline.dau_van_tay(d)}}
                with mock.patch.object(pipeline, 'STATE_API', t), \
                     mock.patch.object(pipeline, 'moi_truong_miwiz', return_value={'DOTENV_CONFIG_PATH': '/unused'}), \
                     mock.patch.object(pipeline.subprocess, 'run', return_value=R), \
                     mock.patch.object(pipeline, 'gui_telegram') as notify:
                    result = pipeline.giai_doan_miwiz('PBT-T1-0097', d, st, os.path.join(t, 'state.json'), False)
                    self.assertEqual(result, ready and deck_ready)
                    self.assertEqual(notify.call_count, int(ready and deck_ready))

    def test_loi_nap_gui_telegram_loi_va_dung(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "PBT-T1-0097"); os.makedirs(d)
            open(os.path.join(d, "de-nhap.md"), "w").write("a"); open(os.path.join(d, "khung.tsv"), "w").write("")
            st = {"b10_deck": {"trang_thai": "xong", "hash": pipeline.dau_van_tay(d)}}
            class R: returncode = 1; stdout = "lỗi: đã có bộ thẻ"; stderr = ""
            sent = []
            with mock.patch.object(pipeline, "moi_truong_miwiz", return_value={"DOTENV_CONFIG_PATH": "/x"}), \
                 mock.patch.object(pipeline.subprocess, "run", return_value=R), \
                 mock.patch.object(pipeline, "gui_telegram", side_effect=lambda *a: sent.append(a)):
                ok = pipeline.giai_doan_miwiz("PBT-T1-0097", d, st, os.path.join(d, "s.json"), False)
            self.assertFalse(ok); self.assertEqual(st["b11_miwiz"]["trang_thai"], "loi")
            self.assertEqual(len(sent), 1); self.assertFalse(sent[0][2])

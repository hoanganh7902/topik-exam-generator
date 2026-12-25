"""Kiểm thử phần TOPIK II của các script (đề giả nhỏ trong thư mục tạm, không đụng exams/ thật).

Quy ước khóa câu: Nghe n -> n, Viết n -> n, Đọc n -> n + 100 (skill/scripts/t2num.py).
"""
import csv, os, subprocess, sys, tempfile, textwrap, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SCRIPTS = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SCRIPTS)

import t2num as T  # noqa: E402
import b5_check_structure as S  # noqa: E402

COLS = ["so_cau", "ky_nang", "nhom_dang", "dang_cau", "nhom_chung", "diem", "tran_tu_vung",
        "kieu_tra_loi", "muc_kho", "huong_dan_chu_de", "dap_an_dung", "do_dai_muc_tieu", "so_cau_de"]

DE = textwrap.dedent("""\
    # PBT-T2-9999: nháp thử

    # PHẦN NGHE

    ## Nhóm 4–5

    **Câu lệnh:** 다음을 듣고 이어질 수 있는 말로 가장 알맞은 것을 고르십시오.

    ### câu 4 (2점; vừa; đáp án ②)

    ```
    [VOICE | câu 4]
    남자 : 지금 어디예요?
    ```
    ① 네, 좋아요.　② 집에 있어요.　③ 내일 가요.　④ 아주 커요.

    # PHẦN VIẾT

    ## Nhóm 53

    ### câu 53 (30점)

    [VIẾT | câu 53 | điểm 30]
    Đáp án mẫu:
    {MAU53}
    Lỗi thường gặp: bỏ sót ý
    Ý chính (cho thẻ Miwiz):
      - ý một

    # PHẦN ĐỌC

    ## Nhóm 55–56

    **Câu lệnh:** 다음 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.

    ### câu 55 (2점; vừa; đáp án ③)

    저는 어제 친구를 ( ).
    ① 만나요　② 만날까요　③ 만났습니다　④ 만나세요
    """)


def khung_rows():
    def r(n, ky, diem, dap, muc, de=None):
        d = {c: "" for c in COLS}
        d.update(so_cau_de=str(de or n), so_cau=str(n), ky_nang=ky, nhom_dang="x", diem=str(diem), tran_tu_vung="6", muc_kho=muc, dap_an_dung=dap)
        return d
    return [r(4, "Nghe", 2, "②", "vừa"), r(53, "Viết", 30, "", ""), r(55, "Đọc", 2, "③", "vừa", 1)]


def tao_de(tmp, mau53):
    d = os.path.join(tmp, "PBT-T2-9999")
    os.makedirs(d)
    with open(os.path.join(d, "khung.tsv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, delimiter="\t")
        w.writeheader()
        w.writerows(khung_rows())
    with open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8") as fh:
        fh.write(DE.replace("{MAU53}", mau53))
    return d


class TestT2Num(unittest.TestCase):
    def test_khoa_va_nhan(self):
        self.assertEqual(T.key("nghe", 5), 5)
        self.assertEqual(T.key("viet", 53), 53)
        self.assertEqual(T.key("doc", 5), 59)
        self.assertEqual(T.label(59), "câu 59 (Đọc 5)")
        self.assertEqual(T.label(53), "câu 53")
        self.assertEqual(T.label(7, "T1"), "câu 7")

    def test_tach_phan(self):
        parts = dict(T.split_parts(DE))
        self.assertEqual(set(parts), {"nghe", "viet", "doc"})

    def test_load_khung_khong_trung(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, "x")
            k = T.load_khung(os.path.join(d, "khung.tsv"), "T2")
            self.assertEqual(sorted(k), [4, 53, 55])
            self.assertEqual(k[55]["_so_that"], 1)


class TestDifficultyT2(unittest.TestCase):
    def test_tien_trinh_va_bat_bien_qua_100_seed(self):
        import random
        import b2_build_frame as g
        for seed in range(100):
            rows = g.add_random_tier("2", g.rows_for("2"), random.Random(seed))
            self.assertEqual(g.check("2", rows), [])
            self.assertEqual(g.check_random("2", rows), [])
            for sk in ("Nghe", "Đọc"):
                part = [r for r in rows if r[1] == sk]
                self.assertTrue(all(r[8] in ("dễ", "vừa") for r in part[:12]))
                self.assertTrue(all(r[8] in ("vừa", "khó") for r in part[36:]))
            self.assertTrue(all(not r[8] and not r[10] for r in rows if r[1] == "Viết"))
        for sk in ("Nghe", "Đọc"):
            bad = [r[:] for r in rows]
            next(r for r in bad if r[1] == sk and r[0] == 1)[8] = "khó"
            self.assertTrue(g.check_random("2", bad))
            bad = [r[:] for r in rows]
            next(r for r in bad if r[1] == sk and r[0] == 50)[8] = "dễ"
            self.assertTrue(g.check_random("2", bad))

    def test_cli_keep_from_doc_so_phang_va_nghe_doc_khong_lan(self):
        import b2_build_frame as g
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "cu.tsv")
            second = os.path.join(tmp, "moi.tsv")
            cmd = [sys.executable, os.path.join(SCRIPTS, "b2_build_frame.py"), "2"]
            subprocess.run(cmd + ["--seed", "123", "--out", first], check=True, capture_output=True)
            with open(first, encoding="utf-8") as f:
                rows = list(csv.DictReader(f, delimiter="\t"))
            self.assertEqual([int(r["so_cau"]) for r in rows if r["ky_nang"] == "Đọc"], list(range(55, 105)))
            # Giả lập khung cũ khác dải mới và khác đáp án giữa hai kỹ năng.
            rows[0]["muc_kho"] = "khó"
            next(r for r in rows if r["so_cau"] == "55")["muc_kho"] = "vừa"
            with open(first, "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
                writer.writeheader()
                writer.writerows(rows)
            subprocess.run(cmd + ["--seed", "999", "--keep-from", first, "--out", second], check=True, capture_output=True)
            self.assertEqual(g.read_keep(first), g.read_keep(second))
            with open(second, encoding="utf-8") as f:
                rebuilt = list(csv.DictReader(f, delimiter="\t"))
            self.assertEqual([(r["so_cau"], r["so_cau_de"], r["diem"], r["nhom_dang"]) for r in rows],
                             [(r["so_cau"], r["so_cau_de"], r["diem"], r["nhom_dang"]) for r in rebuilt])

    def test_doan_chung_khong_bi_ep_tat_ca_dai(self):
        import random
        import b2_build_frame as g
        levels = set()
        for seed in range(40):
            rows = g.add_random_tier("2", g.rows_for("2"), random.Random(seed))
            for sk in ("Nghe", "Đọc"):
                group = [r for r in rows if r[1] == sk and r[0] >= (49 if sk == "Nghe" else 48)]
                self.assertEqual(len({r[8] for r in group}), 1)
                self.assertEqual(len({r[11] for r in group}), 1)
                levels.add(group[0][8])
        self.assertEqual(levels, {"vừa", "khó"})

    def test_cung_seed_cung_khung(self):
        import random
        import b2_build_frame as g
        self.assertEqual(g.add_random_tier("2", g.rows_for("2"), random.Random(123)),
                         g.add_random_tier("2", g.rows_for("2"), random.Random(123)))


class TestParseT2(unittest.TestCase):
    def test_parse_cau_khoa_rieng_nghe_doc(self):
        cau = S.parse_cau(DE.replace("{MAU53}", "x"), "T2")
        self.assertIn(4, cau)
        self.assertIn(53, cau)
        self.assertIn(55, cau)
        self.assertEqual(cau[4]["dap_an"], "②")
        self.assertEqual(cau[55]["dap_an"], "③")
        self.assertEqual(S.parse_voice_groups(DE.replace("{MAU53}", "x"), "T2").get(4), "지금 어디예요?")

    def test_limits_t2(self):
        lim = S.load_limits("T2")
        self.assertTrue(any(a == 1 and b == 3 for (a, b) in lim))                      # Nghe 1–3
        self.assertTrue(any(a == 55 and b == 56 for (a, b) in lim))                    # Đọc 1–2 (+54)
        self.assertEqual(lim[(55, 56)]["ngoai"], 0)
        ch = S.load_chia("T2")
        self.assertTrue(ch)


class TestViet(unittest.TestCase):
    def chay(self, mau):
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, mau)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_structure.py"), "PBT-T2-9999",
                                "--so-de", tmp, "--cau", "viet:53"], capture_output=True, text=True)
            return r.stdout + r.stderr, r.returncode

    def test_dai_qua_ngan(self):
        out, rc = self.chay("  짧은 글이다.")
        self.assertEqual(rc, 1)
        self.assertIn("ngoài 200–300", out)

    def test_dung_do_dai(self):
        mau = "  " + ("한국의 인구는 해마다 조금씩 줄어들고 있다. " * 9).strip()
        out, rc = self.chay(mau)
        self.assertNotIn("ngoài 200–300", out)

    def test_cam_duoi_trang_trong(self):
        mau = "  " + ("한국의 인구는 해마다 줄어듭니다. " * 12).strip()
        out, rc = self.chay(mau)
        self.assertIn("-ㅂ/습니다", out)


class TestCauHoiT2(unittest.TestCase):
    def test_cau_t2_can_tien_to(self):
        with tempfile.TemporaryDirectory() as tmp:
            tao_de(tmp, "x")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_structure.py"), "PBT-T2-9999",
                                "--so-de", tmp, "--cau", "0"], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("nghe:1-3", r.stdout + r.stderr)


class TestB4T2(unittest.TestCase):
    def test_thieu_tieu_de_phan(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, "x")
            p = os.path.join(d, "de-nhap.md")
            t = open(p, encoding="utf-8").read().replace("# PHẦN ", "## PHAN ")
            open(p, "w", encoding="utf-8").write(t)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b4_gen_scripts.py"), "PBT-T2-9999",
                                "--so-de", tmp, "--chi-kiem"], capture_output=True, text=True)
            self.assertIn("thiếu các dòng '# PHẦN", r.stdout)


class TestPdfT2(unittest.TestCase):
    def test_dung_pdf_nghe_viet_doc(self):
        with tempfile.TemporaryDirectory() as tmp:
            mau = "  " + ("한국의 인구는 해마다 조금씩 줄어들고 있다. " * 9).strip()
            d = tao_de(tmp, mau)
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b8_build_pdf.py"), "PBT-T2-9999", "--so-de", tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            pdf = os.path.join(d, "pdf")
            for n in ("de-thi-nghe-viet.pdf", "dap-an-nghe-viet.pdf", "de-thi-doc.pdf", "dap-an-doc.pdf", "script-nghe.pdf"):
                self.assertTrue(os.path.isfile(os.path.join(pdf, n)), n)
            txt = subprocess.run(["pdftotext", os.path.join(pdf, "de-thi-nghe-viet.pdf"), "-"], capture_output=True, text=True).stdout
            self.assertIn("TOPIK II", txt)
            self.assertIn("쓰기", txt)
            self.assertNotIn("읽기", txt.split("\n")[0])
            self.assertNotIn("줄어들고 있다", txt)          # đáp án mẫu không lọt vào đề in
            doc = subprocess.run(["pdftotext", os.path.join(pdf, "de-thi-doc.pdf"), "-"], capture_output=True, text=True).stdout
            self.assertIn("읽기", doc)
            self.assertNotIn("쓰기", doc.split("\n")[0])
            ans = subprocess.run(["pdftotext", os.path.join(pdf, "dap-an-nghe-viet.pdf"), "-"], capture_output=True, text=True).stdout
            self.assertIn("줄어들고 있다", ans)
            self.assertIn("채점 기준", ans)
            self.assertIn("12-13×2", ans)
            self.assertNotIn("standard/pbt/PBT-standard.md", ans)
            ans2 = subprocess.run(["pdftotext", os.path.join(pdf, "dap-an-doc.pdf"), "-"], capture_output=True, text=True).stdout
            self.assertNotIn("줄어들고 있다", ans2)


class TestDeckT2(unittest.TestCase):
    def test_do_thi_don_gan_cau_hoi_bon_do_thi_van_la_bon_dap_an_anh(self):
        import json, shutil
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, "한국어 " * 60)
            draft_path = os.path.join(d, "de-nhap.md")
            draft = open(draft_path, encoding="utf-8").read()
            images = os.path.join(d, "images")
            os.makedirs(images)
            charts = "## Nhóm 3\n### câu 3 (2점; dễ; đáp án ①)\n① (đồ thị ①) ② (đồ thị ②) ③ (đồ thị ③) ④ (đồ thị ④)\n"
            charts += "```\n[VOICE | câu 3]\n여자 : 안내입니다.\n```\n"
            for i in range(1, 5):
                charts += f"```\n[HÌNH | câu 3 | loại E | tệp 3_{i}.png | 100x60 px]\n```\n"
                Image.new("RGB", (100, 60), "white").save(os.path.join(images, f"3_{i}.png"))
            draft = draft.replace("# PHẦN NGHE\n", "# PHẦN NGHE\n" + charts)
            draft = draft.replace("저는 어제 친구를 ( ).", "저는 어제 친구를 ( ).\n```\n[HÌNH | câu 55 | loại E | tệp 55.png | 100x60 px]\n```\n")
            Image.new("RGB", (100, 60), "white").save(os.path.join(images, "55.png"))
            with open(draft_path, "w", encoding="utf-8") as f:
                f.write(draft)
            rows = khung_rows() + [dict(khung_rows()[0], so_cau="3", so_cau_de="3", dap_an_dung="①")]
            with open(os.path.join(d, "khung.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=COLS, delimiter="\t"); w.writeheader(); w.writerows(rows)
            subprocess.run([sys.executable, os.path.join(SCRIPTS, "b8_build_pdf.py"), "PBT-T2-9999", "--so-de", tmp], check=True, capture_output=True)
            text = subprocess.run(["pdftotext", "-layout", os.path.join(d, "pdf", "de-thi-nghe-viet.pdf"), "-"], capture_output=True, text=True).stdout
            import re
            q3 = re.search(r"(?ms)^\s*3\.\s*(.*?)(?=^\s*4\.)", text)
            self.assertIsNotNone(q3, text)
            self.assertTrue(all(mark in q3.group(1) for mark in "①②③④"), q3.group(1))
            self.assertNotIn("đồ thị", q3.group(1))
            out = os.path.join(tmp, "out"); dest = os.path.join(out, "PBT-T2-9999")
            shutil.copytree(images, os.path.join(dest, "anh")); os.makedirs(os.path.join(dest, "voice"))
            for n in (3, 4):
                with open(os.path.join(dest, "voice", f"2-{n:02d}.mp3"), "wb") as f: f.write(b"x")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b10_build_deck.py"), "PBT-T2-9999", "--so-de", tmp, "--ouput", out], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            nghe = json.load(open(os.path.join(dest, "bo-the-nghe.json"), encoding="utf-8"))["cards"]
            doc = json.load(open(os.path.join(dest, "bo-the-doc.json"), encoding="utf-8"))["cards"]
            self.assertEqual(nghe[0]["type"], 8)
            self.assertEqual([a["image"] for a in nghe[0]["answers"]], [f"anh/3_{i}.png" for i in range(1, 5)])
            self.assertEqual(doc[0]["type"], 2)
            self.assertEqual(len(doc[0]["answers"]), 4)
            self.assertEqual(doc[0]["image"], "anh/55.png")

    def test_ba_bo_the(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            mau = "  " + ("한국의 인구는 해마다 조금씩 줄어들고 있다. " * 9).strip()
            d = tao_de(tmp, mau)
            subprocess.run([sys.executable, os.path.join(SCRIPTS, "b8_build_pdf.py"), "PBT-T2-9999", "--so-de", tmp], check=True, capture_output=True)
            out = os.path.join(tmp, "ouput")
            os.makedirs(os.path.join(out, "PBT-T2-9999", "voice"))
            with open(os.path.join(out, "PBT-T2-9999", "voice", "2-04.mp3"), "wb") as fh:
                fh.write(b"x")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b10_build_deck.py"), "PBT-T2-9999", "--so-de", tmp, "--ouput", out],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            o = os.path.join(out, "PBT-T2-9999")
            nghe = json.load(open(os.path.join(o, "bo-the-nghe.json"), encoding="utf-8"))
            doc = json.load(open(os.path.join(o, "bo-the-doc.json"), encoding="utf-8"))
            viet = json.load(open(os.path.join(o, "bo-the-viet.json"), encoding="utf-8"))
            self.assertEqual(nghe["cards"][0]["audio"], "voice/2-04.mp3")
            self.assertEqual(nghe["cards"][0]["type"], 2)
            self.assertEqual(doc["cards"][0]["cau"], 1)                       # số câu thật, không phải khóa nội bộ
            self.assertEqual(viet["cards"][0]["type"], 1)
            self.assertIn("Đáp án mẫu", viet["cards"][0]["back"])
            self.assertIn("ý một", viet["cards"][0]["back"])
            self.assertEqual(nghe["deckName"], "Luyện nghe TOPIK II số 9999 - TOPIK II 듣기")
            self.assertEqual(viet["deckName"], "Luyện viết TOPIK II số 9999 - TOPIK II 쓰기")
            self.assertIn("읽기", doc["deckName"])
            self.assertIn("듣기 · 쓰기", nghe["pdf_title"])


class TestEvalsChuanBiT2(unittest.TestCase):
    def test_chuan_bi_chay_voi_so_cau_phang(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, "  " + ("한국의 인구는 해마다 조금씩 줄어들고 있다. " * 9).strip())
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_round.py"), "chuan-bi", "PBT-T2-9999", "--so-de", tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("Câu test tầng 2: 4, 53, 55", r.stdout)
            with open(os.path.join(d, "vong1", "ban-mu.md"), encoding="utf-8") as fh:
                mu = fh.read()
            self.assertIn("### câu 4 ", mu)
            self.assertIn("### câu 55 ", mu)
            self.assertNotIn("### câu 53", mu)           # Viết không có phương án: không đưa vào bản mù
            with open(os.path.join(d, "vong1", "luot", "giai-mu.md"), encoding="utf-8") as fh:
                job = fh.read()
            self.assertIn("\n4, 55\n", job)
            self.assertNotIn("\n4, 53, 55\n", job)
            with open(os.path.join(d, "goi-duyet-ban-ngu.md"), encoding="utf-8") as fh:
                pack = fh.read()
            self.assertIn("cấp 3–6", pack)
            self.assertNotIn("cấp 1–2", pack)


class TestB9T2(unittest.TestCase):
    def test_check_pdf_t2_hai_tep(self):
        import b9_check_media as M
        with tempfile.TemporaryDirectory() as tmp:
            d = tao_de(tmp, "  " + ("한국의 인구는 해마다 조금씩 줄어들고 있다. " * 9).strip())
            subprocess.run([sys.executable, os.path.join(SCRIPTS, "b8_build_pdf.py"), "PBT-T2-9999", "--so-de", tmp], check=True, capture_output=True)
            rep = M.Rep()
            M.LOAI = "T2"
            try:
                M.check_pdf(d, rep, T.load_khung(os.path.join(d, "khung.tsv"), "T2"))
            finally:
                M.LOAI = "T1"
            chan = [r for r in rep.rows if r[1] == "CHẶN"]
            self.assertEqual(chan, [], chan)
            self.assertTrue(any(r[0] == "M10" and "khớp khung" in r[2] for r in rep.rows))


class TestLenhVaGioiThieu(unittest.TestCase):
    def test_a11_chap_nhan_tung_cach_hoi_khi_guide_ghi_hoac(self):
        import b5_check_extra as E
        g = "다음을 듣고 물음에 답하십시오. (45. 들은 내용과 같은 것을 고르십시오. / 46. 여자의 태도로 알맞은 것을 고르십시오. 또는 여자가 말하는 방식으로 알맞은 것을 고르십시오.)"
        ok = E.lenh_hop_le(g)
        self.assertIn("다음을 듣고 물음에 답하십시오. (45. 들은 내용과 같은 것을 고르십시오. / 46. 여자가 말하는 방식으로 알맞은 것을 고르십시오.)", ok)
        self.assertIn("다음을 듣고 물음에 답하십시오. (45. 들은 내용과 같은 것을 고르십시오. / 46. 여자의 태도로 알맞은 것을 고르십시오.)", ok)

    def test_b4_doc_cau_gioi_thieu_vao_loi_dan(self):
        import b4_gen_scripts as B
        txt = textwrap.dedent("""\
            ## Nhóm 37–38

            **Câu lệnh:** 다음을 듣고 물음에 답하십시오.
            **Câu giới thiệu:** 다음은 교양 프로그램입니다. 잘 듣고 물음에 답하십시오.

            ```
            [VOICE | câu 37–38]
            남자 : 안녕하십니까.
            ```
            """)
        groups, _ = B.parse_nghe(txt)
        self.assertEqual(groups[0]["gioi_thieu"], "다음은 교양 프로그램입니다. 잘 듣고 물음에 답하십시오.")
        files = B.build_files("T2", groups)
        body = [l for n, h, b in files if n == "2-37" for l in b]
        self.assertTrue(any("교양 프로그램" in l for l in body))


class TestGopPhanVaChuDe(unittest.TestCase):
    def _de(self, tmp, parts):
        d = os.path.join(tmp, "PBT-T2-9997", "parts")
        os.makedirs(d)
        for n, t in parts.items():
            with open(os.path.join(d, n), "w", encoding="utf-8") as fh:
                fh.write(t)
        return os.path.join(tmp, "PBT-T2-9997")

    def test_gop_noi_nhom_bi_chia_doi_va_bao_trung(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self._de(tmp, {
                "doc-a.md": "## Nhóm 79–81\n\n**Câu lệnh:** 가\n\n### câu 79 (2점; vừa; đáp án ①)\n\nㄱ\n",
                "doc-b.md": "## Nhóm 80–81\n\n**Câu lệnh:** 가\n\n### câu 80 (2점; vừa; đáp án ②)\n\nㄴ\n\n### câu 81 (2점; vừa; đáp án ③)\n\nㄷ\n",
                "nghe-a.md": "## Nhóm 1–2\n\n**Câu lệnh:** 나\n\n### câu 1 (2점; dễ; đáp án ①)\n\nㄹ\n"})
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b4_gop_phan.py"), "PBT-T2-9997", "--so-de", tmp], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            with open(os.path.join(d, "de-nhap.gop.md"), encoding="utf-8") as fh:
                t = fh.read()
            self.assertEqual(t.count("## Nhóm 79–81"), 1)
            self.assertNotIn("## Nhóm 80–81", t)
            self.assertLess(t.index("# PHẦN NGHE"), t.index("# PHẦN ĐỌC"))
            self.assertIn("### câu 81", t)
            # câu ngoài khoảng phần: Nghe 55 -> lỗi
            with open(os.path.join(d, "parts", "nghe-b.md"), "w", encoding="utf-8") as fh:
                fh.write("## Nhóm 55–56\n\n### câu 55 (2점; dễ; đáp án ①)\n\nㅁ\n")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b4_gop_phan.py"), "PBT-T2-9997", "--so-de", tmp], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("ngoài khoảng", r.stdout)

    def test_kiem_trung_chu_de(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = os.path.join(tmp, "PBT-T2-9998")
            os.makedirs(d)
            with open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8") as fh:
                fh.write("## Nhóm 1–2\n\n### câu 1 (2점; vừa; đáp án ①)\n잠을 충분히 자지 못하면 피로가 쌓이고 집중력이 떨어집니다. 수면 시간을 규칙적으로 지키는 것이 좋습니다.\n\n"
                         "## Nhóm 3–4\n\n### câu 3 (2점; vừa; đáp án ①)\n수면 부족은 피로와 집중력 저하를 부릅니다. 규칙적인 수면 습관이 건강에 도움이 됩니다.\n")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "b5_check_chu_de.py"), "PBT-T2-9998", "--so-de", tmp], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("danh từ đặc trưng", r.stdout)


if __name__ == "__main__":
    unittest.main()

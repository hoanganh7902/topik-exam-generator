"""Kiểm thử luật độ dài lời thoại Nghe TOPIK I câu 17–29 (D10, người dùng duyệt 2026-12-24) và bộ đọc khối VOICE theo nhóm."""
import os, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SC = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SC)
import b5_check_nghe_t1 as C  # noqa: E402
import b5_kiem_chung_de_that as K  # noqa: E402

BANG = C.doc_bang_loi_thoai()
HAN = "가나다라마바사아자차카타파하"


def doan(n_chu, so_luot=4, vai=("남자", "여자")):
    """Một đoạn lời thoại giả có đúng n_chu chữ Hàn, chia đều cho so_luot lượt."""
    base = n_chu // so_luot
    du = n_chu - base * so_luot
    out = []
    for i in range(so_luot):
        k = base + (1 if i < du else 0)
        out.append((vai[i % 2], (HAN * 20)[:k]))
    return out


def de_nhap(do_dai, group_header=False):
    """de-nhap.md giả có đủ 11 đoạn lời thoại câu 17–29; do_dai {câu: chữ Hàn}. group_header: đặt khối VOICE ngay dưới '## Nhóm' (như đề 0081–0086)."""
    out, cur = [], None
    nhom = {17: (17, 21), 22: (22, 24), 25: (25, 26), 27: (27, 28), 29: (29, 30)}
    for n in range(17, 31):
        a = next(((x, y) for x, y in nhom.values() if x <= n <= y))
        if cur != a:
            cur = a
            out.append(f"## Nhóm {a[0]}–{a[1]}\n\n**Câu lệnh:** 다음을 듣고 물음에 답하십시오.\n")
            if group_header and a[0] in (25, 27, 29):
                out.append("```\n[VOICE | câu %d-%d]\n%s\n```\n" % (a[0], a[1], "\n".join(f"{v} : {t}" for v, t in doan(do_dai[a[0]], 1 if a[0] == 25 else 6))))
        out.append(f"### câu {n} (3점; vừa; đáp án ①)\n")
        if n in do_dai and not (group_header and n in (25, 27, 29)):
            lt = doan(do_dai[n], {17: 3, 25: 1, 27: 6, 29: 6}.get(n, 4))
            tag = f"câu {n}-{n + 1}" if n in (25, 27, 29) else f"câu {n}"
            out.append("```\n[VOICE | %s]\n%s\n```\n" % (tag, "\n".join(f"{v} : {t}" for v, t in lt)))
        out.append("① 가나   ② 다라   ③ 마바   ④ 사아\n\nNhiễu: x\nGiải thích: x\n")
    return "\n".join(out) + "\n"


def doc(text):
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "de-nhap.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        return C.doc_de(p)


TB = {q: int(BANG[q][0]) for q in C.DOAN_NGHE}


class TestBang(unittest.TestCase):
    def test_bang_doc_duoc_11_doan(self):
        self.assertEqual(sorted(BANG), list(C.DOAN_NGHE))
        for q, (tb, lo, hi) in BANG.items():
            self.assertTrue(lo <= tb <= hi, q)
        self.assertTrue(30 < BANG[17][0] < 80 and 150 < BANG[29][0] < 260)

    def test_tran_san(self):
        lo, hi = C.tran_san(BANG, 25)
        self.assertEqual((lo, hi), (int(BANG[25][1] * C.HE_SO_SAN), int(BANG[25][2] * C.HE_SO_TRAN)))
        self.assertIsNone(C.tran_san(BANG, 26))       # 26, 28, 30 dùng chung đoạn của câu trước

    def test_chu_loi_thoai_bo_nhan_va_chu_thich(self):
        lt = [("남자", "안녕하세요?"), ("여자", "(전화 목소리) 네, 안녕하세요.")]
        self.assertEqual(C.chu_loi_thoai(lt), 5 + 6)        # 안녕하세요 (5) + 네 안녕하세요 (1 + 5), bỏ chú thích và nhãn
        self.assertEqual(C.chu_loi_thoai([("여자", "(딩동댕)")]), 0)


class TestKiemLoiThoai(unittest.TestCase):
    def test_de_bam_trung_binh_khong_loi(self):
        de = doc(de_nhap(TB))
        self.assertEqual(C.kiem_loi_thoai(de, BANG), [])
        self.assertLessEqual(sum(TB.values()), C.TONG_TRAN)

    def test_tung_doan_vuot_tran_bi_chan(self):
        d = dict(TB)
        d[22] = C.tran_san(BANG, 22)[1] + 1
        loi = C.kiem_loi_thoai(doc(de_nhap(d)), BANG)
        self.assertTrue(any(n == 22 and "trần" in s for n, s in loi), loi)
        self.assertFalse([x for x in loi if x[0] not in (22, 17)], loi)

    def test_dung_tran_van_hop_le(self):
        d = dict(TB)
        d[24] = C.tran_san(BANG, 24)[1]
        self.assertEqual([x for x in C.kiem_loi_thoai(doc(de_nhap(d)), BANG) if x[0] == 24], [])

    def test_qua_ngan_duoi_san_bi_chan(self):
        d = dict(TB)
        d[27] = C.tran_san(BANG, 27)[0] - 1
        loi = C.kiem_loi_thoai(doc(de_nhap(d)), BANG)
        self.assertTrue(any(n == 27 and "sàn" in s for n, s in loi), loi)

    def test_tong_vuot_tran_bi_chan_du_tung_doan_hop_le(self):
        d = {q: C.tran_san(BANG, q)[1] for q in C.DOAN_NGHE}           # mọi đoạn đúng trần: tổng chắc chắn vượt 1200
        loi = C.kiem_loi_thoai(doc(de_nhap(d)), BANG)
        self.assertTrue(any("tổng" in s for _, s in loi), loi)
        self.assertGreater(sum(d.values()), C.TONG_TRAN)
        d = {q: int(TB[q] * 1.10) for q in C.DOAN_NGHE}                 # mọi đoạn +10%: đoạn nào cũng hợp lệ, tổng ~1120 chưa vượt
        self.assertEqual(C.kiem_loi_thoai(doc(de_nhap(d)), BANG), [])

    def test_chua_du_11_doan_thi_khong_kiem_tong(self):
        d = {q: C.tran_san(BANG, q)[1] for q in C.DOAN_NGHE if q != 29}
        de = doc(de_nhap(d))
        self.assertFalse([x for x in C.kiem_loi_thoai(de, BANG) if "tổng" in x[1]])

    def test_pham_vi_cau_loc_loi(self):
        d = dict(TB)
        d[22] = C.tran_san(BANG, 22)[1] + 5
        de = doc(de_nhap(d))
        self.assertTrue(C.kiem_loi_thoai(de, BANG, (22, 24)))
        self.assertEqual(C.kiem_loi_thoai(de, BANG, (17, 21)), [])

    def test_khong_co_bang_thi_khong_kiem(self):
        self.assertEqual(C.kiem_loi_thoai(doc(de_nhap({q: 999 for q in C.DOAN_NGHE})), {}), [])


class TestVoiceTheoNhom(unittest.TestCase):
    def test_khoi_voice_duoi_tieu_de_nhom_van_duoc_doc_cho_ca_hai_cau(self):
        """Đề 0081–0086 đặt [VOICE | câu 25-26] ngay dưới '## Nhóm', bộ đọc cũ chỉ tìm trong thân từng câu nên bỏ sót."""
        de = doc(de_nhap(TB, group_header=True))
        for q in (25, 26, 27, 28, 29, 30):
            self.assertTrue(de[q]["luot"], q)
        self.assertEqual(C.chu_loi_thoai(de[25]["luot"]), TB[25])
        self.assertEqual(de[25]["luot"], de[26]["luot"])
        self.assertEqual(C.kiem_loi_thoai(de, BANG), [])

    def test_khoi_voice_trong_than_cau_van_dung(self):
        de = doc(de_nhap(TB))
        self.assertEqual(C.chu_loi_thoai(de[29]["luot"]), TB[29])
        self.assertEqual(C.chu_loi_thoai(de[30]["luot"]), TB[29])         # 29-30 dùng chung

    def test_luat_29_con_so_chay_ca_khi_voice_o_tieu_de_nhom(self):
        de = doc(de_nhap(TB, group_header=True))
        de[29]["luot"] = [("여자", "한 시에 열 명이 와요."), ("남자", "삼십 분 전에 가요. 이천 원이에요. 두 시간 걸려요.")]
        self.assertTrue(any(x[0] == 29 and "con số" in x[1] for x in C.kiem(de, C.doc_danh_sach())))


class TestDongLenhVaGuide(unittest.TestCase):
    def test_json_co_ma_d10_va_ap_dung_tu_0088(self):
        tmp = tempfile.mkdtemp()
        for ma in ("PBT-T1-0087", "PBT-T1-0088"):
            os.makedirs(os.path.join(tmp, ma))
            with open(os.path.join(tmp, ma, "de-nhap.md"), "w", encoding="utf-8") as fh:
                fh.write(de_nhap({q: C.tran_san(BANG, q)[1] for q in C.DOAN_NGHE}))
        r = subprocess.run([sys.executable, os.path.join(SC, "b5_check_nghe_t1.py"), "PBT-T1-0087", "--so-de", tmp, "--json"], capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "[]")
        r = subprocess.run([sys.executable, os.path.join(SC, "b5_check_nghe_t1.py"), "PBT-T1-0088", "--so-de", tmp, "--cau", "17-29"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("tổng lời thoại", r.stdout)

    def test_guide_nghe_17_30_dung_so_do_moi_va_khong_con_bac_dai_ngan(self):
        t = open(os.path.join(ROOT, "design-guide", "pbt", "topik1-nghe.md"), encoding="utf-8").read()
        m = re.search(r"### Câu 25[–-]26:.*?(?=^### )", t, re.S | re.M).group(0)
        lo, hi = C.tran_san(BANG, 25)
        self.assertIn(f"nội dung {lo}–{hi} chữ Hàn", m)
        self.assertNotIn("Khoảng chia độ dài", m)
        self.assertNotIn("117–141", t)

    def test_structure_dung_khoang_moi_cho_de_moi_va_khoang_cu_cho_de_cu(self):
        import b5_check_structure as S
        lim_moi = S.load_limits("T1")
        self.assertEqual((lim_moi[(25, 26)]["min"], lim_moi[(25, 26)]["max"]), C.tran_san(BANG, 25))
        self.assertEqual(S.LEGACY_NGHE_17_30[(25, 26)], (117, 141))
        self.assertTrue(set(S.LEGACY_NGHE_17_30) <= set(lim_moi))

    def test_goi_doc_nghe_co_bang_loi_thoai_con_doc_thi_khong(self):
        import b4_goi_doc as G
        tmp = tempfile.mkdtemp()
        self.assertIn("design-guide/pbt/topik1-nghe-loi-thoai.md", [x[0] for x in G.danh_sach_nguon("PBT-T1-0088", "nghe", tmp)])
        self.assertNotIn("design-guide/pbt/topik1-nghe-loi-thoai.md", [x[0] for x in G.danh_sach_nguon("PBT-T1-0088", "doc", tmp)])


class TestBangTuDeThat(unittest.TestCase):
    def test_bang_dung_lai_duoc_va_khop_tep(self):
        R = K.loi_thoai_that(K.GOC)
        if len(R) < 8:
            self.skipTest("thiếu dữ liệu đề thật")
        rows, kys, _ = K.bang_loi_thoai(K.GOC)
        self.assertEqual([r[0] for r in rows], list(C.DOAN_NGHE))
        for q, tb, lo, hi, n in rows:
            self.assertEqual((round(tb, 1), lo, hi), (round(BANG[q][0], 1), BANG[q][1], BANG[q][2]), q)
        # tổng 8 kỳ thật nằm dưới trần tổng, trần từng đoạn không chặn kỳ nào
        for k in kys:
            self.assertLessEqual(sum(R[k][q] for q in C.DOAN_NGHE), C.TONG_TRAN, k)
            for q in C.DOAN_NGHE:
                lo, hi = C.tran_san(BANG, q)
                self.assertTrue(lo <= R[k][q] <= hi, (k, q))


if __name__ == "__main__":
    unittest.main()

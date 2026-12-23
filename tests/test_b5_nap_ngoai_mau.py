"""Kiểm thử b5_nap_ngoai_mau (bộ kiểm dữ liệu đề thật chép tay) và đường dữ liệu sạch của b5_kiem_chung_de_that (2026-12-23)."""
import copy, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SC = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SC)
import b5_nap_ngoai_mau as NM  # noqa: E402
import b5_kiem_chung_de_that as K  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402


def du_lieu():
    """Một kỳ giả (câu tự soạn): điểm theo khung, đáp án phân bố đều."""
    ref = NM.diem_chuan()
    d = {"ky": "Ky_99",
         "dap_an": {"nghe": [(i % 4) + 1 for i in range(30)], "doc": [(i % 4) + 1 for i in range(40)]},
         "diem": {"nghe": [ref[("nghe", i)] for i in range(1, 31)], "doc": [ref[("doc", i)] for i in range(31, 71)]},
         "nghe": {}, "doc": {}}
    nghe_mau = {
        1: ([["남자", "가방이 커요?"], ["여자", "____"]], ["네, 가방이 커요.", "네, 가방이 아니에요.", "아니요, 가방이 없어요.", "아니요, 가방이 좋아요."]),
        11: ([["남자", "동생은 몇 살이에요?"], ["여자", "저보다 두 살 적어요."]], ["나이", "번호", "날짜", "시간"]),
    }
    for n in list(range(1, 15)) + [22, 23, 24]:
        luot, pa = nghe_mau.get(n, ([["남자", "어디에서 만나요?"], ["여자", "____"]], ["두 시에 만나요.", "제가 만나요.", "학교에서 만나요.", "친구하고 만나요."]))
        d["nghe"][str(n)] = {"luot": copy.deepcopy(luot), "pa": list(pa)}
    d["nghe"]["22"]["luot"] = [["남자", "회사에 어떻게 가요?"], ["여자", "저는 지하철로 가요."], ["남자", "버스가 더 편하지 않아요?"], ["여자", "아니요, 지하철이 더 빨라요."]]
    d["nghe"]["23"]["luot"] = d["nghe"]["24"]["luot"] = d["nghe"]["22"]["luot"]
    d["nghe"]["29"] = {"luot": [["여자", "어서 오세요."], ["남자", "저는 책을 사러 왔어요."], ["여자", "어떤 책이에요?"], ["남자", "요리책이에요."]]}
    for n in range(31, 49):
        if 40 <= n <= 42:
            d["doc"][str(n)] = {"stem": "", "pa": ["표는 천 원입니다.", "문은 열 시에 엽니다.", "일요일에 쉽니다.", "학교 앞에 있습니다."]}
        elif 34 <= n <= 39:
            d["doc"][str(n)] = {"stem": "저는 학교에 갑니다. 친구를 ( ).", "pa": ["만납니다", "마십니다", "봅니다", "삽니다"]}
        elif 31 <= n <= 33:
            d["doc"][str(n)] = {"stem": "오빠는 스물다섯 살입니다. 언니는 스물두 살입니다.", "pa": ["나이", "날짜", "이름", "시간"]}
        else:
            d["doc"][str(n)] = {"stem": "저는 어제 친구를 만났습니다. 우리는 영화를 봤습니다.", "pa": ["저는 영화를 봤습니다.", "친구는 집에 갔습니다.", "저는 책을 읽었습니다.", "영화가 재미없었습니다."]}
    return d


def tao_goc(d):
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, "_ngoai_mau"))
    with open(os.path.join(tmp, "_ngoai_mau", "Ky_99.json"), "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False)
    return tmp


class TestKiemDuLieu(unittest.TestCase):
    def loi(self, d):
        return NM.kiem(tao_goc(d), "Ky_99")[0]

    def test_du_lieu_dung_khong_loi(self):
        self.assertEqual(self.loi(du_lieu()), [])

    def test_thieu_tep(self):
        self.assertTrue(NM.kiem(tempfile.mkdtemp(), "Ky_99")[0])

    def test_tong_diem_va_diem_lech_khung(self):
        d = du_lieu()
        d["diem"]["nghe"][0] += 1
        loi = self.loi(d)
        self.assertTrue(any("tổng điểm nghe" in x for x in loi), loi)
        self.assertTrue(any("lệch khung" in x for x in loi), loi)

    def test_phan_bo_dap_an_lech(self):
        d = du_lieu()
        d["dap_an"]["doc"] = [1] * 40
        self.assertTrue(any("phân bố đáp án doc" in x for x in self.loi(d)))

    def test_thieu_cau_va_phuong_an(self):
        d = du_lieu()
        del d["nghe"]["24"]
        del d["doc"]["35"]
        d["doc"]["36"]["pa"] = d["doc"]["36"]["pa"][:3]
        loi = self.loi(d)
        self.assertTrue(any("thiếu câu nghe" in x and "24" in x for x in loi), loi)
        self.assertTrue(any("thiếu câu đọc" in x and "35" in x for x in loi), loi)
        self.assertTrue(any("câu 36" in x and "4 phương án" in x for x in loi), loi)

    def test_ky_hieu_tron_va_cho_trong(self):
        d = du_lieu()
        d["doc"]["31"]["pa"][0] = "① 나이"
        d["doc"]["37"]["stem"] = "저는 학교에 갑니다. 친구를 만납니다."
        loi = self.loi(d)
        self.assertTrue(any("①②③④" in x for x in loi), loi)
        self.assertTrue(any("câu 37" in x and "chỗ trống" in x for x in loi), loi)

    def test_dong_lenh(self):
        goc = tao_goc(du_lieu())
        r = subprocess.run([sys.executable, os.path.join(SC, "b5_nap_ngoai_mau.py"), "kiem", "Ky_99", "--goc", goc], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("ĐẠT", r.stdout)
        r = subprocess.run([sys.executable, os.path.join(SC, "b5_nap_ngoai_mau.py"), "mau"], capture_output=True, text=True)
        self.assertEqual(json.loads(r.stdout)["ky"], "Ky_XX")


def bo_sung():
    d = {"ky": "Ky_99", "nghe": {}, "doc": {}}
    for n in (15, 16):
        d["nghe"][str(n)] = {"luot": [["남자", "어디에 가요?"], ["여자", "공원에 가요."]], "pa": []}
    for n in (17, 18, 19, 20, 21, 27):
        d["nghe"][str(n)] = {"luot": [["남자", "안녕하세요?"], ["여자", "네, 안녕하세요."], ["남자", "책을 사요."]], "pa": ["가나다", "나다라", "다라마", "라마바"]}
    d["nghe"]["25"] = {"luot": [["여자", "안내 말씀 드립니다."]], "pa": ["가나다", "나다라", "다라마", "라마바"]}
    for n in (26, 28, 29, 30):
        d["nghe"][str(n)] = {"pa": ["가나다", "나다라", "다라마", "라마바"]}
    for a, b in NM.NHOM_DOC:
        doan = "저는 학교에 갑니다. ( ㉠ ) 공부합니다." if a not in (57, 59) else ("( ㉠ ) ( ㉡ ) ( ㉢ ) ( ㉣ ) 문장입니다." if a == 59 else "")
        for n in (a, b):
            q = {"stem": "(가) 하나. (나) 둘. (다) 셋. (라) 넷." if n in (57, 58) else "윗글의 내용과 같은 것을 고르십시오.", "pa": ["가나다", "나다라", "다라마", "라마바"]}
            if n == a and n != 57:
                q["doan"] = doan
            d["doc"][str(n)] = q
    return d


class TestBoSung(unittest.TestCase):
    def kiem(self, d):
        tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(tmp, "_ngoai_mau"))
        with open(os.path.join(tmp, "_ngoai_mau", "Ky_99-bosung.json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, ensure_ascii=False)
        return NM.kiem_bosung(tmp, "Ky_99")[0]

    def test_dung_khong_loi(self):
        self.assertEqual(self.kiem(bo_sung()), [])

    def test_thieu_cau_phuong_an_va_doan(self):
        d = bo_sung()
        del d["nghe"]["18"]
        del d["doc"]["60"]
        d["doc"]["51"]["doan"] = "không có chỗ trống"
        d["doc"]["53"]["pa"] = ["a", "b", "c"]
        loi = self.kiem(d)
        self.assertTrue(any("thiếu câu nghe" in x and "18" in x for x in loi), loi)
        self.assertTrue(any("thiếu câu đọc" in x and "60" in x for x in loi), loi)
        self.assertTrue(any("câu 51" in x and "㉠" in x for x in loi), loi)
        self.assertTrue(any("câu 53" in x and "4 phương án" in x for x in loi), loi)

    def test_cau_59_va_57_58(self):
        d = bo_sung()
        d["doc"]["59"]["doan"] = "( ㉠ ) ( ㉡ ) thiếu"
        d["doc"]["57"]["stem"] = "(가) một. (나) hai."
        loi = self.kiem(d)
        self.assertTrue(any("câu 59" in x and "㉠㉡㉢㉣" in x for x in loi), loi)
        self.assertTrue(any("câu 57" in x and "(가)(나)(다)(라)" in x for x in loi), loi)

    def test_cau_dau_nhom_phai_co_doan_va_khong_ky_hieu_tron(self):
        d = bo_sung()
        del d["doc"]["65"]["doan"]
        d["doc"]["66"]["pa"][0] = "① 가나다"
        loi = self.kiem(d)
        self.assertTrue(any("câu 65" in x and "doan" in x for x in loi), loi)
        self.assertTrue(any("①②③④" in x for x in loi), loi)

    def test_thieu_tep(self):
        self.assertTrue(NM.kiem_bosung(tempfile.mkdtemp(), "Ky_99")[0])


class TestDuongDuLieuSach(unittest.TestCase):
    def test_nghe_va_doc_sach_co_dap_an(self):
        goc = tao_goc(du_lieu())
        nghe, doc = K.nghe_sach(goc, "Ky_99"), K.doc_sach(goc, "Ky_99")
        self.assertEqual(sorted(nghe), list(range(1, 15)) + [22, 23, 24, 29])
        self.assertEqual(nghe[1]["dap"], 1)
        self.assertTrue(nghe[1]["ok4"] and not nghe[29]["ok4"])
        self.assertEqual(sorted(doc), list(range(31, 49)))
        self.assertEqual(doc[31]["dap"], 1)
        self.assertEqual(K.nghe_sach(tempfile.mkdtemp(), "Ky_99"), {})

    def test_kiem_dung_dap_an_that_khi_co_du_lieu_sach(self):
        d = du_lieu()
        # câu 11: đáp án đúng (phương án 1 = 나이) nằm nguyên văn trong lời thoại => D10 chặn (chỉ phát hiện được khi có đáp án đúng)
        d["nghe"]["11"] = {"luot": [["남자", "나이가 많아요?"], ["여자", "나이는 스물이에요."]], "pa": ["나이", "이름", "직업", "생일"]}
        d["dap_an"]["nghe"][10] = 1
        dung, tong, thuc, nhieu, tin, co29, sach = K.kiem_nghe(tao_goc(d), "Ky_99", N1.doc_danh_sach())
        self.assertTrue(sach)
        self.assertEqual((dung, tong), (14, 14))
        self.assertTrue(any(n == 11 and "nguyên văn" in s for n, s in thuc), thuc)
        self.assertEqual(nhieu, [])

    def test_doc_sach_chan_dap_an_ngoai_bang_c_nhung_khong_chan_nhieu(self):
        d = du_lieu()
        d["doc"]["31"]["pa"] = ["체조", "날짜", "이름", "시간"]          # đáp án đúng (phương án 1 = 체조) ngoài bảng C
        _, _, thuc, tin, _ = K.kiem_doc(tao_goc(d), "Ky_99", N1.doc_danh_sach())
        self.assertTrue(any(c == "31" or c == 31 for c, s in thuc if "đáp án đúng" in s and "bảng C" in s), thuc)
        d = du_lieu()
        d["doc"]["31"]["pa"] = ["나이", "체조", "이름", "시간"]          # nhiễu ngoài bảng: chỉ thông tin
        _, _, thuc, tin, _ = K.kiem_doc(tao_goc(d), "Ky_99", N1.doc_danh_sach())
        self.assertFalse([1 for c, s in thuc if "bảng C" in s], thuc)
        self.assertTrue(any("nhiễu ngoài bảng C" in s and "체조" in s for _, s in tin), tin)

    def test_doc_sach_kiem_co_cau_34_39_bang_dap_an_that(self):
        d = du_lieu()
        dung, tong, thuc, tin, sach = K.kiem_doc(tao_goc(d), "Ky_99", N1.doc_danh_sach())
        self.assertTrue(sach)
        self.assertTrue(any(c == "34–39" and "cơ cấu" in s for c, s in thuc), thuc)    # 6 câu đều động từ: sai cơ cấu 1+1+1+1+2


if __name__ == "__main__":
    unittest.main()

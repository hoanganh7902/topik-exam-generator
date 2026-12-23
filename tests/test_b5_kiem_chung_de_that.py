"""Kiểm thử công cụ kiểm chứng ngoài mẫu b5_kiem_chung_de_that (2026-12-23): bộ trích lỏng cho văn bản OCR không có đáp án đúng."""
import os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SC = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SC)
import b5_kiem_chung_de_that as K  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402

# Văn bản OCR giả (tự soạn) mô phỏng lỗi thật: ký hiệu ①②③④ thành 0, @, (9), ©; "역자"; dòng chân trang.
LOI_THOAI = """제99회 한국어능력시험 1 (듣기 통합)
듣기 통합 (1번 ~ 30번)
※ [1~4] 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.
<보 기>
가 : 공책이 있어요?
나:
@ 네, 공책이 있어요.           @ 네, 공책을 사요.
1. (4점)
남자: 가방이 커요?
역자: 00000
0 네, 가방이 커요.            (9) 네, 가방이 아니에요.
() 아니요, 가방이 없어요.          @) 아니요, 가방이 좋아요.
2. (4점)
여자 : 우유를 마셔요?
남자 :
© 네, 우유가 비싸요.            (9) 네, 우유가 아니에요.
@ 아니요, 우유를 먹어요.          @ 아니요, 우유를 안 마셔요.
3. (3점)
남자: 어디에서 만나요?
여자 :
0 두 시에 만나요.                 (9) 제가 만나요.
(@) 학교에서 만나요.               (@) 친구하고 만나요.
4. (3점)
여자: 언제 가요?
남자 :
0 내일 가요.        (9) 학교에 가요.
@ 버스로 가요.      @ 선생님이 가요.
GP TOPIK x93) 80152118 1 8-854 (E71 SB)
"""

DE_DOC = """제99회 한국어능력시험 1 (듣기, 읽기)
※ [31~33] 무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.
31.| 오빠는 스물다섯 살입니다. 언니는 스물두 살입니다.
0 나이          @ 날짜          @ 이름          @ 시간
32.| 김밥은 이천 원입니다. 라면은 삼천 원입니다.
0 맛          @ 값          @ 옷          @ 일
33.| 저는 서울에서 삽니다. 부모님은 부산에서 삽니다.
0 고향          @ 취미          @ 요일          @ 시간
※ [34~39] <보기>와 같이 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.
"""


def tao_goc(loi_thoai=LOI_THOAI, de_doc=DE_DOC):
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, "Ky_99"))
    for ten, nd in (("Loi_thoai_1.txt", loi_thoai), ("De_nghe_doc_1.txt", de_doc)):
        with open(os.path.join(tmp, "Ky_99", ten), "w", encoding="utf-8") as fh:
            fh.write(nd)
    return tmp


class TestTrichLong(unittest.TestCase):
    def test_chunks_bo_ky_hieu_sai(self):
        self.assertEqual(K.chunks("0 네, 가방이 커요.            (9) 네, 가방이 아니에요."), ["네, 가방이 커요.", "네, 가방이 아니에요."])
        self.assertEqual(K.chunks("(@) 학교에서 만나요.               (@) 친구하고 만나요."), ["학교에서 만나요.", "친구하고 만나요."])

    def test_nhieu_ocr_va_phuong_an_mot_am_tiet(self):
        for x in ("® 34", "Ox", "@ 2S", "Dae"):
            self.assertTrue(K.bi_nhieu(x), x)
        for x in ("값", "맛", "옷", "나이", "네, 가방이 커요."):
            self.assertFalse(K.bi_nhieu(x), x)

    def test_nghe_tach_dung_cau_va_bo_chan_trang(self):
        goc = tao_goc()
        de = K.nghe(goc, "Ky_99")
        self.assertEqual(sorted(de), [1, 2, 3, 4])
        self.assertEqual(de[1]["luot"][0], ("남자", "가방이 커요?"))
        self.assertEqual(de[1]["luot"][1][0], "여자")                    # "역자" được sửa thành "여자"
        self.assertEqual(list(de[1]["pa"].values()), ["네, 가방이 커요.", "네, 가방이 아니에요.", "아니요, 가방이 없어요.", "아니요, 가방이 좋아요."])
        self.assertTrue(all(q["ok4"] for q in de.values()))              # dòng chân trang "GP TOPIK x93) ..." đã bị bỏ
        self.assertNotIn("<보기>", " ".join(q["pa"].get(1, "") for q in de.values()))

    def test_kiem_nghe_khong_loi_tren_de_dung_khuon(self):
        dung, tong, thuc, nhieu, tin, co29, sach = K.kiem_nghe(tao_goc(), "Ky_99", N1.doc_danh_sach())
        self.assertEqual((dung, tong), (4, 4))
        self.assertEqual((thuc, nhieu), ([], []), thuc)

    def test_kiem_nghe_bat_cau_1_la_tu_nghi_van_va_tach_nhieu_ocr(self):
        xau = LOI_THOAI.replace("남자: 가방이 커요?", "남자: 가방이 얼마예요?").replace("(@) 학교에서 만나요.", "® 34")
        dung, tong, thuc, nhieu, _, _, _ = K.kiem_nghe(tao_goc(xau), "Ky_99", N1.doc_danh_sach())
        self.assertTrue(any(n == 1 and "có/không" in s for n, s in thuc), thuc)
        self.assertTrue(any(n == 3 for n, _ in nhieu), nhieu)            # câu 3 có phương án vô nghĩa: bỏ qua, không tính là lỗi luật
        self.assertEqual((dung, tong), (3, 4))

    def test_blocks_gan_doan_nghe_dung_chung_vao_cau_dau_nhom(self):
        ls = ["※ [29~30] 다음을 듣고 물음에 답하십시오.", "여자 : 질문입니다.", "남자 : 대답입니다. 지난 10년 동안 일했습니다.",
              "29. 남자가 왜 했습니까? (3점)", "0) 가", "30. (4점)", "0) 나"]
        out = K.blocks(ls, 29, 30, truoc=(29,))
        self.assertTrue(out[29][0].startswith("여자 : 질문"))
        self.assertTrue(any("10년" in x for x in out[29]))
        self.assertFalse(any("10년" in x for x in out[30]))
        self.assertFalse(any("10년" in x for x in K.blocks(ls, 29, 30)[29]))     # không có truoc thì không gắn

    def test_blocks_dung_o_dau_nhom_moi_khong_lan_chu(self):
        ls = ["47. (3점)", "저는 일을 합니다.", "0 가", "※ [49~50] 다음을 읽고 물음에 답하십시오.", "글자가 lẫn từ nhóm sau", "49. (3점)"]
        out = K.blocks(ls, 47, 48)
        self.assertEqual(sorted(out), [47])
        self.assertFalse(any("lẫn" in x for x in out[47]))

    def test_doc_va_kiem_doc(self):
        goc = tao_goc()
        de = K.doc(goc, "Ky_99")
        self.assertEqual(sorted(de), [31, 32, 33])
        self.assertEqual(list(de[32]["pa"].values()), ["맛", "값", "옷", "일"])
        self.assertTrue(all(q["ok4"] for q in de.values()))
        dung, tong, thuc, tin, sach = K.kiem_doc(goc, "Ky_99", N1.doc_danh_sach())
        self.assertEqual((dung, tong), (3, 3))
        self.assertEqual(thuc, [], thuc)

    def test_kiem_doc_ocr_khong_dap_an_khong_chan_phuong_an_ngoai_bang(self):
        """Đường OCR không biết đáp án đúng: phương án ngoài bảng C không còn là CHẶN (chỉ đáp án đúng mới bị chặn)."""
        xau = DE_DOC.replace("0 맛          @ 값          @ 옷          @ 일", "0 맛          @ 값          @ 옷          @ 체조")
        _, _, thuc, _, sach = K.kiem_doc(tao_goc(de_doc=xau), "Ky_99", N1.doc_danh_sach())
        self.assertFalse(sach)
        self.assertEqual(thuc, [], thuc)

    def test_dong_lenh_ma_thoat(self):
        env = dict(os.environ)
        ok = subprocess.run([sys.executable, os.path.join(SC, "b5_kiem_chung_de_that.py"), "--goc", tao_goc(), "--ky", "Ky_99"],
                            capture_output=True, text=True, env=env)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertIn("không có lỗi CHẶN", ok.stdout)
        xau = LOI_THOAI.replace("남자: 가방이 커요?", "남자: 가방이 얼마예요?")
        bad = subprocess.run([sys.executable, os.path.join(SC, "b5_kiem_chung_de_that.py"), "--goc", tao_goc(xau), "--ky", "Ky_99"],
                             capture_output=True, text=True, env=env)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)
        self.assertIn("D10 CHẶN", bad.stdout)


if __name__ == "__main__":
    unittest.main()

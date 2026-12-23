"""Kiểm thử khuôn đề thật Đọc TOPIK I (D11, người dùng duyệt 2026-12-18): b5_check_doc_t1, nới chống trùng 31–39, độ dài nhóm."""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SC = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SC)
import b5_check_doc_t1 as D  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402
import b2_build_frame as BF  # noqa: E402

NUM = "①②③④"


def cau(n, dap, stem, pa):
    return (f"### câu {n} (2점; vừa; đáp án {NUM[dap - 1]})\n\n{stem}\n\n"
            + "   ".join(f"{NUM[i]} {x}" for i, x in enumerate(pa)) + "\n\nNhiễu: B1 ①.\nGiải thích: x.\n\n")


# Đề giả tự soạn (không phải đề thật), từ vựng quyển 1, đúng khuôn: 34–39 = trợ từ, danh từ, phó từ, tính từ, 2 động từ.
DAT = {
    31: (1, "저는 한국에서 왔습니다. 친구는 일본에서 왔습니다.", ["나라", "음식", "요일", "선물"]),
    32: (2, "과일이 천 원입니다. 조금 쌉니다.", ["옷", "값", "직업", "공부"]),
    33: (3, "저는 의사입니다. 언니는 선생님입니다.", ["나이", "날씨", "직업", "방학"]),
    34: (4, "저는 학생입니다. 친구( ) 학생입니다.", ["이", "을", "에", "도"]),
    35: (1, "( )에서 책을 읽습니다. 책이 많습니다.", ["도서관", "은행", "식당", "극장"]),
    36: (2, "저는 커피를 좋아합니다. 그래서 ( ) 마십니다.", ["아까", "자주", "제일", "아직"]),
    37: (3, "이 가방은 ( ). 그래서 사고 싶습니다.", ["작습니다", "많습니다", "예쁩니다", "나쁩니다"]),
    38: (4, "배가 고픕니다. 그래서 밥을 ( ).", ["봅니다", "갑니다", "삽니다", "먹습니다"]),
    39: (1, "저는 매일 아침 여섯 시에 ( ).", ["일어납니다", "마십니다", "갑니다", "읽습니다"]),
    40: (2, "", ["책은 천 원입니다.", "가게는 시장에 있습니다.", "문은 아홉 시에 엽니다.", "일요일에 쉽니다."]),
    41: (3, "", ["표는 만 원입니다.", "영화는 두 시에 합니다.", "극장은 학교 옆에 있습니다.", "토요일에 봅니다."]),
    42: (1, "", ["수업은 월요일에 있습니다.", "시험은 금요일에 봅니다.", "교실은 삼 층에 있습니다.", "선생님은 한국 사람입니다."]),
    43: (1, "저는 어제 친구를 만났습니다. 우리는 같이 영화를 봤습니다. 영화가 재미있었습니다.",
         ["저는 영화를 봤습니다.", "친구는 집에 갔습니다.", "저는 책을 읽었습니다.", "영화가 재미없었습니다."]),
    44: (2, "저는 내일 시장에 갑니다. 거기에서 과일을 삽니다. 과일을 친구에게 줍니다.",
         ["저는 시장에 없습니다.", "저는 과일을 살 겁니다.", "친구가 과일을 삽니다.", "저는 책을 삽니다."]),
    45: (3, "동생은 학교에 갑니다. 학교에서 친구를 만납니다. 저녁에 집에 옵니다.",
         ["동생은 집에 있습니다.", "친구가 집에 옵니다.", "동생은 저녁에 집에 옵니다.", "동생은 학교가 없습니다."]),
    46: (4, "친구가 고향에 갔습니다. 공항에서 인사를 했습니다. 저는 많이 슬펐습니다.",
         ["저는 고향에 가고 싶습니다.", "저는 공항에서 일합니다.", "저는 친구를 만나고 싶습니다.", "저는 친구가 가서 슬펐습니다."]),
    47: (1, "눈이 옵니다. 저는 스키를 좋아합니다. 빨리 스키를 타고 싶습니다.",
         ["저는 스키를 타고 싶습니다.", "저는 눈이 싫습니다.", "저는 집에 있고 싶습니다.", "저는 겨울이 싫습니다."]),
    48: (2, "새 도서관이 생겼습니다. 책이 많고 의자가 편합니다. 저는 자주 가려고 합니다.",
         ["저는 책이 싫습니다.", "저는 새 도서관이 마음에 듭니다.", "저는 집에 있고 싶습니다.", "저는 의자를 사고 싶습니다."]),
}


def de_nhap(over=None, bo=()):
    d = dict(DAT)
    d.update(over or {})
    return "## Nhóm 31–48\n\n" + "".join(cau(n, *d[n][:1], d[n][1], d[n][2]) for n in sorted(d) if n not in bo) + "## Hết\n"


def kiem(text, cau_=None, ghi_chu=False):
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "de-nhap.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        de, ds = D.doc_de(p), N1.doc_danh_sach()
        return D.ghi_chu(de, ds, cau_) if ghi_chu else D.kiem(de, ds, cau_)


class TestKhuonDoc(unittest.TestCase):
    def test_de_dung_khuon_dat(self):
        self.assertEqual(kiem(de_nhap()), [])

    def test_ap_dung_tu_0088(self):
        self.assertFalse(N1.ap_dung("PBT-T1-0087"))
        self.assertTrue(N1.ap_dung("PBT-T1-0088"))

    def test_31_33_phuong_an_ngoai_bang_c_va_dap_an_nguyen_van(self):
        loi = kiem(de_nhap({32: (4, "제 방에는 빛이 잘 들어옵니다. 밤에도 불이 밝습니다.", ["색", "소리", "가격", "빛"])}))
        self.assertTrue(any(x == 32 and "bảng C" in s for x, _, s in loi), loi)
        self.assertTrue(any(x == 32 and "nguyên văn" in s for x, _, s in loi), loi)

    def test_34_39_co_cau_sai_toan_dong_tu(self):
        loi = kiem(de_nhap({34: (1, "저는 학교에 ( ). 친구도 갑니다.", ["갑니다", "봅니다", "삽니다", "먹습니다"]),
                            35: (1, "저는 책을 ( ). 책이 많습니다.", ["읽습니다", "마십니다", "갑니다", "봅니다"]),
                            36: (1, "저는 커피를 ( ). 좋아합니다.", ["마십니다", "읽습니다", "갑니다", "봅니다"]),
                            37: (1, "저는 영화를 ( ). 재미있습니다.", ["봅니다", "마십니다", "갑니다", "읽습니다"])}))
        self.assertTrue(any((a, b) == (34, 39) and "cơ cấu" in s for a, b, s in loi), loi)

    def test_cau_39_la_tro_tu_van_hop_le(self):
        """Kỳ 83 câu 39 là trợ từ (연필( ) 있습니다 → 만); cơ cấu 1+1+1+1+2 vẫn đúng, nên KHÔNG có luật riêng cho câu 39 (7/8 kỳ là động từ)."""
        loi = kiem(de_nhap({34: (1, "저는 매일 아침 여섯 시에 ( ).", ["일어납니다", "마십니다", "갑니다", "읽습니다"]),
                            39: (2, "저는 볼펜이 없습니다. 연필( ) 있습니다.", ["을", "만", "도", "로"])}))
        self.assertEqual([x for x in loi if x[0] in (34, 39) or "cơ cấu" in x[2]], [], loi)

    def test_nhieu_ngoai_bang_c_chi_ghi_chu(self):
        """Câu 31–33: đáp án đúng ngoài bảng C bị chặn, còn nhiễu ngoài bảng C chỉ ghi chú (đề thật có nhiễu ngoài bảng)."""
        nhieu = {32: (2, "김밥은 이천 원입니다. 라면은 삼천 원입니다.", ["맛", "값", "옷", "체조"])}      # 체조 là nhiễu, đáp án ② 값 thuộc bảng
        self.assertEqual([x for x in kiem(de_nhap(nhieu)) if x[0] == 32], [])
        self.assertTrue(any(n == 32 and "체조" in s and "nhiễu" in s for n, s in kiem(de_nhap(nhieu), ghi_chu=True)))
        dap = {32: (4, "김밥은 이천 원입니다. 라면은 삼천 원입니다.", ["맛", "값", "옷", "체조"])}        # đáp án ④ 체조 ngoài bảng
        self.assertTrue(any(x[0] == 32 and "đáp án đúng" in x[2] and "bảng C" in x[2] for x in kiem(de_nhap(dap))))

    def test_dap_an_34_39_tu_quyen_2(self):
        loi = kiem(de_nhap({38: (4, "머리가 많이 길었습니다. 머리를 ( ).", ["보냅니다", "배웁니다", "씁니다", "자릅니다"])}))
        self.assertTrue(any(a == 38 and "quyển 1" in s and "자릅니다" in s for a, _, s in loi), loi)

    def test_tu_quyen_2_vuot_nguong(self):
        loi = kiem(de_nhap({31: (2, "팔을 위로 올립니다. 다리를 옆으로 폅니다.", ["체조", "나라", "시간", "기분"]),
                            33: (4, "저는 형제가 두 명 있습니다. 무게가 많이 나갑니다.", ["형제", "나이", "날씨", "방학"])}))
        self.assertTrue(any((a, b) == (31, 33) and "quyển 2" in s for a, b, s in loi), loi)

    def test_dem_theo_so_tu_khac_nhau_khong_theo_so_lan(self):
        """Kỳ 96 câu 47 lặp 에어컨 7 lần: đếm theo lần xuất hiện cho ~70%, theo số từ khác nhau chỉ 1 từ."""
        words = [("에어컨", 47)] * 7 + [("집", 3), ("가다", 1), ("먹다", 1)]
        self.assertEqual(D.ty_le(words), 25.0)
        self.assertEqual(D.ty_le([("xx", 99), ("집", 3)]), 0.0)           # ngoài kho không tính (B1/B3 báo riêng)
        self.assertEqual(D.ty_le([]), 0.0)
        lap = "저는 에어컨을 삽니다. 에어컨이 좋습니다. 에어컨을 집에 놓습니다. 에어컨이 있습니다."
        loi = kiem(de_nhap({47: (1, lap, ["저는 에어컨을 삽니다.", "저는 에어컨이 좋습니다.", "저는 에어컨을 놓습니다.", "저는 에어컨이 없습니다."])}))
        self.assertFalse([x for x in loi if (x[0], x[1]) == (31, 48)], loi)

    def test_phuong_an_43_48_qua_dai(self):
        # trung bình 18,3 chữ Hàn, vượt ngưỡng 15,5 (nâng từ 15,0 ngày 2026-12-23)
        dai = ["저는 어제 친구와 같이 영화를 보고 저녁을 먹었습니다.", "친구는 어제 저와 함께 집에 갔지만 책은 읽지 않았습니다.", "저는 어제 책을 읽고 일찍 집에 돌아갔습니다.", "영화가 아주 재미없어서 일찍 집에 갔습니다."]
        self.assertGreater(sum(len(N1.hg(x)) for x in dai) / 4, D.PHUONG_AN_43_48_TB + 1)
        ngan = ["저는 영화를 봤습니다.", "친구는 집에 갔습니다.", "저는 책을 읽었습니다.", "영화가 재미없었습니다."]
        self.assertEqual([x for x in kiem(de_nhap({n: (DAT[n][0], DAT[n][1], ngan) for n in range(43, 49)})) if (x[0], x[1]) == (43, 48)], [])
        loi = kiem(de_nhap({n: (DAT[n][0], DAT[n][1], dai) for n in range(43, 49)}))
        self.assertTrue(any((a, b) == (43, 48) and "phương án" in s for a, b, s in loi), loi)

    def test_nhom_chua_viet_du_thi_bo_qua_so_do_nhom(self):
        # thiếu câu 39 và 48: không kiểm cơ cấu 34–39 và các số đo gộp
        self.assertEqual(kiem(de_nhap(bo=(39, 48))), [])

    def test_pham_vi_cau_loc_loi(self):
        text = de_nhap({32: (4, "제 방에는 빛이 잘 들어옵니다. 밤에도 불이 밝습니다.", ["색", "소리", "가격", "빛"])})
        self.assertTrue(kiem(text, (31, 33)))
        self.assertEqual([x for x in kiem(text, (40, 48)) if x[0] <= 33 and x[1] <= 33], [])

    def test_loai_tu_trong_ngu_canh(self):
        for stem, ans, loai in (("저는 학생입니다. 친구( ) 학생입니다.", "도", "trợ từ"), ("( )에 갑니다. 소포를 보냅니다.", "우체국", "danh từ"),
                                ("저는 사과 주스를 좋아합니다. 그래서 ( )마십니다.", "자주", "phó từ"), ("우리는 ( ) 만났습니다. 인사를 했습니다.", "처음", "phó từ"),
                                ("머리가 ( ). 그래서 약을 먹습니다.", "아픕니다", "tính từ"), ("시험이 ( ). 그래서 잘 봤습니다.", "쉬웠습니다", "tính từ"),
                                ("친구들을 ( ).", "초대했습니다", "động từ"), ("언니는 춤을 배웠습니다. 춤을 잘 ( ).", "춥니다", "động từ")):
            self.assertEqual(D.loai_tu(stem, ans)[0], loai, ans)

    def test_de_that_khong_bi_chan(self):
        """4 kỳ thật phải đạt: phương án 31–33 thuộc bảng C, từ quyển 2 trở đi trong ngưỡng, phương án 43–48 không quá dài.
        (Cơ cấu 34–39 kiểm bằng câu tự soạn ở trên; stem 34–39 của dữ liệu đề thật còn lỗi OCR nên không đưa đáp án vào đây.)"""
        p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_items.jsonl")
        if not os.path.exists(p):
            self.skipTest("thiếu dữ liệu đề thật")
        de = {}
        with open(p, encoding="utf-8") as fh:
            for l in fh:
                r = json.loads(l)
                if 31 <= r["q"] <= 48:
                    de.setdefault(r["ky"], {})[r["q"]] = dict(dap=None, stem=" ".join((r["passage"] + " " + r["stem"]).split()),
                                                              pa={i + 1: o for i, o in enumerate(r["options"])})
        ds = N1.doc_danh_sach()
        self.assertEqual(len(de), 4)
        for ky, d in de.items():
            self.assertEqual(D.kiem(d, ds), [], ky)


def de_dai(he_so=1.0, cho={}, pa_trong=None):
    """Đề 49–70 giả: độ dài mỗi câu = trung bình bảng × hệ số (cho: {câu: hệ số riêng}); pa_trong: {câu: [4 phương án ㉠]}."""
    tb = D.doc_bang_doan()
    mau_cum = ["책을 읽고 쉽니다", "잠을 자고 싶습니다", "일을 하기 시작합니다", "밥을 먹으러 갑니다"]
    de2 = {n: dict(dai=int(round(v * cho.get(n, he_so))), pa=list(mau_cum)) for n, v in tb.items()}
    for n, pa in (pa_trong or {}).items():
        de2[n]["pa"] = pa
    return de2


LT_PA = ["그리고", "그래서", "그러면", "하지만"]
VT_PA = ["먹지만", "먹거나", "먹는 데", "먹으면"]


class TestDoanDoc(unittest.TestCase):
    def test_bang_doan_doc_duoc(self):
        tb = D.doc_bang_doan()
        self.assertEqual(sorted(tb), [q for q in range(49, 71) if q not in (63, 64)])
        self.assertTrue(all(70 < v < 200 for v in tb.values()), tb)
        self.assertTrue(60 < tb[57] < 100 and 100 < tb[69] < 200)

    def test_loai_cho_trong(self):
        self.assertEqual(D.loai_cho_trong(LT_PA), "liên từ")
        self.assertEqual(D.loai_cho_trong(VT_PA), "vĩ tố")
        self.assertEqual(D.loai_cho_trong(["마음이 편할 때", "힘든 일을 할 때", "친구가 생길 때", "어떤 것을 선택할 때"]), "cụm")
        self.assertEqual(D.loai_cho_trong(["졸업해도", "졸업하거나", "졸업하고 나서", "졸업하게 되면"]), "vĩ tố")   # 4 phương án chung 졸업하

    def test_bang_trung_binh_khong_loi_do_dai(self):
        tb = D.doc_bang_doan()
        pa = {49: LT_PA, 51: VT_PA}     # 6 cụm + 1 liên từ + 1 vĩ tố: đúng cơ cấu đề thật
        self.assertEqual(D.kiem_doan(de_dai(1.0, pa_trong=pa), tb), [])
        self.assertEqual(D.kiem_doan(de_dai(1.08, pa_trong=pa), tb), [])         # thật: tới 1,10 so với 7 kỳ còn lại

    def test_tung_cau_qua_1_30_bi_chan(self):
        tb = D.doc_bang_doan()
        loi = D.kiem_doan(de_dai(1.0, {59: 1.40}, {49: LT_PA, 51: VT_PA}), tb)
        self.assertTrue(any((a, b) == (59, 59) and "1,30" in s.replace(".", ",") for a, b, s in loi), loi)
        self.assertFalse([x for x in loi if x[0] != 59], loi)

    def test_gop_vuot_nguong_bi_chan(self):
        tb = D.doc_bang_doan()
        loi = D.kiem_doan(de_dai(1.20, pa_trong={49: LT_PA, 51: VT_PA}), tb)
        self.assertTrue(any("gộp" in s and b > a for a, b, s in loi), loi)
        self.assertEqual(D.nguong_gop(8), 1.15)
        self.assertEqual(D.nguong_gop(12), 1.12)

    def test_it_cau_thi_khong_kiem_gop(self):
        tb = D.doc_bang_doan()
        de2 = {n: q for n, q in de_dai(1.25).items() if n <= 54}            # 6 câu, mỗi câu 1,25 × nhưng dưới 1,30: chưa kiểm gộp
        self.assertEqual([x for x in D.kiem_doan(de2, tb) if "gộp" in x[2]], [])

    def test_co_cau_cho_trong_8_cum_bi_chan(self):
        tb = D.doc_bang_doan()
        loi = D.kiem_doan(de_dai(1.0), tb)                                    # cả 8 chỗ là cụm
        self.assertTrue(any("cơ cấu" in s and "cụm 8" in s for _, _, s in loi), loi)
        loi = D.kiem_doan(de_dai(1.0, pa_trong={49: LT_PA, 51: LT_PA, 53: LT_PA}), tb)     # 3 liên từ
        self.assertTrue(any("liên từ 3" in s for _, _, s in loi), loi)
        loi = D.kiem_doan(de_dai(1.0, pa_trong={n: VT_PA for n in (49, 51, 53, 55, 61)} | {65: LT_PA}), tb)   # 5 vĩ tố
        self.assertTrue(any("vĩ tố 5" in s for _, _, s in loi), loi)
        loi = D.kiem_doan(de_dai(1.0, pa_trong={n: VT_PA for n in (49, 51, 53)} | {61: LT_PA}), tb)     # 3 vĩ tố + 1 liên từ + 4 cụm: hợp lệ (biên dưới của cụm)
        self.assertEqual([x for x in loi if "cơ cấu" in x[2]], [], loi)
        loi = D.kiem_doan(de_dai(1.0, pa_trong={n: VT_PA for n in (49, 51, 53, 55)} | {61: LT_PA}), tb)     # 4 vĩ tố + 1 liên từ: chỉ còn 3 cụm, ngoài 4–7
        self.assertTrue(any("cụm 3" in s for _, _, s in loi), loi)
        loi = D.kiem_doan(de_dai(1.0, pa_trong={n: VT_PA for n in (49, 51, 53, 55, 61)} | {65: LT_PA, 67: LT_PA}), tb)   # 2 liên từ
        self.assertTrue(any("liên từ 2" in s for _, _, s in loi), loi)

    def test_khong_co_lien_tu_chi_ghi_chu(self):
        """Kỳ 96 thật không có liên từ nào nên không thể chặn; chỉ ghi chú (đề thật 7/8 kỳ có đúng 1)."""
        tb = D.doc_bang_doan()
        khong = de_dai(1.0, pa_trong={49: VT_PA, 51: VT_PA})
        self.assertEqual([x for x in D.kiem_doan(khong, tb) if "cơ cấu" in x[2]], [])
        self.assertTrue(any("liên từ" in s for _, s in D.ghi_chu_doan(khong)))
        co = de_dai(1.0, pa_trong={49: LT_PA, 51: VT_PA})
        self.assertEqual(D.ghi_chu_doan(co), [])
        self.assertEqual(D.ghi_chu_doan({n: q for n, q in co.items() if n < 60}), [])      # chưa đủ 8 chỗ

    def test_goc_mot_am_tiet_la_vi_to(self):
        self.assertEqual(D.loai_cho_trong(["씻어서", "씻지만", "씻거나", "씻는데"]), "vĩ tố")
        self.assertEqual(D.loai_cho_trong(["가게", "가서", "가거나", "가면서"]), "vĩ tố")
        self.assertEqual(D.loai_cho_trong(["책을 읽고", "잠을 자고", "일을 하고", "밥을 먹고"]), "cụm")      # không chung âm tiết đầu

    def test_pham_vi_cau_loc_loi(self):
        tb = D.doc_bang_doan()
        de2 = de_dai(1.0, {59: 1.40}, {49: LT_PA, 51: VT_PA})
        self.assertTrue(D.kiem_doan(de2, tb, (59, 60)))
        self.assertEqual(D.kiem_doan(de2, tb, (49, 52)), [])

    def test_doc_de_dai_tinh_doan_chung_cong_cau_hoi(self):
        text = ("## Nhóm 49–50\n\n**Câu lệnh:** 다음을 읽고 물음에 답하십시오.\n\n저는 매일 아침 일찍 일어납니다. ( ㉠ ) 운동을 합니다.\n\n\n"
                "### câu 49 (2점; vừa; đáp án ①)\n\n㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.\n\n① 그리고   ② 그래서   ③ 그러면   ④ 하지만\n\nNhiễu: x\n\n"
                "### câu 50 (2점; vừa; đáp án ②)\n\n윗글의 내용과 같은 것을 고르십시오.\n\n① 가나   ② 다라   ③ 마바   ④ 사아\n\n")
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "de-nhap.md")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(text)
            de2 = D.doc_de_dai(p)
        doan = len([c for c in "저는 매일 아침 일찍 일어납니다. 운동을 합니다." if "가" <= c <= "힣"])
        cau49 = len([c for c in "㉠에 들어갈 말로 가장 알맞은 것을 고르십시오." if "가" <= c <= "힣"])
        cau50 = len([c for c in "윗글의 내용과 같은 것을 고르십시오." if "가" <= c <= "힣"])
        self.assertEqual((de2[49]["dai"], de2[50]["dai"]), (doan + cau49, doan + cau50))
        self.assertEqual(de2[49]["pa"], ["그리고", "그래서", "그러면", "하지만"])

    def test_thuc_te_bo_sung_dat(self):
        """4 kỳ thật có dữ liệu bổ sung phải qua luật (kiểm chứng ngoài mẫu đã chạy bằng b5_kiem_chung_de_that.py --on-dinh)."""
        import b5_kiem_chung_de_that as K
        R = K.doan_that(os.path.join(ROOT, "exams", "pbt", "_text", "TOPIK_I"))
        tb = D.doc_bang_doan()
        ky = [k for k in R if all(q in R[k] for q in tb)]
        if len(ky) < 4:
            self.skipTest("thiếu dữ liệu đề thật bổ sung")
        for k in ky:
            de2 = {q: dict(dai=int(R[k][q]), pa=["a", "b", "c", "d"]) for q in tb}
            self.assertEqual([x for x in D.kiem_doan(de2, tb) if "cơ cấu" not in x[2]], [], k)


class TestChongTrungDoc(unittest.TestCase):
    def _so(self, ma_moi, n=34):
        tmp = tempfile.mkdtemp()
        for ma in ("PBT-T1-0050", "PBT-T1-0051", ma_moi):
            os.makedirs(os.path.join(tmp, ma))
            with open(os.path.join(tmp, ma, "de-nhap.md"), "w", encoding="utf-8") as fh:
                fh.write("## Nhóm 34–39\n\n" + cau(n, 4, "( )에 갑니다. 소포를 보냅니다.", ["극장", "식당", "도서관", "우체국"]) + "## Hết\n")
        return tmp

    def test_da_dung_mien_cau_31_39_tu_0088(self):
        for ma, ky_vong in (("PBT-T1-0088", 0), ("PBT-T1-0087", 1)):
            r = subprocess.run([sys.executable, os.path.join(SC, "b1_da_dung.py"), "kiem", ma, "--so-de", self._so(ma)], capture_output=True, text=True)
            self.assertEqual(r.returncode, ky_vong, ma + r.stdout + r.stderr)

    def test_da_dung_van_chan_cau_40_tro_di(self):
        tmp = self._so("PBT-T1-0088", n=44)
        for ma in ("PBT-T1-0050", "PBT-T1-0051", "PBT-T1-0088"):
            with open(os.path.join(tmp, ma, "de-nhap.md"), "w", encoding="utf-8") as fh:
                fh.write("## Nhóm 43–45\n\n" + cau(44, 4, "저는 학생입니다.", ["가", "나", "다", "우체국"]) + "## Hết\n")
        r = subprocess.run([sys.executable, os.path.join(SC, "b1_da_dung.py"), "kiem", "PBT-T1-0088", "--so-de", tmp], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_j1_cau_31_39_chi_tinh_khi_gan_y_het(self):
        tmp = self._so("PBT-T1-0088")
        subprocess.run([sys.executable, os.path.join(SC, "b5_check_similar.py"), "PBT-T1-0088", "--so-de", tmp, "--nguong", "0.3"], capture_output=True, text=True)
        with open(os.path.join(tmp, "PBT-T1-0088", "bao-cao-cung-y.md"), encoding="utf-8") as fh:
            self.assertIn("Cặp nghi ngờ: 1", fh.read())      # câu y hệt đề cũ (>= 0,85) vẫn bị bắt


class TestDoDaiNhom(unittest.TestCase):
    def test_t1_lay_muc_trung_binh_lam_tron_xuong(self):
        self.assertEqual([BF.muc_nhom(m, "1") for m in (["dễ", "khó"], ["vừa", "khó"], ["dễ", "vừa"], ["khó", "khó"], ["dễ", "dễ"])],
                         ["vừa", "vừa", "dễ", "khó", "dễ"])

    def test_t2_van_lay_muc_cao_nhat(self):
        self.assertEqual([BF.muc_nhom(m, "2") for m in (["dễ", "khó"], ["dễ", "vừa"], ["vừa", "vừa"])], ["khó", "vừa", "vừa"])


if __name__ == "__main__":
    unittest.main()

"""Kiểm thử khuôn đề thật Nghe TOPIK I (D10, người dùng duyệt 2026-12-18): b5_check_nghe_t1 và các chỗ nới chống trùng."""
import json, os, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SC = os.path.join(ROOT, "skill", "scripts")
sys.path.insert(0, SC)
import b5_check_nghe_t1 as C  # noqa: E402

NUM = "①②③④"


def cau(n, dap, luot, pa):
    v = "\n".join(f"{a} : {b}" for a, b in luot)
    return (f"### câu {n} (3점; vừa; đáp án {NUM[dap - 1]})\n\n```\n[VOICE | câu {n}]\n{v}\n```\n\n"
            + "   ".join(f"{NUM[i]} {x}" for i, x in enumerate(pa)) + "\n\nNhiễu: A1 ①.\nGiải thích: x.\n\n")


DAT = {  # câu đạt khuôn, lấy theo đúng kiểu đề thật
    1: (2, [("여자", "사람이 많아요?"), ("남자", "____")], ["네, 사람이에요.", "네, 사람이 많아요.", "아니요, 사람이 좋아요.", "아니요, 사람이 있어요."]),
    2: (4, [("남자", "주스를 마셔요?"), ("여자", "____")], ["네, 주스가 없어요.", "아니요, 주스를 좋아해요.", "네, 주스가 아니에요.", "아니요, 주스를 안 마셔요."]),
    3: (1, [("남자", "언제 친구를 만나요?"), ("여자", "____")], ["내일 만나요.", "교실에서 만나요.", "학생을 만나요.", "동생하고 만나요."]),
    4: (3, [("남자", "집에 어떻게 가요?"), ("여자", "____")], ["지금 가요.", "학교에 가요.", "버스로 가요.", "선생님이 가요."]),
    5: (4, [("여자", "처음 뵙겠습니다."), ("남자", "____")], ["잘 먹겠습니다.", "잘 지냈습니다.", "정말 오랜만입니다.", "만나서 반갑습니다."]),
    6: (3, [("여자", "민수 씨, 잘 가요."), ("남자", "____")], ["잘 지냈어요.", "어서 오세요.", "네, 안녕히 계세요.", "네, 오랜만이에요."]),
    7: (1, [("남자", "여기 김밥 하나하고 라면 하나 주세요."), ("여자", "네, 알겠습니다.")], ["식당", "꽃집", "극장", "약국"]),
    8: (2, [("여자", "어떻게 오셨어요?"), ("남자", "통장을 만들고 싶어요.")], ["시장", "은행", "기차역", "운동장"]),
    9: (4, [("여자", "이거 한국 돈으로 바꾸고 싶어요."), ("남자", "얼마나 바꿔 드릴까요?")], ["극장", "식당", "미술관", "은행"]),
    10: (2, [("남자", "요리책은 어디에 있어요?"), ("여자", "2층에 있습니다, 손님.")], ["약국", "서점", "사진관", "운동장"]),
    11: (1, [("남자", "안녕하세요? 김준호입니다."), ("여자", "반갑습니다. 저는 이지영입니다.")], ["이름", "가족", "직업", "생일"]),
    12: (2, [("여자", "수박을 좋아하세요?"), ("남자", "네, 수박도 좋아하지만 포도가 더 좋아요.")], ["채소", "과일", "과자", "고기"]),
    13: (3, [("남자", "바람이 많이 불어요."), ("여자", "네. 비도 올 것 같아요.")], ["기분", "계획", "날씨", "시간"]),
    14: (4, [("남자", "서울에서 태어났어요?"), ("여자", "아니요, 부산에서요.")], ["나라", "휴일", "여행", "고향"]),
    22: (3, [("남자", "운전해서 다니는 게 편하지 않아요?"), ("여자", "아니요. 길이 막혀서 지하철을 타는 게 편해요.")],
         ["운전 연습을 많이 해야 합니다.", "피곤할 때는 운전을 하면 안 됩니다.", "지하철로 회사에 가는 것이 더 좋습니다.", "회사에서 지하철역이 가까워서 좋습니다."]),
    29: (4, [("여자", "책이 인기가 많습니다."), ("남자", "호텔에서 일했는데 손님들이 질문을 많이 했어요.")],
         ["글을 쓰는 것을 좋아해서", "특별한 이야기를 쓰고 싶어서", "책이 인기가 있어서", "생활 모습을 소개하고 싶어서"]),
}


def de_nhap(over=None):
    d = dict(DAT)
    d.update(over or {})
    return "## Nhóm 1–4\n\n" + "".join(cau(n, *d[n]) for n in sorted(d)) + "## Hết\n"


def kiem(text, ghi_chu=False):
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "de-nhap.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        de, ds = C.doc_de(p), C.doc_danh_sach()
        return C.ghi_chu(de, ds) if ghi_chu else C.kiem(de, ds)


class TestKhuon(unittest.TestCase):
    def test_ap_dung_tu_0088(self):
        self.assertFalse(C.ap_dung("PBT-T1-0087"))
        self.assertTrue(C.ap_dung("PBT-T1-0088"))
        self.assertFalse(C.ap_dung("PBT-T2-0100"))

    def test_de_dung_khuon_dat(self):
        self.assertEqual(kiem(de_nhap()), [])

    def test_cau_1_2_tu_nghi_van_bi_chan(self):
        loi = kiem(de_nhap({1: (2, [("남자", "이 중에 어떤 것이 제일 싸요?"), ("여자", "____")],
                                ["맛이 아주 좋아요.", "끝에 있는 작은 거예요.", "제 회사예요.", "작년에 만들었어요."])}))
        self.assertTrue(any(n == 1 and "có/không" in s for n, s in loi))
        self.assertTrue(any(n == 1 and "제일" in s for n, s in loi))
        self.assertTrue(any(n == 1 and "네," in s for n, s in loi))

    def test_cau_3_4_phai_co_tu_nghi_van(self):
        loi = kiem(de_nhap({3: (1, [("남자", "친구를 만나요?"), ("여자", "____")], ["네, 만나요.", "아니요.", "네.", "아니요, 안 만나요."])}))
        self.assertTrue(any(n == 3 and "nghi vấn" in s for n, s in loi))

    def test_cau_5_6_cau_dap_theo_noi_dung_bi_chan(self):
        loi = kiem(de_nhap({5: (2, [("남자", "방에 들어가도 될까요? 잠깐 이야기하고 싶어요."), ("여자", "____")],
                                ["아니요, 안 추워요.", "네, 들어오셔도 돼요.", "벌써 먹었어요.", "안녕히 가세요."])}))
        self.assertTrue(any(n == 5 and "MỘT câu" in s for n, s in loi))
        self.assertTrue(any(n == 5 and "bảng A" in s for n, s in loi))

    def test_cau_7_10_dia_diem_hiem_va_thieu_tu_khoa(self):
        loi = kiem(de_nhap({8: (4, [("남자", "창문이 없어서 좀 어둡네요."), ("여자", "지하 일 층이에요.")], ["운동장", "공원", "극장", "지하실"])}))
        self.assertTrue(any(n == 8 and "bảng B" in s for n, s in loi))
        # thiếu từ khóa gợi ý chỉ là GHI CHÚ (kiểm chứng ngoài mẫu 2026-12-23): không chặn, nhưng vẫn nêu cho người duyệt
        text = de_nhap({7: (1, [("남자", "약속 시간이 언제예요?"), ("여자", "세 시예요.")], ["약국", "꽃집", "극장", "식당"])})
        self.assertFalse([x for x in kiem(text) if x[0] == 7], kiem(text))
        self.assertTrue(any(n == 7 and "từ khóa" in s for n, s in kiem(text, True)), kiem(text, True))   # 약 trong 약속 không tính

    def test_tu_khoa_theo_do_vat_cua_de_that(self):
        """Kỳ 83: 오렌지 → 시장, 구두 → 백화점; nhiễu 학교, 가구점 có ở đề thật."""
        text = de_nhap({7: (4, [("남자", "어서 오세요. 뭘 드릴까요?"), ("여자", "오렌지 열 개 주세요.")], ["꽃집", "극장", "학교", "시장"]),
                        9: (1, [("남자", "이 구두를 신어 보고 싶어요."), ("여자", "네. 이쪽으로 오세요.")], ["백화점", "여행사", "우체국", "박물관"]),
                        10: (3, [("여자", "이 운동화 신어 봐도 돼요?"), ("남자", "네. 이쪽에 앉아서 신어 보세요.")], ["가구점", "여행사", "신발 가게", "안경 가게"])})
        self.assertEqual([x for x in kiem(text) if x[0] in (7, 9, 10)], [])
        self.assertEqual([x for x in kiem(text, True) if x[0] in (7, 9)], [])

    def test_cau_xa_giao_co_tien_to_ne_va_yeu_bo_sung(self):
        """Kỳ 91 câu 6: "여보세요." (dấu chấm) và các phương án mở bằng "네, " vẫn là câu xã giao hợp lệ."""
        loi = kiem(de_nhap({6: (4, [("여자", "여보세요. 수미 씨 좀 바꿔 주세요."), ("남자", "____")],
                                ["네, 어서 오세요.", "네, 잘 다녀오세요.", "네, 안녕히 주무세요.", "네, 잠깐만 기다리세요."])}))
        self.assertEqual([x for x in loi if x[0] == 6], [])
        loi = kiem(de_nhap({5: (3, [("남자", "안녕히 가세요."), ("여자", "____")], ["네, 들어오세요.", "네, 오랜만이에요.", "네, 안녕히 계세요.", "네, 여기 앉으세요."])}))
        self.assertEqual([x for x in loi if x[0] == 5], [])
        # vẫn chặn câu đáp theo nội dung dù có "네, "
        loi = kiem(de_nhap({5: (2, [("남자", "방에 들어가도 될까요?"), ("여자", "____")], ["아니요, 안 추워요.", "네, 들어오셔도 돼요.", "벌써 먹었어요.", "안녕히 가세요."])}))
        self.assertTrue(any(x[0] == 5 and "bảng A" in x[1] for x in loi), loi)

    def test_cau_hoi_mot_tu_lap_danh_tu(self):
        """Kỳ 91 câu 1: "학생이에요?" chỉ có một từ."""
        ok = (2, [("남자", "학생이에요?"), ("여자", "____")], ["네, 학생이에요.", "네, 학생이 없어요.", "아니요, 학생이 와요.", "아니요, 학생이 좋아요."])
        self.assertEqual([x for x in kiem(de_nhap({1: ok})) if x[0] == 1], [])
        # kỳ 83 câu 2: danh từ một âm tiết, trợ từ đổi giữa các phương án (책을 / 책이)
        tro = (4, [("여자", "책을 읽어요?"), ("남자", "____")], ["네. 책을 싫어해요.", "네. 책이 아니에요.", "아니요. 책이 있어요.", "아니요. 책을 안 읽어요."])
        self.assertEqual([x for x in kiem(de_nhap({2: tro})) if x[0] == 2], [])
        xau = (2, [("남자", "학생이에요?"), ("여자", "____")], ["네, 맞아요.", "네, 그래요.", "아니요, 아니에요.", "아니요, 몰라요."])
        self.assertTrue(any(x[0] == 1 and "danh từ" in x[1] for x in kiem(de_nhap({1: xau}))))

    def test_nhieu_ngoai_bang_chi_ghi_chu_dap_an_ngoai_bang_bi_chan(self):
        """Đề thật có nhiễu ngoài bảng (bảng bỏ sót 7,7% phương án ở kỳ mới): nhiễu chỉ ghi chú, đáp án đúng ngoài bảng vẫn chặn."""
        text = de_nhap({8: (2, [("여자", "어떻게 오셨어요?"), ("남자", "통장을 만들고 싶어요.")], ["시장", "은행", "기차역", "빨래방"]),
                        5: (3, [("남자", "수미 씨, 연필 좀 주세요."), ("여자", "____")], ["괜찮아요.", "반가워요.", "여기 있어요.", "산책해요."]),
                        13: (3, [("남자", "바람이 많이 불어요."), ("여자", "네. 비도 올 것 같아요.")], ["기분", "계획", "날씨", "취업"])})
        self.assertEqual([x for x in kiem(text) if x[0] in (5, 8, 13)], [])
        notes = kiem(text, True)
        for n, w in ((8, "빨래방"), (5, "산책해요"), (13, "취업")):
            self.assertTrue(any(x[0] == n and w in x[1] and "nhiễu" in x[1] for x in notes), (n, notes))
        xau = de_nhap({8: (4, [("여자", "어떻게 오셨어요?"), ("남자", "통장을 만들고 싶어요.")], ["시장", "은행", "기차역", "빨래방"])})
        self.assertTrue(any(x[0] == 8 and "đáp án đúng" in x[1] and "bảng B" in x[1] for x in kiem(xau)))

    def test_cau_11_14_dap_an_la_tu_vua_nghe(self):
        loi = kiem(de_nhap({11: (3, [("남자", "이 필통은 어디에 놓아요?"), ("여자", "필통은 저 안에 놓아요.")], ["가방", "시계", "필통", "책상"])}))
        self.assertTrue(any(n == 11 and "bảng C" in s for n, s in loi))
        self.assertTrue(any(n == 11 and "nguyên văn" in s for n, s in loi))

    def test_cau_22_24_va_29_30(self):
        loi = kiem(de_nhap({22: (3, [("남자", "아이가 만화책만 읽어요."), ("여자", "쉬운 책을 같이 보여 주면 어떨까요? 아이가 스스로 읽을 거예요.")],
                                 ["가", "나", "다", "라"]),
                            29: (1, [("남자", "아침 아홉 시와 오후 한 시 기차에만 있습니다. 여섯 살 이하는 쌉니다."),
                                     ("여자", "아이는 다섯 살이고 셋째 주 토요일에 가요.")], ["가", "나", "다", "라"])}))
        self.assertTrue(any(n == 22 and "어떨까요" in s for n, s in loi))
        self.assertTrue(any(n == 29 and "con số" in s for n, s in loi))

    def test_ibeon_khong_phai_con_so(self):
        """Kỳ 83 và 96 câu 29 có "이번" (lần này): không tính là số 2 + đơn vị 번."""
        d = de_nhap({29: (1, [("여자", "이번에 시장에 대한 책도 쓰셨지요?"), ("남자", "네. 지난 10년 동안 이 방송을 했습니다. 이번 책은 다섯 권입니다.")], ["가", "나", "다", "라"])})
        self.assertEqual([x for x in kiem(d) if x[0] == 29], [])          # 10년, 다섯 권: 2 số
        d = de_nhap({29: (1, [("여자", "한 시에 만나요. 열 명이 와요."), ("남자", "네. 삼십 분 전에 가요. 이천 원이에요. 두 시간 걸려요.")], ["가", "나", "다", "라"])})
        self.assertTrue(any(x[0] == 29 and "con số" in x[1] for x in kiem(d)))

    def test_tu_khoa_goc_dong_tu(self):
        self.assertTrue(C.co_tu_khoa("돈을 바꾸다", "돈을 바꿔 주세요"))
        self.assertTrue(C.co_tu_khoa("약", "약을 드세요"))
        self.assertFalse(C.co_tu_khoa("약", "약속이 있어요"))

    def test_de_that_khong_bi_chan(self):
        """4 kỳ thật phải đạt khuôn (câu 1–6 không cần đáp án; 7–14 chỉ kiểm danh sách phương án)."""
        p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_items.jsonl")
        if not os.path.exists(p):
            self.skipTest("thiếu dữ liệu đề thật")
        de = {}
        for l in open(p, encoding="utf-8"):
            r = json.loads(l)
            if r["q"] > 30:
                continue
            txt = r["passage"] + " " + r["stem"] if r["q"] <= 24 or r["q"] == 29 else r["passage"]
            luot = [(a, b.strip()) for a, b in re.findall(r"(남자|여자)\s*:\s*(.*?)(?=(?:남자|여자)\s*:|$)", txt)]
            de.setdefault(r["ky"], {})[r["q"]] = dict(dap=None, luot=luot, pa={i + 1: o for i, o in enumerate(r["options"])})
        ds = C.doc_danh_sach()
        for ky, d in de.items():
            self.assertEqual(C.kiem(d, ds), [], ky)


class TestChongTrung(unittest.TestCase):
    def _so(self, ma_moi):
        """Sổ đề tạm: một đề cũ và đề mới cùng đáp án câu 8 (은행), lời thoại khác."""
        tmp = tempfile.mkdtemp()
        for ma, loi in (("PBT-T1-0050", [("여자", "어떻게 오셨어요?"), ("남자", "통장을 만들고 싶어요.")]),
                        ("PBT-T1-0051", [("남자", "돈을 찾고 싶어요."), ("여자", "통장을 주세요.")]),
                        (ma_moi, [("여자", "통장을 새로 만들고 싶어요."), ("남자", "여기 이름을 써 주세요.")])):
            os.makedirs(os.path.join(tmp, ma))
            open(os.path.join(tmp, ma, "de-nhap.md"), "w", encoding="utf-8").write(
                "## Nhóm 7–10\n\n" + cau(8, 2, loi, ["시장", "은행", "기차역", "운동장"]) + "## Hết\n")
        return tmp

    def test_da_dung_mien_cau_1_14_tu_0088(self):
        for ma, ky_vong in (("PBT-T1-0088", 0), ("PBT-T1-0087", 1)):
            tmp = self._so(ma)
            r = subprocess.run([sys.executable, os.path.join(SC, "b1_da_dung.py"), "kiem", ma, "--so-de", tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, ky_vong, ma + r.stdout + r.stderr)

    def test_j1_cau_1_14_chi_tinh_khi_gan_y_het(self):
        tmp = self._so("PBT-T1-0088")
        subprocess.run([sys.executable, os.path.join(SC, "b5_check_similar.py"), "PBT-T1-0088", "--so-de", tmp,
                        "--nguong", "0.3"], capture_output=True, text=True)
        rep = open(os.path.join(tmp, "PBT-T1-0088", "bao-cao-cung-y.md"), encoding="utf-8").read()
        self.assertNotIn("### câu 8", rep)

    def test_goi_doc_co_danh_sach(self):
        import b4_goi_doc as G
        nhan = [x[0] for x in G.danh_sach_nguon("PBT-T1-0088", "nghe", tempfile.mkdtemp())]
        self.assertIn("design-guide/pbt/topik1-nghe-dap-an.md", nhan)
        nhan = [x[0] for x in G.danh_sach_nguon("PBT-T1-0088", "doc", tempfile.mkdtemp())]
        self.assertIn("design-guide/pbt/topik1-nghe-dap-an.md", nhan)      # bảng C dùng cho Đọc 31–33
        nhan = [x[0] for x in G.danh_sach_nguon("PBT-T2-0088", "doc-a", tempfile.mkdtemp())]
        self.assertNotIn("design-guide/pbt/topik1-nghe-dap-an.md", nhan)


if __name__ == "__main__":
    unittest.main()

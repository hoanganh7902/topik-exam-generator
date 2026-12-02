#!/usr/bin/env python3
"""A2f - Lap bang khung danh gia TOPIK II (cau 1-50 Nghe, 1-50 Doc, 51-54 Viet) tu trang anh 평가틀 da doc truc tiep.

Chay: python3 a2f_make_frame_topik2.py <thu_muc_project>
Ghi : reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-II.tsv
      cot: phan, cau, diem, muc_tieu_danh_gia, loai_cau, muc_tieu_vi, loai_cau_vi
Doi chieu diem Nghe/Doc voi do that (standard/pbt/_work/topik_ii_points.tsv).
"""
import csv
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
OUT = ROOT / "reference-docs" / "item-design-docs-topik" / "_text" / "khung-danh-gia_TOPIK-II.tsv"

SRC_N = {"대화": "hội thoại", "뉴스": "bản tin", "안내/공지": "thông báo", "뉴스/보도": "tin tức", "인터뷰": "phỏng vấn",
         "토론": "tranh luận", "강연": "bài giảng", "공식적인 인사말": "lời chào chính thức", "교양 프로그램": "chương trình giáo dưỡng",
         "대담": "đối thoại chuyên đề", "다큐멘터리": "phim tài liệu"}
OBJ = {"담화 상황을 추론": "suy luận tình huống", "세부 내용을 파악": "nắm chi tiết", "다음에 이어질 말을 파악": "nắm câu nói tiếp theo",
       "대화 참여자의 이어질 행동을 추론": "suy luận hành động tiếp theo của người tham gia", "중심 생각을 추론": "suy luận ý chính",
       "중심 내용을 추론": "suy luận ý chính", "화자의 의도나 목적을 추론": "suy luận ý đồ hoặc mục đích của người nói",
       "참여자에 대해 추론": "suy luận người tham gia", "화자의 태도나 말하는 방식을 추론": "suy luận thái độ và cách nói của người nói",
       "화제를 파악": "nắm chủ đề", "전/후에 올 내용을 추론": "suy luận nội dung trước hoặc sau"}
TYPE_N = {"일치하는 그림 고르기": "Chọn tranh khớp", "일치하는 도표 고르기": "Chọn đồ thị khớp", "이어지는 말 고르기": "Chọn câu nói tiếp theo",
          "알맞은 행동 고르기": "Chọn hành động phù hợp", "일치하는 내용 고르기": "Chọn nội dung khớp", "중심 생각 고르기": "Chọn ý chính",
          "중심 내용 고르기": "Chọn ý chính", "담화 상황 고르기": "Chọn tình huống", "화자의 의도/목적 고르기": "Chọn ý đồ/mục đích của người nói",
          "담화 참여자 고르기": "Chọn người tham gia", "화자의 태도/말하는 방식 고르기": "Chọn thái độ/cách nói của người nói",
          "화제 고르기": "Chọn chủ đề", "담화 전/후의 내용 고르기": "Chọn nội dung trước/sau hội thoại"}
SRC_D = {"짧은 서술문": "đoạn văn tả ngắn", "광고": "quảng cáo", "안내문": "thông báo", "도표": "bảng biểu", "기사문": "bài báo",
         "간단한 글": "đoạn văn ngắn", "글": "văn bản", "수필": "tùy bút", "신문 기사(제목)": "tiêu đề bài báo", "서평/감상문": "bài phê bình",
         "소설": "tiểu thuyết", "논설문": "bài nghị luận"}
OBJ_D = {"문맥을 파악": "nắm văn cảnh", "화제를 파악": "nắm chủ đề", "세부 내용을 파악": "nắm chi tiết", "글 단위 간의 관계를 추론": "suy luận quan hệ giữa các câu",
         "중심 내용을 추론": "suy luận ý chính", "인물의 태도나 심정을 추론": "suy luận thái độ hoặc tâm trạng nhân vật",
         "필자의 태도를 추론": "suy luận thái độ của người viết", "필자의 의도나 목적을 추론": "suy luận ý đồ hoặc mục đích của người viết"}
TYPE_D = {"빈칸에 알맞은 말 고르기": "Chọn từ/cụm điền chỗ trống", "의미가 비슷한 말 고르기": "Chọn từ gần nghĩa", "화제 고르기": "Chọn chủ đề",
          "일치하는 내용 고르기": "Chọn nội dung khớp", "알맞은 순서로 배열한 것 고르기": "Chọn thứ tự sắp xếp đúng", "중심 내용 고르기": "Chọn ý chính",
          "인물의 태도/심정 고르기": "Chọn thái độ/tâm trạng nhân vật", "문장이 들어갈 위치 고르기": "Chọn vị trí chèn câu", "필자의 태도 고르기": "Chọn thái độ của người viết",
          "필자의 의도/목적 고르기": "Chọn ý đồ/mục đích của người viết"}

rows = []


def nghe(qs, src, obj, typ):
    for q in qs:
        rows.append(("nghe", q, 2, f"{src}를 듣고 {obj}할 수 있다", typ, f"Nghe {SRC_N[src]}, {OBJ[obj]}", TYPE_N[typ]))


def doc(qs, src, obj, typ):
    for q in qs:
        rows.append(("doc", q, 2, f"{src}를 읽고 {obj}할 수 있다", typ, f"Đọc {SRC_D[src]}, {OBJ_D[obj]}", TYPE_D[typ]))


# ---- NGHE ----
nghe([1, 2], "대화", "담화 상황을 추론", "일치하는 그림 고르기")
nghe([3], "뉴스", "세부 내용을 파악", "일치하는 도표 고르기")
nghe(range(4, 9), "대화", "다음에 이어질 말을 파악", "이어지는 말 고르기")
nghe(range(9, 13), "대화", "대화 참여자의 이어질 행동을 추론", "알맞은 행동 고르기")
nghe([13], "대화", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([14], "안내/공지", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([15], "뉴스/보도", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([16], "인터뷰", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([17, 18, 19, 21], "대화", "중심 생각을 추론", "중심 생각 고르기")
nghe([20, 25], "인터뷰", "중심 생각을 추론", "중심 생각 고르기")
nghe([22, 24, 28], "대화", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([23], "대화", "담화 상황을 추론", "담화 상황 고르기")
nghe([26, 30], "인터뷰", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([27], "대화", "화자의 의도나 목적을 추론", "화자의 의도/목적 고르기")
nghe([29], "인터뷰", "참여자에 대해 추론", "담화 참여자 고르기")
nghe([31], "토론", "중심 생각을 추론", "중심 생각 고르기")
nghe([32], "토론", "화자의 태도나 말하는 방식을 추론", "화자의 태도/말하는 방식 고르기")
rows += [("nghe", 33, 2, "강연을 듣고 화제를 파악할 수 있다", "화제 고르기", "Nghe bài giảng, nắm chủ đề", "Chọn chủ đề")]
nghe([34, 42, 45, 49], "강연", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([35], "공식적인 인사말", "담화 상황을 추론", "담화 상황 고르기")
nghe([36], "공식적인 인사말", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([37], "교양 프로그램", "중심 생각을 추론", "중심 생각 고르기")
nghe([38], "교양 프로그램", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([39], "대담", "전/후에 올 내용을 추론", "담화 전/후의 내용 고르기")
nghe([40, 47], "대담", "세부 내용을 파악", "일치하는 내용 고르기")
nghe([41], "강연", "중심 내용을 추론", "중심 내용 고르기")
rows += [("nghe", 43, 2, "다큐멘터리를 듣고 화제를 파악할 수 있다", "화제 고르기", "Nghe phim tài liệu, nắm chủ đề", "Chọn chủ đề")]
rows += [("nghe", 44, 2, "다큐멘터리를 듣고 세부 내용을 파악할 수 있다", "일치하는 내용 고르기", "Nghe phim tài liệu, nắm chi tiết", "Chọn nội dung khớp")]
nghe([46, 50], "강연", "화자의 태도나 말하는 방식을 추론", "화자의 태도/말하는 방식 고르기")
nghe([48], "대담", "화자의 태도나 말하는 방식을 추론", "화자의 태도/말하는 방식 고르기")
# ---- DOC ----
doc([1, 2], "짧은 서술문", "문맥을 파악", "빈칸에 알맞은 말 고르기")
doc([3, 4], "짧은 서술문", "문맥을 파악", "의미가 비슷한 말 고르기")
doc([5, 6, 7], "광고", "화제를 파악", "화제 고르기")
doc([8], "안내문", "화제를 파악", "화제 고르기")
doc([9], "안내문", "세부 내용을 파악", "일치하는 내용 고르기")
doc([10], "도표", "세부 내용을 파악", "일치하는 내용 고르기")
doc([11, 12], "기사문", "세부 내용을 파악", "일치하는 내용 고르기")
doc([13, 14, 15], "간단한 글", "글 단위 간의 관계를 추론", "알맞은 순서로 배열한 것 고르기")
doc([16, 17, 18, 19, 21, 28, 29, 30, 31, 44], "글", "문맥을 파악", "빈칸에 알맞은 말 고르기")
doc([20, 35, 36, 37, 38, 45], "글", "중심 내용을 추론", "중심 내용 고르기")
doc([22, 32, 33, 34], "글", "세부 내용을 파악", "일치하는 내용 고르기")
doc([23], "수필", "인물의 태도나 심정을 추론", "인물의 태도/심정 고르기")
doc([24], "수필", "세부 내용을 파악", "일치하는 내용 고르기")
doc([25, 26, 27], "신문 기사(제목)", "중심 내용을 추론", "중심 내용 고르기")
doc([39, 40], "글", "글 단위 간의 관계를 추론", "문장이 들어갈 위치 고르기")
doc([41], "서평/감상문", "글 단위 간의 관계를 추론", "문장이 들어갈 위치 고르기")
doc([42], "소설", "인물의 태도나 심정을 추론", "인물의 태도/심정 고르기")
doc([43], "소설", "세부 내용을 파악", "일치하는 내용 고르기")
doc([46], "논설문", "필자의 태도를 추론", "필자의 태도 고르기")
doc([47, 50], "논설문", "세부 내용을 파악", "일치하는 내용 고르기")
doc([48], "논설문", "필자의 의도나 목적을 추론", "필자의 의도/목적 고르기")
doc([49], "논설문", "문맥을 파악", "빈칸에 알맞은 말 고르기")
# ---- VIET ----
rows += [("viet", 51, 10, "실용문의 맥락에 맞게 문장을 완성할 수 있다", "빈칸에 알맞은 말 쓰기", "Hoàn thành câu theo văn cảnh của văn bản thực dụng", "Viết câu điền chỗ trống"),
         ("viet", 52, 10, "설명문 맥락에 맞게 문장을 완성할 수 있다", "빈칸에 알맞은 말 쓰기", "Hoàn thành câu theo văn cảnh của văn giải thích", "Viết câu điền chỗ trống"),
         ("viet", 53, 30, "제시된 자료를 사용하여 200~300자의 글을 쓸 수 있다", "자료를 설명하는 글 쓰기", "Viết 200–300 ký tự từ tài liệu cho sẵn", "Viết bài mô tả tài liệu"),
         ("viet", 54, 50, "제시된 주제에 대해 600~700자의 논술문을 쓸 수 있다", "주제에 대해 글 쓰기", "Viết nghị luận 600–700 ký tự theo chủ đề", "Viết bài nghị luận")]

rows = [r for r in rows if r is not None]
rows.sort(key=lambda r: ({"nghe": 0, "viet": 1, "doc": 2}[r[0]], r[1]))
chk = {}
for p in ("nghe", "doc"):
    qs = sorted(r[1] for r in rows if r[0] == p)
    assert qs == list(range(1, 51)), (p, [q for q in range(1, 51) if q not in qs], [q for q in qs if qs.count(q) > 1])
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["phan", "cau", "diem", "muc_tieu_danh_gia", "loai_cau", "muc_tieu_vi", "loai_cau_vi"])
    w.writerows(rows)
print("wrote", len(rows), "rows")

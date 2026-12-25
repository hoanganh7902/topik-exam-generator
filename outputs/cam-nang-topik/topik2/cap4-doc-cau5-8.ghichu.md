# Ghi chú duyệt: Đọc quảng cáo, thông báo (Đọc 5–8) · TOPIK II cấp 4

Tệp: `cap4-doc-cau5-8.json` → `cap4-doc-cau5-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 2 cảnh báo (보온병, 활용품).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24, thêm câu 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); 1–18 khoảng 15 phút |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 4) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày, lộ trình tuần | `04-topik2-doc.md` mục B, C1, C2 (gợi ý của Miwiz, không phải quy định); ôn giãn cách [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 수리: KRDICT có nhiều đồng âm, bài ghi "sửa chữa" (đồng âm trung cấp).
- 교환: KRDICT ghi "sự thay đổi, hoán đổi"; bài ghi "đổi (hàng)" theo ngữ cảnh cửa hàng, Miwiz soạn.
- 분리: KRDICT ghi "sự phân li"; bài ghi "tách riêng ra".
- 재활용품, 자원, 설치, 환불, 영수증, 배달, 주의 사항: nghĩa theo KRDICT, rút gọn.
- 고장: dùng nghĩa "hỏng hóc" (đồng âm sơ cấp), không dùng nghĩa "quê quán".

## Điểm cần người duyệt xem

- Từ ngoài danh mục NIKL giữ lại: 보온병 (có trong KRDICT mức trung cấp, nhưng không có trong `nikl-tu-vung-cap.tsv`), là đáp án câu mẫu 1; đề xuất thêm vào `ngoai-danh-muc.tsv` nếu người duyệt đồng ý.
- Câu mẫu 1: 3 phương án sai đều cùng nhóm đồ nước nóng/lạnh; người duyệt xem ① 전기 주전자 có ai cãi là đúng không (đã thêm ý 가방에 넣고 다닐 수 있습니다 để loại).
- Câu mẫu 2 ① 환경 보호: phạm vi rộng hơn bài (B3); người duyệt xem có thể bị cãi là đúng không.
- Câu mẫu 3: 4 phương án đều là danh từ cụm; ② 제품 소개 loại vì bài không mô tả sản phẩm.
- Cảnh báo kiểm: 활용품 là phần tách sai của 재활용품 (có trong bảng từ), giữ. Vị trí đáp án: ③, ②, ①.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  아침에 담은 따뜻한 물이 / 저녁까지 따뜻합니다. / 차가운 물은 하루 종일 차갑게! / 가방에 넣고 다닐 수 있습니다. || ① 전기 주전자 ② 냉장고 ③ 보온병 ④ 정수기
2.  병은 병끼리, 종이는 종이끼리 / 나누어서 버리면 / 쓰레기가 다시 쓸 수 있는 자원이 됩니다. || ① 환경 보호 ② 쓰레기 분리 ③ 청소 방법 ④ 재활용품 판매
3.  ● 구입 후 7일 안에 영수증을 가지고 오십시오. / ● 사용하지 않은 제품만 바꾸거나 돈으로 돌려 드립니다. / ● 세일 상품은 바꿀 수 없습니다. || ① 교환과 환불 ② 제품 소개 ③ 배달 안내 ④ 사용 순서
4. 쓸수록 편합니다.
5. 언제든지 연락하십시오.
6. 설명서에 나온 대로 사용하십시오.
7. 잊지 않도록 미리 신청하십시오.
8. 집까지 가서 고쳐 드립니다.

## Lưu ý chung

- Ngữ pháp câu mẫu ≤ 4급 (đối chiếu bằng tay): -을수록, -든지, -는 대로 (4급); -도록, -어 드리다 (3급, chỉ ở bảng ví dụ); câu mẫu dùng -으면, -거나, -ㄹ 수 있다 (≤2급).
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 5 ngữ pháp + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.

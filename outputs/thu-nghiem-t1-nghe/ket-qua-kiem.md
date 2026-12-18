# Thử nghiệm T1: soạn phần nghe (câu 1–30) bằng lời giao việc tự sinh

Ngày 2026-12-17. Đề thử PBT-T1-9901 (khung, tu-goi-y copy từ 0080; đã xóa sau khi thử). Một agent Sonnet, một lần chạy, một phần. Đây chỉ là một mẫu, chưa phải kết luận.

## Đầu vào agent nhận
- tu-goi-y.md: 38,4 nghìn byte (bản gốc 90,6 nghìn); khung.tsv: 6,3 nghìn byte (bản gốc 14,3 nghìn).
- Tài liệu chuẩn cố định chưa cắt: PBT-standard, chung, topik1-nghe, media-standard, SKILL.md, soan-song-song.

## Kiểm máy độc lập (chạy lại sau khi agent xong)
| Kiểm | Đề thử (30 câu nghe) | Mốc 0076 (đề đã đạt) |
|---|---|---|
| Cấu trúc câu 1–30 | 0 lỗi, 7 ghi chú | 1 lỗi, 16 ghi chú |
| Ngữ pháp | 0 CHẶN, 10 CẢNH BÁO | (cả đề, chưa so) |
| J1 so với 80 đề | 0 cặp nghi ngờ | – |
| Đáp án đã dùng (da-dung kiem) | không trùng nhiều đề | – |
| Chủ đề lặp giữa nhóm (chu_de) | 3 CẢNH BÁO | 4 CẢNH BÁO (cả đề) |
| extra | 1 CHẶN giả (thiếu 평가틀 cho câu 31–70 vì chưa soạn phần đọc), 4 CẢNH BÁO (3 là J3 câu lệnh chép giáo trình, giống 0076), 4 ghi chú | 0 CHẶN, 13 CẢNH BÁO |
| Gộp b4_gop_phan (T1) | có `# PHẦN NGHE`, 30 câu | – |

## Chưa kiểm
- Giải mù và duyệt bản ngữ (evals có LLM) chưa chạy, nên "đạt chuẩn" mới là ở mức kiểm máy.
- Agent là Claude Sonnet, không phải model sẽ dùng trong Scheduled.
- Chưa dựng ảnh và chưa nghe audio.

## Quy trình agent
- 50 lần gọi công cụ, 9 lần part-check, khoảng 11 phút.
- Sửa lại 8 câu vì J1 nghi cùng ý với đề cũ; thay 2 từ vượt trần cấp.
- Số `subagent_tokens` công cụ trả về (224 nghìn) không gồm cache read nên không so được với số liệu gateway.

## Điểm yếu tìm thấy
1. Lời giao việc không bảo agent chạy `b1_da_dung.py kiem` và `b5_check_chu_de.py` (agent báo chưa chạy). Các script này không thuộc runner nên Scheduled không gọi được; cần đưa vào `part-check --final`.
2. Tầng kiểm 평가틀 (C6) cần đủ cả hai phần nên chỉ kiểm được sau khi gộp.
3. `b4_gop_phan.py` trước đây không sinh `# PHẦN NGHE/ĐỌC` cho T1; đã sửa (chỉ khi file tên nghe.md và doc.md).

## Evals có LLM (bổ sung cùng ngày, đại diện trên 30 câu nghe)
Chạy đúng quy trình: `b5_round.py chuan-bi` → giải mù (Sonnet, ngữ cảnh mới) và duyệt bản ngữ (Opus, ngữ cảnh mới) song song → `b5_round.py gom`.

| | Đề thử (bản nháp đầu, soạn bằng quy trình mới) | Đối chứng: 30 câu nghe đầu của 0080 (bản đã đạt sau 4 lượt sửa) |
|---|---|---|
| Giải mù lệch đáp án (tầng 2) | 0 CHẶN, 5 CẢNH BÁO | 0 CHẶN, 0 CẢNH BÁO |
| Câu có phiếu sửa | 12/30 | 4/30 |
| Mục CHẶN còn mở | 24 | 11 (có 3 mục do đề chỉ có 30 câu: I1, C6) |
| Loại lỗi nổi bật | A3 (còn đáp án thứ hai) 5, A5 (diễn đạt) 3, B5 (mẫu ngữ pháp ngoài quyển 1–2) 10, A2, A8, H4 | A5 1, B5 4, H4 1, D6 2 |
| Kết luận | CHƯA ĐẠT vòng 1 | CHƯA ĐẠT vòng 1 (cùng người duyệt Opus) |
| Agent: số lượt gọi công cụ | giải mù 2, duyệt 7 | giải mù 2, duyệt 7 |

Cách đọc: hai bên không cùng điều kiện (đề thử là bản nháp đầu, đối chứng là bản đã sửa nhiều lượt; người soạn khác model). Vì vậy kết quả này KHÔNG chứng minh quy trình mới tốt hơn hay kém hơn. Nó chỉ cho thấy: (1) toàn bộ quy trình chạy được đầu cuối trên một phần; (2) người duyệt Opus khắt khe, đề đã đạt trước đây vẫn bị gắn 4 câu cần sửa; (3) bản nháp đầu của quy trình mới còn nhiều câu cần sửa, đặc biệt đáp án thứ hai (A3) và mẫu ngữ pháp ngoài quyển 1–2 (B5) mà cảnh báo ngữ pháp lúc soạn đã nêu nhưng agent chấp nhận.
Muốn so công bằng: soạn lại cùng 30 câu bằng cách CŨ (đủ tài liệu, kiểm sau mỗi nhóm) với cùng model, rồi chạy cùng cặp giải mù và duyệt.

## Chạy các lượt sửa tới khi đạt (cùng ngày, 30 câu nghe)
Quy trình: soạn → evals vòng 1 → agent sửa-lỗi (Sonnet) sửa đúng câu bị nêu → evals lại → … tối đa 3 lượt sửa. Người duyệt Opus, giải mù Sonnet, mỗi vai một ngữ cảnh mới mỗi vòng.

| Vòng | Câu cần sửa | Mục CHẶN | Ghi chú |
|---|---|---|---|
| 1 (bản nháp đầu) | 11–12 | 19–24 | hai lần chạy cho kết quả khác nhau (người duyệt không cho cùng danh sách câu) |
| 2 (sau sửa 1) | 6 (2, 7, 8, 9, 16, 27) | 13 | |
| 3 (sau sửa 2) | 3 (8, 9, 11) | 18 (9 mục là J1 của câu 8: tiệm giặt trùng 8 đề) | |
| 4 (sau sửa 3) | 1 (câu 9: giải thích lệch nguyên văn, nhãn nhiễu D5) | 4, trong đó 3 là giả do thiếu câu 31–70 (I1, C6) | tầng 2 giải mù 0 lệch; tầng 3 "mô phỏng: đạt" |

Số lượt sửa dùng hết 3/3. Còn 1 câu nhỏ cần thêm một lượt, tức bản thử chưa chạm "ĐẠT EVALS VÒNG 1" trong giới hạn 3 lượt sửa. Đề cũ 0076–0080 cần 1–4 lượt sửa (trung bình 2,2).
Số agent: 1 soạn + 4 vòng × 2 (giải mù, duyệt) + 3 sửa = 12 agent cho 30 câu nghe.
Số `subagent_tokens` công cụ báo (không gồm cache read, không so được với log gateway): soạn 224 nghìn, giải mù 4 vòng 187 nghìn, duyệt 4 vòng 290 nghìn, sửa 3 lượt 206 nghìn, cộng khoảng 0,9 triệu; evals chiếm khoảng một nửa. Lưu ý: ở đề thử, mỗi vòng công cụ kiểm lại cả 30 câu vì tầng 1 còn CHẶN do thiếu phần đọc nên không ghi nhận câu nào đã đạt. Trên đề đủ 70 câu từ vòng 2 chỉ kiểm câu đã sửa, nên chi phí evals thật thấp hơn.

Điểm đáng chú ý:
- Lượt sửa thật sự kéo đề về gần ĐẠT: 12 → 6 → 3 → 1 câu.
- Lỗi ngôn ngữ (diễn đạt không tự nhiên, đáp án thứ hai, mẫu ngữ pháp ngoài quyển 1–2) là phần agent soạn Sonnet hay mắc; J1 với kho 80 đề là phần khó nhất (câu 8 phải đổi địa điểm hai lần).
- Người duyệt không ổn định giữa hai lần chạy cùng một bản nháp: danh sách câu cần sửa lệch nhau. Cần tính đến khi so sánh các quy trình.

## Cách 4: sửa lỗi bằng vá JSON (cùng ngày, 30 câu nghe, cùng bản nháp đầu)
Script `b4_ap_dung_sua.py` + `b5_round.py gom --che-do-va`. Agent sửa lỗi ghi một `va.json` rồi chạy script một lần.

| Lượt sửa | Số câu trong phiếu | Gọi công cụ, sửa bằng Edit (trước) | Gọi công cụ, vá JSON (sau) | `subagent_tokens` trước → sau |
|---|---|---|---|---|
| 1 | 11 | 23 | 10 | 78.019 → 80.506 |
| 2 | 6 trước, 4 sau (người duyệt cho danh sách khác nhau) | 18 | 6 | 69.567 → 68.030 |
| Cộng | | 41 | 16 (−61%) | 147.586 → 148.536 |

- Lượt gọi giảm 61%. Token do công cụ báo gần như không đổi vì số này không gồm cache read nên không phản ánh số lượt gọi; số cùng đơn vị với log gateway cần log thật.
- Cơ chế an toàn đã chạy đúng ngoài đời: hai lần agent viết khối quá dài (câu 13, câu 8) bị script trả lại bản cũ vì độ dài ngoài khoảng; agent sửa rồi chạy lại.
- Phát hiện khi thử: phiếu chỉ nêu câu 28 mà đoạn nghe chung nằm trong khối câu 27, script từ chối. Đã sửa: câu thuộc `[VOICE | câu a-b]` tự mở rộng cho cả khoảng a-b.
- Thử vòng tròn (thay mỗi khối bằng chính nó) trên 168 đề thật: 14.752 khối câu, 5.825 khối nhóm, 0 lỗi, tệp y nguyên.
- Chưa đo ảnh hưởng tới độ đúng: sau hai lượt vá còn 4 câu (7, 8, 9, 13) trong phiếu vòng 2; cần chạy tiếp tới khi đạt và so với cách sửa bằng Edit.

## Lần thử thứ hai: quy trình mới đầy đủ (cách 1 + 2 + 3 + 4, điều phối bằng b5_vong.py), cùng 30 câu nghe, cùng cặp giải mù/duyệt
Thay đổi so với lần đầu: gói đọc gộp doc-het-*.md, J1 chạy sau mỗi khoảng câu, `--final` chặn cảnh báo ngữ pháp B5 và đáp án đã dùng (có ngoại lệ kèm lý do), mẫu giao việc dặn tự giải đáp án duy nhất và cách nói tự nhiên, sửa lỗi bằng vá JSON. Cùng người soạn model Sonnet, giải mù Sonnet, duyệt Opus.

| | Lần 1 (quy trình cũ + 3 lượt sửa Edit) | Lần 2 (quy trình mới) |
|---|---|---|
| Soạn: lượt gọi công cụ | 50 | 60 (11 lần part-check; 2 lần --final bị chặn rồi sửa) |
| Soạn: `subagent_tokens` | 224.120 | 231.481 |
| Vòng 1: câu cần sửa | 11–12 trên 30 | **1** (câu 16: hình ảnh định kiến giới) |
| Vòng 1: mục CHẶN (không tính I1, C6 do thiếu phần đọc) | 19–24 | 1 (F4) |
| Vòng 1: giải mù chắc chắn "cao" | 24–26/30 | 30/30, không có đáp án thứ hai |
| Câu cần sửa ở các vòng sau | 6 → 3 → 1 | 1 → 1 → 0 (mỗi vòng một lỗi nhỏ mới do người duyệt khắt khe: A5 viết liền, B5 "-는 데 걸리다") |
| Số lượt sửa dùng | 3 (còn 1 câu) | 3 (hết, tầng 2 và tầng 3 "đạt") |
| Sửa lỗi: lượt gọi công cụ | 23 + 18 + 14 = 55 | 5 + 4 + 4 = 13 |
| Sửa lỗi: `subagent_tokens` | 205.792 | 126.162 |
| Giải mù: lượt gọi | 8 | 8 |
| Duyệt: lượt gọi | 25 | 28 |
| **Tổng lượt gọi công cụ** | **138** | **109 (−21%)** |
| **Tổng `subagent_tokens`** | **906.499** | **829.151 (−8,5%)** |
| Số agent | 12 | 12 |

Kết luận có điều kiện:
- Số câu cần sửa ở vòng 1 giảm mạnh (11–12 → 1), và sửa lỗi tốn ít lượt gọi hơn nhiều (55 → 13). Có thể do soạn bị chặn sớm hơn ở bước part-check (J1 sớm, B5 và đáp án đã dùng), nhưng chưa tách được đóng góp của từng thay đổi.
- Số lượt gọi của agent soạn tăng (50 → 60) vì bị chặn sớm hơn và viết lại nhiều lần; chi phí chuyển từ các vòng sửa sang bước soạn. Tổng vẫn giảm.
- Một mẫu, một người duyệt không ổn định, một phần đề, người soạn là Sonnet: cần lặp lại để tin con số. Giải mù, duyệt và phiên điều phối không đổi số lượt.
- Agent soạn đã vi phạm một ràng buộc (sửa tệp bằng đoạn Python trong Bash thay vì Edit) và tự khai trong báo cáo.
- Số `subagent_tokens` không gồm cache read nên không so được với log gateway.

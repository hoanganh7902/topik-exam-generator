# Ghi nhận soạn PBT-T1-0070

Thời điểm chốt bản soạn: 2026-12-10 22:22:56 +07 (15:22:56 UTC).

Đã soạn mới một `de-nhap.md` đủ Nghe 1–30 và Đọc 31–70, theo điểm, vị trí đáp án, độ khó và khoảng độ dài trong `khung.tsv`. Mỗi câu có giải thích riêng ba phương án không chọn. Nhóm chọn nội dung không đúng 40–42 nêu rõ ba phương án khớp và lý do phương án được chọn không khớp. Đã sinh `tu-goi-y.md`, lời dẫn đầy đủ của 31 tệp voice trong cùng bản nháp và 12 khối hình (8 tranh lựa chọn, 4 hình thực dụng). Chưa tạo tệp audio hay ảnh.

## Kết quả kiểm cuối

- `scheduled_runner.py scripts PBT-T1-0070`: đạt; 70 câu, 31 tệp voice, 12 khối ảnh; ước lượng audio 36,9 phút chỉ để tham khảo.
- `scheduled_runner.py check PBT-T1-0070 --cau all`: **0 lỗi**, 40 ghi chú từ vựng trong hạn mức; không còn ghi chú độ dài lệch khoảng mục tiêu.
- `scheduled_runner.py grammar PBT-T1-0070`: **0 CHẶN**, 11 CẢNH BÁO, 2 ghi chú.
- `scheduled_runner.py extra PBT-T1-0070`: **0 CHẶN**, 6 CẢNH BÁO, 2 ghi chú.
- `scheduled_runner.py similar PBT-T1-0070`: đã so với 68 đề trong sổ; **0 cặp nghi ngờ** ở ngưỡng 0,45 sau khi viết lại câu 2, 3, 4, 39.
- `b1_da_dung.py kiem PBT-T1-0070`: đã so với 69 đề T1; không có đáp án trùng nhiều đề ở cùng nhóm.
- Đã đối chiếu trực tiếp đáp án các nhóm 7–10, 11–14, 31–33 với bản hiện tại của 0066, 0067, 0068, 0069: không có đáp án trùng cùng nhóm. Không sửa các đề đó.
- Mọi lệnh dùng `/usr/bin/python3`, runner cố định với mã 0070; runtime doctor đạt, không cần escalation. Không sửa chuẩn, runner, rules; không chạy media, publish, upload hay evals.

Đáp án phạm trù/ngắn đã chốt: Nghe 7–10 = 화장실 / 강당 / 지하도 / 강; Nghe 11–14 = 키 / 꿈 / 인사 / 준비; Đọc 31–33 = 옷 / 성격 / 노래.

## Cảnh báo giữ cho reviewer quyết riêng

Đây là bản sẵn sàng chuyển duyệt độc lập, **chưa phải ĐẠT EVALS VÒNG 1**. Người soạn chưa tự miễn các cảnh báo sau.

1. Ngữ pháp: 11 cảnh báo ở 55–56 (-는지), 59–60 (-었는지), 65–66 (-는지, mỗi câu hai lần), 67 (-으려면), 69–70 (-인지). Đã bỏ các mẫu rõ vượt cấp 2 như gián tiếp -다고/-라고, -다며/-다면서, -잖아요, -던, -다가 và -은 채. Các mẫu nghi vấn gián tiếp và điều kiện mục đích còn lại cần reviewer xét độ phù hợp cấp 2.
2. D6: từ tuyệt đối ở phương án sai câu 23④ 모두, 56① 항상, 60④ 모두. Lý do sai cụ thể đã có trong Nhiễu; reviewer xét mức lộ đáp án.
3. J3: câu 26, 28, 30 trùng câu lệnh chuẩn “들은 내용과 같은 것을 고르십시오.”. Chưa thay vì đây là câu lệnh bắt buộc.
4. D4: điểm kỳ vọng cấp 1 theo mô hình máy khoảng 96,7, cao hơn biên tham khảo 80±15; đây là ước lượng, không đổi khung điểm/độ khó do máy ước lượng.
5. B3 ngoài kho: 내려놓다 (21), 반대쪽 (9), 별빛 (40, tên vé tàu hư cấu), 이곳 (29, câu hỏi chuẩn), 창밖 (47). Cần reviewer xác nhận tính thông dụng và vị trí dùng.
6. Kiểm cấu trúc có 40 ghi chú từ vượt trần được phép theo giới hạn nhóm, không nằm trong phương án. Các từ cần chú ý nhất: 무대 (8), 강물 (10), 검다 (53–54), 길어지다/대답/목소리/시절/여쭈다 (61–62), 계란/껍질/섞다/실수/줄이다 (65–66). Chưa coi việc nằm trong hạn mức là tự động đạt tiêu chí thông dụng.

## Chủ đề các nhóm

Nghe: câu hỏi về phòng/canh/người nhận kiện hàng/quà sinh nhật; giúp mang hành lý và đóng cửa sổ; bốn địa điểm mới; chiều cao/ước mơ/chào hỏi/chuẩn bị; xếp hộp và cắt táo; dây máy tính/bàn nhỏ/ô mang nhầm/hẹn ăn/giày đi dạo; mượn áo/chọn trò chơi/cốc dùng nhiều lần; mượn đồ sửa áo; chuẩn bị báo làng về cây cũ; sửa ghế kêu.

Đọc: đồ mặc/tính cách/bài hát; khăn/nói lớn/trượt tuyết/đi đường/bát vỡ/hỏi ngày nghỉ; lịch tàu/vé rối/email đọc sách; kiểm mắt/làm vỡ cốc/thư của bạn; phòng yên tĩnh/thay đổi dọc đường/tìm điều chưa biết; đá trong giày; cất thức ăn trong tủ lạnh; đánh giày cho cha; kiểm thùng trước khi bỏ; mật mã cửa và hộp đựng rác; dùng thẻ đánh dấu sách; gọi điện cho bà; mượn va li cho kịch; đập trứng; hong giày bằng báo; thử món ăn chưa biết.

Không gặp lỗi 429. Chưa có lượt reviewer độc lập, giải mù hay bản ngữ; parent điều phối các vai sau khi nhận bàn giao.

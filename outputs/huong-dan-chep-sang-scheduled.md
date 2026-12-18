# Hướng dẫn chép sang tác vụ Scheduled (2026-12-18)

Mình không thấy prompt hiện tại của các tác vụ Codex, nên đây là các khối THAY cho đoạn soạn, đánh giá và sửa lỗi. Giữ nguyên mọi bước bạn đang có: preflight (`agents codex <mã-lượt>`), cấp mã và dựng khung, media, xem ảnh và PDF, publish, verify, notify.

## Bước 1. Chép rules (Terminal trên Mac)

```
cp /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/topik-scheduled.rules ~/.codex/rules/topik-scheduled.rules
```

Rồi mở phiên mới (rules chỉ có hiệu lực ở phiên mới). Thêm 3 lệnh con được phép: `quota`, `vong`, `ap-dung-sua`.

## Bước 2. Khối dán cho tác vụ TOPIK II

Dán thay cho các đoạn soạn, evals và sửa lỗi cũ:

```
QUY TRÌNH MỚI MỖI PHIÊN (TOPIK II). Mọi lệnh gọi bằng /usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py, dùng trực tiếp, không bọc shell hay heredoc, không gán môi trường. Gọi tắt là RUNNER.

A. Đầu phiên (sau doctor, trước khi cấp mã và trước notify start):
   RUNNER quota 2 --bo-qua <mã-lượt>
   Đọc trường decision. Nếu là dung-da-du hoặc dung-dang-chay thì kết thúc phiên ngay: không cấp mã, không gửi thông báo. Nếu là chay thì làm đúng exams_this_session đề (1 hoặc 2), không hơn.

B. Với mỗi đề, sau khi đã có khung.tsv, tu-goi-y.md, da-dung.md:
   1. Phân chủ đề trước cho 5 phần, không trùng nhau, rồi ghi MỘT tệp exams/pbt/<mã>/giao-viec/topic-plan.json:
      {"nghe-a": "...", "nghe-b": "...", "viet": "...", "doc-a": "...", "doc-b": "..."}
      Mỗi giá trị là chuỗi chủ đề của phần đó (số câu kèm chủ đề, ngăn bằng dấu chấm phẩy). Phải đủ 5 khóa, không khóa nào trống.
      KHÔNG tự viết hay chép lời giao việc từ đề trước, KHÔNG tạo tay giao-viec/<phần>.md.
   2. Giao cả lô một lệnh rồi kiểm lại một lệnh:
      RUNNER agent-task <mã-lượt> <mã> soan --tat-ca-phan
      RUNNER agent-dispatch <mã-lượt> <mã> soan --tat-ca-phan
      Gọi tác nhân soạn đúng payload đã sinh, ngữ cảnh mới (fork_turns none), tối đa HAI tác nhân con cùng lúc trên cả máy: đợt 1 hai phần, đợt 2 hai phần, đợt 3 một phần. Mỗi đợt: spawn cả hai trong cùng một lượt, chờ cả hai, đóng cả hai trong cùng một lượt.
   3. Khi 5 phần đã nộp, MỘT lần:
      RUNNER vong truoc <mã> --gop
      (--gop chỉ dùng ở vòng đầu tiên; lệnh từ chối nếu đề đã có vòng evals).

C. Mỗi vòng evals:
   1. RUNNER agent-task <mã-lượt> <mã> giai-mu   rồi   RUNNER agent-dispatch <mã-lượt> <mã> giai-mu
      RUNNER agent-task <mã-lượt> <mã> duyet-A   rồi   RUNNER agent-dispatch <mã-lượt> <mã> duyet-A
      Giải mù và duyệt bản ngữ là hai tác nhân khác model, ngữ cảnh mới, chạy cùng lúc (tối đa hai).
   2. Khi cả hai đã ghi kết quả:  RUNNER vong sau <mã> --che-do-va
   3. Nếu kết luận là ĐẠT EVALS VÒNG 1 thì sang media. Nếu CHƯA ĐẠT:
      RUNNER agent-task <mã-lượt> <mã> sua-loi   rồi   RUNNER agent-dispatch <mã-lượt> <mã> sua-loi
      Agent sửa lỗi KHÔNG dùng Edit từng câu: nó ghi MỘT tệp exams/pbt/<mã>/vong1/luot/va.json rồi chạy RUNNER ap-dung-sua <mã>.
      Sau đó chạy lại RUNNER vong truoc <mã> (KHÔNG có --gop) và quay lại bước 1 của mục C. Tối đa 3 lượt sửa mỗi đề; quá thì dừng, giữ trạng thái và báo bằng chứng.

D. Cấm: tự điền hay sửa kết quả của giải mù hoặc người duyệt; sửa state bằng tay; "đóng vòng bằng máy" mà không gọi lại giải mù và duyệt cho câu đã đổi nội dung; gộp lại parts/ sau khi đã có vòng evals (sẽ ghi đè bản vá).

E. Giảm lượt gọi của chính phiên điều phối: gộp việc vào ít lượt nhất; lệnh chạy lâu (media, ffmpeg, pdftoppm) chạy với thời gian chờ đủ dài để nhận kết quả một lần, không hỏi lại nhiều lần; không in quá khoảng 8.000 ký tự một lần (dùng head, rg -m, đọc theo khoảng); đọc CLAUDE.md, SKILL.md và các hướng dẫn đúng một lần ở đầu phiên, không đọc lại.
```

## Bước 3. Khối dán cho tác vụ TOPIK I

Giống khối TOPIK II, chỉ đổi các điểm sau:

```
QUY TRÌNH MỚI MỖI PHIÊN (TOPIK I). Giữ nguyên các mục A đến E của khối TOPIK II với các thay đổi:
- Mục A: RUNNER quota 1 --bo-qua <mã-lượt>
- Mục B.1: topic-plan.json chỉ có HAI khóa, cùng kiểu chuỗi chủ đề:
  {"nghe": "...", "doc": "..."}
  nghe là câu 1 đến 30, doc là câu 31 đến 70; không trùng chủ đề giữa hai phần.
- Mục B.2: agent-task và agent-dispatch ... soan --tat-ca-phan giao 2 phần (nghe, doc); hai tác nhân soạn chạy cùng lúc.
- Phần nghe T1 luôn được kiểm J1 ở mỗi lượt part-check; --final chặn cảnh báo ngữ pháp mẫu ngoài quyển 1–2 và đáp án đã dùng ở từ 2 đề. Nếu thật sự không tránh được, ghi ngoại lệ có lý do trong parts/<phần>-report.json (khóa ngoai_le_ngu_phap và ngoai_le_da_dung, tối đa 6 mỗi loại).
```

## Bước 4. Sau lần chạy, gửi cho mình

1. Log gateway hoặc log phiên Codex cho đúng khoảng thời gian chạy (từng request: token input chưa cache, cache read, output, thời điểm, session, vai), như bản xuất ngày 16/12 trong `outputs/usage-audit-20261216/`.
2. Bảng giá token (input, cache read, output) của các model đang dùng.
3. Báo cáo từng vòng của mỗi đề: `exams/pbt/<mã>/bao-cao-vong1.md` và `exams/pbt/<mã>/vong1/lich-su.json`.

Mốc cũ để so: T1 khoảng 262 nghìn token mỗi câu (18,3M mỗi đề), T2 khoảng 383 nghìn (39,8M mỗi đề), phiên chính T2 82,6M token và 420 request; số vòng đạt evals của 5 đề T1 cũ là 3, 2, 5, 2, 4.

## Lưu ý

- Chưa chạy thử trong runtime macOS thật: các lệnh con `vong`, `ap-dung-sua`, `quota`, giao theo lô; việc Codex có cho gọi song song spawn, chờ, đóng hay không; T2 với quy trình mới; phần `doc` của T1. Nếu một lệnh bị từ chối quyền, báo đúng lỗi, đừng đổi cách gọi để lách.
- Cờ `--bo-qua-gen` chỉ dành cho thử trên đề thiếu câu trong sandbox; KHÔNG dùng khi chạy thật.

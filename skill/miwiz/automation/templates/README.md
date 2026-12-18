# Checkpoint mẫu cho phiên mới

Khởi tạo checkpoint thật trong một lượt mới:

```text
/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py session-init <mã-lượt> <mã-đề-1> <mã-đề-2>
```

Sau đó đọc state gọn trước mỗi phase:

```text
/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py session-state <mã-lượt>
```

Xem báo cáo usage và chỉ số quy trình:

```text
/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py token-report <mã-lượt>
```

Các file `.sample` trong thư mục này minh họa cấu trúc tối thiểu. Không sửa
checkpoint bằng tay; dùng runner và cập nhật state theo phase hiện tại.

# Bản vá đợt 2 (chờ áp, chưa có hiệu lực)

Các tệp ở đây là bản thay thế cho script trong `skill/scripts/`, soạn sẵn để khỏi đụng script khi các phiên khác đang chạy.
Áp khi không còn phiên nào đang chạy evals hoặc tạo media: `cp skill/dot2/<tệp> skill/scripts/<tệp>`, rồi `python3 tests/run_tests.py`.

- `b7_make_scene_images.py`: cache tranh AI theo hash (prompt + cỡ + model) trong `images/_hash.json`. Tranh đã có mà prompt không đổi thì bỏ qua;
  `--lam-lai` ép tạo lại tất cả; chỉ định `--tep` hoặc `--cau` thì luôn tạo lại đúng các tranh đó (giữ nguyên cách dùng hiện tại).
  Đề cũ chưa có `_hash.json` nên lần chạy đầu coi như chưa có cache (tạo như trước).

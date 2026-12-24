---
schema: 1
id: DEC-0091
date: "2026-12-23"
title: "CYC-09: sửa thẻ TK-0094 trước Run (khai E20, nguyên nhân, nghiệm thu CI)"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0090#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0090, TK-0094, 04_control/STATE.md]
keywords: [cyc-09, tk-0094, e20, test-gate, ci]
---
## Status (newest first)
- 2026-12-23 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- Thẻ TK-0094 không khai việc sửa test có sẵn. Mô phỏng tại `cc95a63`: khi có tệp Run, `validate --strict` ra `WARN E20`, mã 1; thêm một dòng `E20` vào `constraints` thì `PASS`. Worker không tự sửa được thẻ.
- Nguyên nhân đã tái hiện trên Linux: chặn git tự đoán danh tính bằng `user.useConfigOnly=true`, `TestTaskCard` ra 5 subtest lỗi như run 51353011600. `rebase` phải phát lại commit cần committer, còn `git()` gọi với `env=None`. Lượt của LEAD chạy trên Linux.
- `done_when` cũ đòi CI trên PR head và job sau merge, trong khi Worker phải nộp bằng chứng trước khi đẩy.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Giữ thẻ: Run TK-0094 bị chặn ở strict.
- Sửa thẻ trước Run. Đề xuất của LEAD; OWNER quyết bằng merge.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Thêm khai báo E20 cho `tools/tests/test_gate.py`; giữ nguyên mọi assertion và tên hàm test.
2. Thẻ ghi nguyên nhân đã tái hiện, hướng đặt danh tính trong repo tạm và lệnh đối chứng. Thay phần "chưa kết luận nguyên nhân" của DEC-0090 mục 1.
3. CI trên PR head và job `test` sau merge chuyển thành nghiệm thu của LEAD; yêu cầu của DEC-0090 mục 4 giữ nguyên.
4. `write_scope`, `verify`, lịch, `max_loops` và điều kiện `Go` TK-0088 không đổi. DEC này không cấp `Go`, không thêm ngoại lệ, không miễn kiểm định, gate hay review.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge; Run TK-0094 lấy BASE là `main` sau PR này. DEC-0090 giữ `ACTIVE`, đọc kèm DEC này. STATE bỏ DEC-0081 khỏi danh sách gần đây, DEC-0081 vẫn `ACTIVE`.
<!-- END: CONSEQUENCES -->

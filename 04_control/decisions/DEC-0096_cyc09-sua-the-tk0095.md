---
schema: 1
id: DEC-0096
date: "2026-12-25"
title: "CYC-09: sửa dòng E20 của thẻ TK-0095 và xử lý lượt R1 dừng trước khi nộp"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0095, TK-0095, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, tk-0095, e20]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- OWNER phát `Go TK-0095` ngày 2026-12-25 trên base `5ef8d78`.
- Thẻ ghi "allowed to add tests to" tệp test cũ. `tools/validate.py` (`declared_test`) chỉ nhận khai báo có động từ như edit, modify, change. `validate --strict` ra E20 khi có tệp Run.
- Worker dừng trước khi đẩy; không có nhánh hay PR trên GitHub. Theo Worker: `verify` đạt 41 passed ở L01, `run_checks` và gate đầy đủ chưa chạy.
- Lỗi thuộc câu chữ thẻ do LEAD lập.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Sửa dòng E20 của thẻ; hoặc nới `declared_test`. Chọn sửa thẻ vì không đổi công cụ chấm.
- Lượt dừng: nộp `BLOCKED` theo WORKER luật 8; hoặc ghi "dừng trước khi nộp". Chọn cách sau cho riêng lần này.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Dòng E20 của TK-0095 thành: "E20: allowed to modify by adding tests to tools/tests/test_github_audit.py; preserve existing test behavior, assertions, and names." Phạm vi, test, tiêu chí nghiệm thu giữ nguyên.
2. Lượt R1 đã dừng không tính `BLOCKED`. Đây là ngoại lệ một lần với WORKER luật 8, không thành tiền lệ, không sửa luật.
3. Lần làm sau vẫn là R1; loop đếm tiếp: lượt kiểm trên base mới là L02; `max_loops` 3 không đổi.
4. Được dùng lại sản phẩm đã commit cục bộ (`ea99f5d`) dù thẻ ghi một phiên; phải kiểm lại toàn bộ trên base mới.
5. Strict trước khi nộp chạy trên cây có đủ tệp Run và bằng chứng; bằng chứng ghi rõ cây nào đã kiểm. Kết quả strict trên cây chưa có tệp Run không được tính. Mã cây và kết quả strict của cây nộp ghi ở thân PR.
6. `Go` ngày 2026-12-25 hết hiệu lực vì thẻ và base đổi; cần `Go` mới sau khi DEC này merge.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này không cấp `Go`, không nới gate, test hay review. STATE bỏ DEC-0087 khỏi danh sách gần đây, DEC-0087 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

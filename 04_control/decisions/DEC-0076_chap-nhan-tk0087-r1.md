---
schema: 1
id: DEC-0076
date: "2026-12-11"
title: "Chap nhan TK-0087 R1 kem loi da biet; chua dung luu_output.py lam bang chung; sua o the sau"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0075
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0087
  - tools/luu_output.py
keywords: [tk-0087, luu-output, loi-da-biet]
---
## Status (newest first)
- 2026-12-11 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | PR #224 (TK-0087 R1) đúng gói V1; review độc lập xác nhận 6 điểm lệch DEC-0075: thiếu `LOG_CHUA_DAY_DU` khi lỗi tạo log; lỗi đọc lại log ra traceback; `--duoi 0` lặp output; dòng đầu dài làm mất phần đuôi; test hết thời gian và test log từng byte chưa chứng minh; bằng chứng Windows do người khác báo lại. | review PR #224 |
| A2 | Không công cụ, gate, validate, hook hay CI nào gọi `tools/luu_output.py`; test của nó đạt trên Linux và Windows. | đọc `main` |
| A3 | Gói sửa V2.2 đã có: 20 test, 11 ca đối chứng đều FAIL đúng kỳ vọng, tệp phiên bản và danh sách tệp bắt buộc. | gói TK0087 V2.2 |
<!-- END: CONTEXT -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Chấp nhận TK-0087 R1 (PR #224) với các lỗi ở A1; ghi nhận `outcome: DONE` của run chưa đúng hết `done_when` 1 và 3. | OWNER chốt 2026-12-11 |
| B2 | Chưa dùng `tools/luu_output.py` làm bằng chứng cho bất kỳ Run nào cho tới khi thẻ sửa merge. | OWNER chốt 2026-12-11 |
| B3 | Mở thẻ sửa TK-0088 (`task/`, T2, depends_on [TK-0087]) dùng gói V2.2; Windows do chính Worker của Run chạy và ghi model. | OWNER chốt 2026-12-11 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- DEC-0075 B5 (thẻ Run kế tiếp bọc lệnh) chờ TK-0088.
<!-- END: CONSEQUENCES -->

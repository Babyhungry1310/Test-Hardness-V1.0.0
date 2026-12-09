---
schema: 1
id: DEC-0072
date: "2026-12-09"
title: "Follow-up TK-0083: ghi CYC-08, mục tools/README.md cho ap_dung_goi.py, xem lại timeout 600 giây của gate (TK-0084)"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0071
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0084
  - 02_work/cycles/CYC-08.md
  - tools/README.md
  - tools/gate.py
keywords: [ap-dung-goi, follow-up, gate, timeout, g11, readme]
---
## Status (newest first)
- 2026-12-09 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | TK-0083 đã merge qua PR #207 tại `bf0b17f`; `02_work/cycles/CYC-08.md` chưa có dòng TK-0083. | `main`, DEC-0071 Consequences |
| A2 | `tools/README.md` mục "Danh mục công cụ và hook" chưa có `tools/ap_dung_goi.py`. | `main` |
| A3 | PR #207, gate lần 1 trên máy Worker Windows với `--run-tools-tests`: G11 FAIL vì `tools/tests` ở base và head chạy quá mức `--timeout` mặc định 600 giây (`tools/gate.py`, đối số `--timeout`). Không có test hỏng. | báo cáo sửa PR #207 |
| A4 | `--timeout` dùng chung cho G11 (`check_tools_tests`) và verify của thẻ (`check_verify`). | `tools/gate.py` |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): giữ mặc định 600 giây trong thẻ này; cho phép tăng `--timeout` khi chạy `--run-tools-tests` trên Windows, ghi rõ trong run; đo thời gian thật rồi quyết định ở DEC sau.
- E2: đổi ngay mặc định `--timeout` trong `tools/gate.py`: chưa đủ số đo, và `tools/gate.py` cần thẻ có test riêng.
- E3: bỏ `--run-tools-tests` khi chạy trên Windows: bị loại, vì bỏ một phép kiểm.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Lập TK-0084 (W1): thêm dòng TK-0083 vào `02_work/cycles/CYC-08.md` và mục `tools/ap_dung_goi.py` vào `tools/README.md`; không sửa tệp khác. | OWNER chốt 2026-12-09 |
| B2 | Không đổi mặc định `--timeout 600` và không sửa `tools/gate.py` trong TK-0084. | OWNER chốt 2026-12-09 |
| B3 | Đến khi có DEC thay thế: khi chạy `gate.py --run-tools-tests` trên Windows được dùng `--timeout 1800`; giữ nguyên `--run-tools-tests` và mọi phép kiểm khác; ghi lệnh đầy đủ vào run hoặc báo cáo. Hết giờ ở 1800 giây là FAIL, dừng và báo LEAD. | OWNER chốt 2026-12-09 |
| B4 | Xem lại timeout: trong 3 PR kế tiếp có chạy `--run-tools-tests`, ghi thời gian chạy `tools/tests` ở base và head (máy Worker Windows và CI `verify`) vào run. Sau đó LEAD đề xuất DEC mới chọn một trong: đổi mặc định `--timeout`, tách timeout riêng cho G11, hoặc thẻ tăng tốc `tools/tests`. Không phương án nào được bỏ hay nới phép kiểm. | OWNER chốt 2026-12-09 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- TK-0084 mở với `origin: DEC-0072`. Sau khi TK-0084 merge, LEAD ghi dòng TK-0084 vào `02_work/cycles/CYC-08.md` khi đồng bộ cycle.
- TK-0084 chưa có trong `06_sources/SRC-0003_kaizen-chi-tiet-dot1.md`, nên gate chạy với `--scope` theo `write_scope` của thẻ thay cho `--task`.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0073
date: "2026-12-10"
title: "Ngoại lệ một lần cho model solar-mini-4-5 trong TK-0049 R1"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0070
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0049
  - 02_work/runs/TK-0049_R1_DONE.md
keywords: [model, ngoai-le, solar-mini-4-5, tk-0049]
---
## Status (newest first)
- 2026-12-10 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | TK-0049 R1 ghi model `solar-mini-4-5`, chưa có trong `04_control/MODEL_CATALOG.md`. | `02_work/runs/TK-0049_R1_DONE.md` |
| A2 | OWNER chọn phương án ghi DEC ngoại lệ một lần cho R1. | OWNER, 2026-12-10 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): ghi nhận ngoại lệ một lần cho TK-0049 R1.
- E2: thêm model vào `MODEL_CATALOG.md` và `ROUTE_CHECKS`.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Chấp nhận `solar-mini-4-5` cho riêng TK-0049 R1; đây không phải xác nhận catalog hay tiền lệ cho run khác. | OWNER chốt 2026-12-10 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Không thêm `solar-mini-4-5` vào `04_control/MODEL_CATALOG.md`.
- Ngoại lệ áp dụng riêng cho TK-0049 R1.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0097
date: "2026-12-25"
title: "CYC-09: đặc tả kiểm tuyến (D2-05), thẻ TK-0097 và ghi TK-0095 DONE"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0095, TK-0095, TK-0096, TK-0097, CYC-09, 01_plan/SPEC_ROUTE_QUALIFICATION.md, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, d2, k5, circuit]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- TK-0095 R1 merge ở PR #275 (`601af6c`); review độc lập PASS.
- DEC-0095 đòi SPEC (D2-05) trên `main` trước `Go` TK-0096, và mỗi PR thêm thẻ kèm DEC.
- Review PR #275 ghi: trên repo thật `github_audit` dòng 3 vẫn `UNKNOWN` vì token tác tử không đọc được bảo vệ nhánh.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- D2-07: giữ cả phần timeout theo SRC-0004; hoặc chỉ làm ngắt mạch. Chọn chỉ ngắt mạch vì ngưỡng thời gian theo hạng chưa được OWNER chốt.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Lập `SPEC_ROUTE_QUALIFICATION.md`. Ngưỡng W1–W4, cỡ mẫu và thời gian cho một thẻ ghi `CHO_OWNER`. Các giới hạn chọn thẻ ở SPEC mục 2 do LEAD đề xuất; OWNER chốt khi merge.
2. Thêm TK-0097 vào PLAN, batch B10. D2-07 không làm phần timeout.
3. `Go` TK-0096 chỉ còn chờ lệnh OWNER khi PR này merge (TK-0095 DONE, SPEC trên `main`, TK-0097 còn mở).
4. `Go` TK-0097 khi TK-0096 DONE và có thêm một thẻ CYC-09 chưa xong.
5. Chỗ dòng 3 `UNKNOWN` trên repo thật được ghi nhận; chưa lập thẻ.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này không cấp `Go`, không cho giao song song, không cho thử K5 và không nới gate, test hay review. STATE bỏ DEC-0088 khỏi danh sách gần đây, DEC-0088 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

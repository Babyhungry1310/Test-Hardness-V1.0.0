---
schema: 1
id: RSK-0008
opened: 2026-12-26
title: "Năm PR của CYC-09 vào main do tài khoản tác tử merge trước khi có ruleset"
related: [DEC-0093, DEC-0094]
keywords: [merge, ruleset, owner-only, cyc-09]
---
## Status (newest first)
- 2026-12-26 | CLOSED | level: LOW | due: 2027-01-31 | owner: OWNER
- 2026-12-26 | OPEN | level: LOW | due: 2027-01-31 | owner: OWNER
<!-- ANCHOR: IMPACT -->
## Impact
PR #241, #246, #251, #265, #266 được merge bằng tài khoản tác tử. OWNER xác nhận tự làm hoặc ra lệnh (DEC-0094 mục 4), nhưng lịch sử GitHub không chứng minh được OWNER tự merge. Câu 7 của cổng CYC-09 ghi CONDITIONAL.
<!-- END: IMPACT -->
<!-- ANCHOR: RESPONSE -->
## Response
Hai ruleset của DEC-0093 đã áp ngày 2026-12-24, tài khoản tác tử không cập nhật được `main`. Đóng khi OWNER xem lại năm PR, hoặc khi một bản xuất cấu hình của OWNER, có `bypass_actors`, xác nhận ruleset vẫn đúng.
Đóng theo đường thứ hai; bằng chứng: `03_output/CYC-09/checks/RSK-0008_bang-chung-dong.md`.
<!-- END: RESPONSE -->

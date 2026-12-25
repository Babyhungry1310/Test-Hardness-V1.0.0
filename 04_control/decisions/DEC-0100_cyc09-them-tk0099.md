---
schema: 1
id: DEC-0100
date: "2026-12-25"
title: "CYC-09: thêm thẻ TK-0099 sửa validate, phần tools/tests của G11 lấy từ CI"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0095, DEC-0098, DEC-0099, TK-0099, CYC-09, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, tk-0099, validate, g11]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- `validate --strict` trả mã 1 với bản RVW đúng mẫu REVIEWER ghi `UNKNOWN`, và khi reviewer cùng tên model với Worker. MODEL_POLICY nói model không quyết định pass hay fail. CI chạy `validate --strict`, nên PR kiểm định CYC-09 có thể đỏ.
- DEC-0098 mục 11 dự kiến TK-0099 là thẻ còn lại khi `Go` TK-0101, và thẻ phải có trên base trước.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Bỏ hẳn hai mã `MODEL_UNKNOWN`, `SAME_MODEL`; hoặc giữ in ra nhưng không chặn. Chọn cách sau vì không phải sửa test cũ và vẫn còn ghi nhận.
- G11: chạy `tools/tests` trên máy; hoặc lấy từ CI như ba thẻ K5. Chọn CI: cùng bộ test, không phải chờ hai lượt sát trần 1800 s.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Thêm TK-0099 vào PLAN, batch B14, theo DEC-0098 mục 2. Worker mạnh, vì thẻ chạm `validate`; lượt này không phải K5.
2. Hai mã vẫn in ra trong `issues` nhưng không đổi `status` và mã thoát. Dữ liệu `worker_models` sai dạng vẫn là C1 và vẫn chặn.
3. DEC-0099 áp dụng cho TK-0099 như cho ba thẻ K5. Mọi điều kiện nhận kết quả CI giữ nguyên.
4. `Go` TK-0099 theo thứ tự batch và điều kiện trong thẻ.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này không cấp `Go`, không cho giao song song và không nới test hay review. PLAN lên version 24. TK-0099 là thẻ cuối của CYC-09, nên strict có `--drift` sẽ ra `C6_UNKNOWN`; cách xử lý chờ OWNER quyết trước `Go` TK-0099. STATE bỏ DEC-0091 khỏi danh sách gần đây, DEC-0091 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

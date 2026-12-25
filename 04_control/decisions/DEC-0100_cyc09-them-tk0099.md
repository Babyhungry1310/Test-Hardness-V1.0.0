---
schema: 1
id: DEC-0100
date: "2026-12-25"
title: "CYC-09: thêm thẻ TK-0099, cho TK-0101 và TK-0099 chạy song song, G11 lấy từ CI"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0095, DEC-0098, DEC-0099, TK-0099, TK-0101, CYC-09, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, tk-0099, validate, g11]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- `validate --strict` trả mã 1 với bản RVW đúng mẫu REVIEWER ghi `UNKNOWN`, và khi reviewer cùng tên model với Worker. MODEL_POLICY nói model không quyết định pass hay fail. CI chạy `validate --strict`, nên PR kiểm định CYC-09 có thể đỏ.
- DEC-0098 mục 11 dự kiến TK-0099 là thẻ còn lại khi `Go` TK-0101, và thẻ phải có trên base trước.
- DEC-0095 mục 2 và DEC-0098 mục 2, 11 đòi mỗi thẻ một batch, một Run mở. DEC-0082 B1 cho giao song song sau cổng giữa kỳ, và cổng đã GO (DEC-0094). OWNER muốn chạy TK-0101 và TK-0099 cùng lúc để đóng CYC-09 sớm.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Bỏ hẳn hai mã `MODEL_UNKNOWN`, `SAME_MODEL`; hoặc giữ in ra nhưng không chặn. Chọn cách sau vì không phải sửa test cũ và vẫn còn ghi nhận.
- G11: chạy `tools/tests` trên máy; hoặc lấy từ CI như ba thẻ K5. Chọn CI: cùng bộ test, không phải chờ hai lượt sát trần 1800 s.
- Chạy tuần tự như DEC-0098; hoặc đưa hai thẻ vào một batch. Chọn một batch: `write_scope` của hai thẻ không có tệp chung và không thẻ nào đọc tệp thẻ kia ghi.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Thêm TK-0099 vào PLAN, cùng batch B13 với TK-0101. Worker mạnh, vì thẻ chạm `validate`; lượt này không phải K5.
2. Hai mã vẫn in ra trong `issues` nhưng không đổi `status` và mã thoát. Dữ liệu `worker_models` sai dạng vẫn là C1 và vẫn chặn.
3. DEC-0099 áp dụng cho TK-0099 như cho ba thẻ K5. Mọi điều kiện nhận kết quả CI giữ nguyên.
4. `Go` TK-0099 theo thứ tự batch và điều kiện trong thẻ.
5. Riêng cặp TK-0101 và TK-0099 của CYC-09, DEC này thay phần "mỗi thẻ một batch, một Run mở" của DEC-0095 mục 2 và DEC-0098 mục 2, và phần "không có Run khác đang mở" của DEC-0098 mục 11 (chỉ tính Run ngoài cặp). Các điều kiện `Go` khác giữ nguyên.
6. Mỗi thẻ một `Go` riêng, một Worker, một nhánh, một PR, một review độc lập; OWNER merge từng PR. Hai nhánh dựng từ cùng `origin/main` (BATCH_RULES 5). Sau lượt merge cuối, LEAD chạy `verify_default` trên `main` và kiểm `test` xanh (BATCH_RULES 7). Chỉ merge PR đầu khi cả hai PR đã mở, `verify` xanh, có `CI_G11` và review PASS tại HEAD cuối. Từ đó tới lượt merge thứ hai không đẩy thêm commit và không merge PR khác. Một Run `BLOCKED` hoặc PR thứ hai phải đổi HEAD thì dừng, hỏi OWNER.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này không cấp `Go`, không cho giao song song ngoài cặp nêu ở mục 5 và không nới test hay review. PR merge sau được kiểm trên base cũ của nó; CI của nó không chứa thay đổi của PR merge trước, rủi ro này được chặn bằng lượt `test` sau merge. Hai Run dùng chung hạn mức gói, nên số đo thời gian của thẻ K5 3 ghi rõ là chạy song song. PLAN lên version 24. Nếu hai Run dựng từ cùng base, mỗi Run còn thấy thẻ kia chưa DONE nên không ra `C6_UNKNOWN` (đã mô phỏng bằng tệp Run giả); rebase sau khi thẻ kia merge thì có. PR sổ ghi cả hai thẻ DONE cũng có thể ra `C6_UNKNOWN`; LEAD xử lý ở bước đóng chu kỳ. STATE bỏ DEC-0091 khỏi danh sách gần đây, DEC-0091 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

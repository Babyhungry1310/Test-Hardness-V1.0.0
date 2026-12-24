---
schema: 1
id: DEC-0093
date: "2026-12-24"
title: "CYC-09: DEC sau K4, giữ quyền merge cho OWNER bằng hai ruleset"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0082#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, DEC-0092, RSK-0004, harness/MAIN_PROTECTION.md, 01_plan/PLAN.md, TK-0095, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, k4, ruleset, merge, rsk-0004, tk-0095]
---
## Status (newest first)
- 2026-12-24 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- TK-0090 đã merge; DEC-0082 B9 cấm đổi cài đặt GitHub trước khi DEC này được OWNER phê duyệt.
- LEAD đọc bằng tài khoản tác tử ngày 2026-12-24 (chỉ GET): `Protect-Main` (đích `refs/heads/main`, active) có ba luật `deletion`, `non_fast_forward`, `pull_request` với 0 lượt duyệt; không có luật `update`, không bắt buộc check. `protect-tags-cycle` (đích mọi thẻ) có `deletion`, `non_fast_forward`, `creation`, `update`. Tài khoản tác tử có quyền `push`, không `admin`/`maintain`, `current_user_can_bypass: never` ở cả hai. Token tác tử không đọc được `bypass_actors`.
- Theo cấu hình đó tác tử vẫn merge được PR. Máy khác, kho mật khẩu và biến môi trường chưa được kiểm.
- SRC-0010 §7.2 đặt mục tiêu chỉ OWNER đưa thay đổi vào `main`.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Hai ruleset độc lập trên repo gốc (SRC-0010 §7.2, ưu tiên).
- Tác tử làm việc qua fork, không có quyền ghi repo gốc: giữ làm dự phòng nếu bằng chứng sau khi áp không đạt.
- Giữ nguyên: không đạt điều kiện 4 của cổng giữa kỳ.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
OWNER chốt 2026-12-24.

1. Dùng hai ruleset cho `main`; fork chỉ là dự phòng.
2. Ruleset chất lượng (`Protect-Main`): giữ ba luật hiện có, thêm check bắt buộc; không ai được bypass, kể cả OWNER.
3. Ruleset quyền (`Main-Update-Owner-Only`, mới): chỉ luật Restrict updates; bypass đúng một tài khoản OWNER, chế độ "For pull requests only", không `always`, không `exempt`.
4. Check bắt buộc: chỉ `verify`, nguồn GitHub Actions.
5. CodeQL chưa bắt buộc.
6. Không bắt nhánh PR cập nhật theo `main`; LEAD kiểm BASE. Xét lại khi giao song song.
7. Giữ 0 lượt duyệt bắt buộc; không bật duyệt code owner.
8. Token tác tử bỏ quyền `workflow` khi không có thẻ CI đang chạy; OWNER đọc toàn bộ diff `.github/`.
9. Thiết kế ở mục 2 và 3 thay quy tắc 3 của `MAIN_PROTECTION.md#GITHUB_RULES` cho `main`. Tệp trong `harness/` sửa sau bằng PR `upgrade/`; PR này không sửa.

`protect-tags-cycle` không đổi; yêu cầu không còn `always` chỉ áp cho `main`.

Thao tác O-1 (chỉ OWNER, sau khi DEC này merge):
1. Xuất cấu hình trước khi đổi.
2. Tạo ruleset ở mục 3, đích `main`, Active.
3. Sửa `Protect-Main`: thêm check `verify`, xóa bypass hiện có.
4. PR thật kế tiếp là phép kiểm OWNER merge được. Không cho tác tử thử merge.

Quay lại khi bị kẹt: OWNER chuyển đúng ruleset gây kẹt sang Disabled, merge, bật lại, xuất lại cấu hình, ghi giờ và lý do. Không thêm lại bypass `always`.

Bằng chứng §7.2 (đủ mới đạt điều kiện 4): bản xuất cấu hình bằng tài khoản OWNER có `bypass_actors`; GET bằng token tác tử cho thấy không `admin`/`maintain` và `current_user_can_bypass: never` ở cả hai ruleset `main`; kiểm trên từng máy chạy tác tử không còn thông tin xác thực của OWNER; bảng ai duyệt, merge, bypass do OWNER xác nhận. Che thông tin và scan trước khi đưa vào repo.

`tools/github_audit.py` hiện báo FAIL dòng 3 với mọi bypass. TK-0095 sửa công cụ; điều kiện 4 không đòi audit PASS. TK-0095 chạy sau cổng giữa kỳ, và là thẻ CYC-09 còn mở mà DEC-0092 mục 6 đòi cho `Go` TK-0091. `Go` TK-0095 cần một thẻ CYC-09 khác chưa xong, nếu không strict ra `C6_UNKNOWN`.

DEC này không cấp `Go`, không nới gate, không đóng RSK-0004.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. PLAN lên version 18, thêm TK-0095 ở B8 và gom mô tả CYC-02, CYC-08 (bản đầy đủ: `git show dd86f9e:01_plan/PLAN.md`). RSK-0004 giữ `OPEN` tới khi có bằng chứng §7.2, đưa vào repo ở PR sau; hạn 2026-12-31. STATE bỏ DEC-0083 khỏi danh sách gần đây, DEC-0083 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

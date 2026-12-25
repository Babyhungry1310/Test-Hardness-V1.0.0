---
schema: 1
id: DEC-0101
date: "2026-12-26"
title: "Khung 2.0.1: MAIN_PROTECTION theo thiết kế hai ruleset của DEC-0093"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0019, DEC-0031, DEC-0093, DEC-0095, harness/MAIN_PROTECTION.md, harness/HARNESS.md, harness/VERSION, harness/tools/PREFLIGHT.md, 04_control/STATE.md]
keywords: [harness, main-protection, ruleset, upgrade, cyc-09]
---
## Status (newest first)
- 2026-12-26 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- DEC-0093 mục 9: thiết kế hai ruleset thay quy tắc 3 của `MAIN_PROTECTION.md#GITHUB_RULES` cho `main`; tệp trong `harness/` sửa sau bằng PR `upgrade/`. DEC-0095 giao phần này cho LEAD (D2-01).
- Ruleset đã áp ngày 2026-12-24, bằng chứng ở `03_output/CYC-09/checks/O1_bang-chung-quyen.md`. Dòng 3 của `tools/github_audit.py` đã theo thiết kế mới từ TK-0095; dòng 9 còn trả FAIL khi tài khoản đang dùng khác OWNER.
- Quy tắc 3 còn ghi không ai được bỏ qua luật, và nhiều dòng còn ghi OWNER và tác tử dùng chung một tài khoản GitHub, trong khi DEC-0031 đã tách tài khoản.
- `00_brief/BRIEF.md` cấm sửa `harness/` trong chu kỳ thử khung. DEC-0093 mục 9 và DEC-0095 mục 1 đã cho riêng việc này.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- PATCH 2.0.1: làm văn bản khớp thiết kế đã quyết, repo không phải chuyển đổi.
- MINOR 2.1.0: coi ruleset quyền là cơ chế mới của khung.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
OWNER chốt ngày 2026-12-25 ba điểm: số 2.0.1; ngoại lệ cho câu cấm sửa `harness/` của BRIEF, cho ba tệp `harness/HARNESS.md`, `harness/MAIN_PROTECTION.md`, `harness/VERSION`; sửa luôn các dòng còn nói dùng chung tài khoản. Ngày 2026-12-26, sau khi review thấy `harness/tools/PREFLIGHT.md` còn hai dòng theo tài khoản chung, OWNER cho mở ngoại lệ thêm tệp đó.
1. Khung lên 2.0.1.
2. `harness/MAIN_PROTECTION.md`: sửa quy tắc 3; thêm mục 6.1 mô tả hai ruleset, điều kiện để chúng có tác dụng và cách gỡ khi bị kẹt; bổ sung cột "Chặn được" của lớp 1; sửa ghi chú quy tắc 4 và quy tắc 9 theo hai tài khoản riêng. Số thứ tự chín quy tắc giữ nguyên vì `github_audit` chấm theo số này.
3. `harness/HARNESS.md`: dòng phiên bản; dòng ở mục 3.1 và lớp 3 của mục 10.1 đổi theo hai tài khoản riêng.
4. `harness/VERSION` đổi cùng số. `harness/tools/PREFLIGHT.md`: dòng 10 của mục 2 và dòng 5 của mục 4 đổi theo tài khoản tác tử riêng.
5. Không đổi cài đặt GitHub, `.github/`, `tools/`, tệp luật của vai nào hay thẻ nào.
6. D2-01 xong khi PR này merge.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này không cấp `Go`, không nới gate, test hay review. BRIEF không đổi. `.github/README.md` còn câu về tài khoản chung và `tools/github_audit.py` dòng 9 còn theo mô hình tài khoản chung: ngoài phạm vi PR này, để việc sau. STATE bỏ DEC-0092 khỏi danh sách gần đây, DEC đó không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0053
date: "2026-12-04"
title: "Task 2: xử lý finding Hex bằng sửa nội dung, chưa cấp ngoại lệ"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0051#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [TK-0045, TK-0056, TK-0071]
keywords: [pre-push, detect-secrets, hex, o3.4]
---
## Status (newest first)
- 2026-12-04 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
DEC-0051 mục 2 để task 2 xử lý finding Hex sau TK-0070. Quét lại main bằng profile hook TK-0070 (detect-secrets 1.5.0, PYTHONUTF8=1) cho ba nhóm cần quyết định:
1. tools/tests/test_hooks.py dòng 13: SHA giả entropy cao, có finding Hex. File sẽ bị chặn mỗi khi sửa.
2. 06_sources/SRC-0003 thẻ TK-0056: lệnh verify có SHA commit nguồn đứng riêng trong ngoặc kép, có finding Hex. SRC-0003 được sửa ở hầu hết PR lead/ (22 commit từ 2026-11-20), nên khi bật O3.4 mọi PR sửa file này sẽ bị chặn. Dòng constraint cùng SHA nằm trong chuỗi dài nên không tạo finding.
3. Blob báo cáo gate #143 (OID 2b7f0d68): digest khớp JSON gate gốc. Blob đã nằm trong main, hook chỉ quét blob mới, nên không bị quét lại trừ khi có người sửa artifact bằng chứng.
Hook hiện lấy object bằng rev-list --no-object-names nên không biết path; ngoại lệ theo path cần đổi thiết kế hook.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
A. Cấp ngoại lệ theo path/detector/giá trị trong hook ngay: cần ánh xạ OID → mọi path, đổi thiết kế hook; chưa có trường hợp bắt buộc.
B. Sửa nội dung để không còn finding, không ngoại lệ; artifact gate ghi là finding đã biết trong audit. OWNER chọn B.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Nhóm 1: giao TK-0071 thay SHA giả bằng giá trị entropy thấp, khai E20 cho tools/tests/test_hooks.py::test_pre_push_reject_and_allow.
2. Nhóm 2: LEAD sửa thẻ TK-0056 (chưa giao) trong PR này: verify dùng chuỗi `commit <SHA>` để vẫn kiểm SHA đầy đủ mà không tạo finding; thêm constraint NOTICE ghi SHA dạng `commit <SHA>` và mọi file của TK-0056, kể cả baseline detect-secrets, phải sạch theo profile hook hoặc dừng hỏi LEAD.
3. Nhóm 3: không cấp ngoại lệ trong hook. Audit toàn cây ghi blob 2b7f0d68 là finding đã biết, đã xác minh nguồn gốc; không sửa artifact.
4. Không thêm ngoại lệ, allowlist hay miễn theo OID/SHA-256. Ngoại lệ theo path chỉ xét khi còn trường hợp không sửa được nội dung, bằng DEC riêng với ánh xạ OID → mọi path; occurrence ở path chưa duyệt, đổi tên sang path chưa duyệt, finding khác trong cùng blob đều phải BLOCK.
5. O3.4 vẫn tắt. Sau khi PR này và TK-0071 merge: chạy lại audit toàn cây theo cách TK-0070 trên SHA main mới; finding còn lại phải là finding lịch sử đã biết. Khi đó LEAD trình OWNER bật O3.4.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Giao TK-0071 sau khi PR này merge. Soát lại TK-0056 ở P1 theo constraint mới, chú ý tools/ci/secrets_baseline.json chứa hashed_secret dạng hex trong ngoặc kép. Finding về pointer_exists không kiểm neo ghi sổ riêng.
<!-- END: CONSEQUENCES -->

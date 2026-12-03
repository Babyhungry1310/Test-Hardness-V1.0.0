---
schema: 1
id: DEC-0051
date: "2026-12-03"
title: "TK-0070: toàn vẹn phép quét hook trước O3.4; C16 tách riêng"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0037#CONSEQUENCES"
supersedes: ""
cancels: []
waives: []
affects: [TK-0045, TK-0070]
keywords: [pre-push, detect-secrets, canary, o3.4]
---
## Status (newest first)
- 2026-12-03 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
Khảo sát Hex v4 và v5 (base aa66e4c, detect-secrets 1.5.0, Windows và Linux) cho thấy hook TK-0045 nối canary vào cuối nội dung blob. Việc nối thêm dòng làm đổi cách detect-secrets quét cả file (ví dụ nội dung là YAML hợp lệ thì quét theo giá trị, thêm một dòng thì quét theo dòng), nên che mất finding thật: blob gate 2b7f0d68 mất Hex dòng 6; toàn cây mất 4 finding (154 thay vì 158). Khảo sát cũng cho thấy dòng Checking file chỉ chứng minh scanner mở file, không chứng minh đã đọc nội dung: byte không UTF-8 đưa thẳng vào scanner bị bỏ qua âm thầm.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
A. Giữ canary nối cuối blob: loại, vì làm sai kết quả quét.
B. Một lần gọi scanner cho hai file: loại theo đối chứng Windows; chọn cách mỗi lần một file để bằng chứng tách bạch.
C. Hai lần gọi tuần tự, mỗi lần đúng một file (blob gốc, rồi canary riêng có ký tự dò mã hóa), kiểm fail-closed từng lần. OWNER chọn C.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Mở TK-0070 (fixes TK-0045), chỉ sửa tính toàn vẹn của phép quét theo phương án C; write_scope tools/hooks/pre-push và tools/tests/test_hooks_secret.py; max_loops 3.
2. Không thêm ngoại lệ Hex, allowlist hay miễn theo OID/SHA-256 trong TK-0070. Bảng finding khảo sát v5 là đầu vào cho task 2 (ngoại lệ Hex), soạn sau.
3. C16 trình OWNER đóng riêng theo hồ sơ, không phụ thuộc TK-0070.
4. O3.4 (bật core.hooksPath) chỉ thực hiện sau khi TK-0070 và task 2 cùng merge.
5. Hệ quả biết trước: sau TK-0070 hook chặn nhiều hơn bản hiện tại; đây là sửa đúng, không phải hồi quy.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Giao TK-0070 cho WORKER sau khi thẻ merge. Task 2 soạn từ bảng finding v5 đã đối chứng Windows/Linux.
<!-- END: CONSEQUENCES -->

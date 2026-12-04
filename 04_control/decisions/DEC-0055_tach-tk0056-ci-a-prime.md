---
schema: 1
id: DEC-0055
date: "2026-12-04"
title: "Tách TK-0056 thành TK-0073 và TK-0074; CI A′ không baseline; tách O3.4"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0053#CONSEQUENCES"
supersedes: ""
cancels: []
waives: []
affects: [TK-0056, TK-0073, TK-0074, TK-0046, DEC-0051, DEC-0037]
keywords: [tk-0056, ci, detect-secrets, baseline, o3.4]
---
## Status (newest first)
- 2026-12-04 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
TK-0056 (chưa giao) gộp injection scanner, NOTICE, test, runner CI và baseline `tools/ci/secrets_baseline.json` (Q-C). Soát P1 cho thấy:
1. Baseline có entry tạo finding theo profile hook (Hex và Secret Keyword trên dòng hashed_secret), trái DEC-0053. Claude 2 và Sol tái lập độc lập.
2. `detect-secrets scan --baseline` ghi entry vào baseline mà vẫn exit 0. `detect-secrets-hook` exit 0 khi file không tồn tại, khi là thư mục, khi nội dung không phải UTF-8, và khi baseline bị bỏ plugin. Baseline rỗng vì vậy phải dựng lại toàn bộ kiểm fail-closed của TK-0070.
3. Chỉ quét file thay đổi ở head bỏ sót secret ở commit trung gian; hook quét blob đi ra thì bắt được.
4. Nguồn ghim DEC-0037 A2 có 34 phần tử PATTERNS và 18 phần tử DECODED_PATTERNS (Claude 2 và Luna đếm độc lập trên đúng blob, OID và SHA-256 khớp). SRC-0008 không có căn cứ chọn 26 mẫu.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
A. Bỏ baseline; CI chạy detect-secrets trên thay đổi.
A′. Bỏ baseline; CI chạy chính hook pre-push lấy từ base đã ghim trên object của PR.
B. Baseline rỗng làm cấu hình ghim, kèm wrapper kiểm JSON và bất biến.
C. Baseline có entry: cần ngoại lệ cho file baseline, trái DEC-0053.
Trigger CI: (i) `pull_request`, chặn lỗi vô ý; (ii) `pull_request_target` chỉ chạy code của base, PR head chỉ là dữ liệu.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Chọn A′ với trigger (i) `pull_request`. Phạm vi: object reachable từ head của PR mà base đã ghim chưa có; bare repo tạm chỉ quảng bá base tại `refs/heads/main`. Tập này bao trùm tập của push thật; chênh lệch chỉ có thể BLOCK thêm (ví dụ PR merge nhánh đã có trên remote). CI chỉ chặn lỗi vô ý: PR vẫn có thể sửa runner hoặc workflow, nên thay đổi ở `.github/`, `tools/ci/`, `tools/hooks/` cần review riêng.
2. Bỏ `tools/ci/secrets_baseline.json`; sửa Q-C tương ứng. Không thêm ngoại lệ, allowlist secret hay miễn theo OID/SHA-256.
3. TK-0056 không giao, được thay bằng TK-0073 (scanner, NOTICE, test; 34/18 mẫu; max_loops 3) và TK-0074 (run_checks A′, test runner, verify.yml; phụ thuộc TK-0073; max_loops 3). TK-0046 đổi phụ thuộc sang TK-0074; batch B3d2 gồm TK-0073; batch mới B3d3 gồm TK-0074 (after B3d2) vì TK-0074 phụ thuộc TK-0073 (AGENTS.md: task cùng batch không phụ thuộc nhau); B3e after B3d3.
4. TK-0074 sửa `.github/workflows/verify.yml` (vùng 🔒). Quyền 🔒 được OWNER duyệt riêng trước Run của TK-0074, giới hạn ở phần lấy lịch sử Git, truyền SHA base/head và gọi runner A′. PR lead/ này chỉ sửa thẻ, DEC và STATE nên chưa cần quyền đó.
5. O3.4 (bật `core.hooksPath tools/hooks`) thay điều kiện cũ của Q-C và SRC-0003 (sau TK-0056 merge), và điều kiện DEC-0051 mục 4. Hook giữ tắt. Điều kiện mới: phân loại xong các finding còn lại theo DEC-0054; giải quyết finding chưa rõ hoặc có rủi ro; xác nhận scanner chạy qua Git sh trên từng máy; lệnh bật riêng của OWNER. TK-0073 và TK-0074 không phải điều kiện của O3.4.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Giao TK-0073 sau khi PR này merge; giao TK-0074 sau TK-0073 merge và có lệnh 🔒. Nghiệm thu TK-0074 cần PR thử trên Windows runner ghi base/head thực tế. STATE.md cập nhật Next action và chuỗi Bước 3 trong cùng PR này. Allowlist đường dẫn trong TK-0073 chỉ áp dụng cho injection scanner; quét secret vẫn theo profile hook, không allowlist hay ngoại lệ.
<!-- END: CONSEQUENCES -->

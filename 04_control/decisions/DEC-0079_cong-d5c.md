---
schema: 1
id: DEC-0079
date: "2026-12-12"
title: "Cong D5-C: goi Kaizen 2, diem dung 15%, verify main va nhom E rao may"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0078
supersedes: ""
cancels: []
waives: []
affects:
  - 02_work/cycles/CYC-08.md
  - 04_control/STATE.md
keywords: [d5-c, kaizen-2, diem-dung, verify, rao-may]
---
## Status (newest first)
- 2026-12-12 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | L5.1: tổng prompt_tokens LEAD 697.546 → 663.273, giảm 4,9%; phiên 1 tăng và lệch A/B khoảng 47k, phiên 2 giảm khoảng 27%, CS3 4 → 12, CS2 chưa thu thập. Hai lần đo mỗi ô, chỉ kết luận xu hướng. | PR #228; DEC-0078 B1 |
| A2 | Bước 5 quy định khi phiên chuẩn LEAD giảm dưới 15% token thì không đi tiếp hướng tách ngữ cảnh động và điều tra nguyên nhân gốc rễ; mức 4,9% đã chạm điểm dừng. | KE_HOACH_KAIZEN_DOT_1 Bước 5; PR #228 |
| A3 | PR #231 hoàn thành TK-0052, chuẩn bị bản nháp Kaizen 2. | PR #231 @ 6fade76 |
<!-- END: CONTEXT -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | O5.2a: thời gian OWNER 90 phút mỗi ngày. O5.2b: thẩm định viên Astra 6.2. Gói KAIZEN2_20261212.zip đã dựng; sha256:4400e3c224f15fcb77ef26245c08357a2d603dff2087848d388447f85314fece. | OWNER chốt 2026-12-12 |
| B2 | O5.3a: YES. Kích hoạt chỉ dừng hướng "tách ngữ cảnh động", không dừng cả Đợt 2. Bị dừng: E27 phần payload init, E30 script giám sát ngưỡng, E31 ngưỡng cỡ task, E32 ước lượng token. Đợt 2 vẫn làm các phần khác: an toàn (K4), định tuyến model, tuyến free (K5), TK-0088. Kết quả L5.1 chỉ ở mức xu hướng (mỗi ô 2 lần đo, phiên 1 lệch A/B tới 47k). Vì vậy việc điều tra phải đo lại cho chắc trước khi kết luận nguyên nhân. | OWNER chốt 2026-12-12 |
| B3 | O5.3b: YES. CI bắt buộc trên main: check verify (workflow Verify, windows-latest); CodeQL giữ cảnh báo. OWNER thực hiện thay đổi cài đặt GitHub. | OWNER chốt 2026-12-12 |
| B4 | O5.3c: YES, nhóm "rào máy": E36, E37, E38, E39, E40, E20, E23, E24, cùng phần đã làm của E33 và E43 (TK-0059). E20, E23, E24 trỏ DEC-0035. E23 trỏ TK-0073 và TK-0074. Không đưa E21, E22, E26, E27–E32, E34, E41, E42. Đ5-C chỉ chốt danh sách; mỗi PR chuyển về repo mẹ mang theo test. | OWNER chốt 2026-12-12 |

### B4 — bảng đối chiếu phần đã có và phần cần xác minh

| E | DEC | PR @ SHA | Tệp công cụ/test | Phần hoãn hoặc cần xác minh |
| --- | --- | --- | --- | --- |
| E20 | DEC-0035 | TK-0043, #130 @ 9899902 | `tools/validate.py`, `tools/tests/test_validate_core.py` | Duyệt lý do tại PLAN_GO chưa xác minh. |
| E23 | DEC-0035 | TK-0045, #138 @ 8c84d2a; TK-0073 #157 @ 9b372ef; TK-0074 #158 @ 91eb773 | `tools/hooks/pre-push`, `tools/tests/test_hooks_secret.py`, `tools/injection_scan.py`, `tools/tests/test_injection_scan.py` | Kiểm hook bị bỏ qua qua github_audit và phần TK-0056 chưa xác minh. |
| E24 | DEC-0035 | TK-0046, #162 @ 5f96465 | `01_plan/SPEC_TOOLS.md`, `harness/rules/WORKER.md` | Chưa thấy kiểm máy cho toàn bộ danh sách binary. |
| E33 | DEC-0032 | TK-0059, #104 @ 0306734 | `tools/verify_doc_artifact.py`, `tools/validate_task_schema.py`, test tương ứng | Checker ngữ nghĩa PLAN_GO hoãn Đợt 2. |
| E36 | DEC-0032 | TK-0055, #127 @ 1441681; TK-0059, #104 @ 0306734 | `harness/exit_codes.json`, `tools/verify_doc_artifact.py`, `tools/tests/test_verify_doc_artifact.py` | Mới xác minh một số kiểm dùng 66, chưa xác minh mọi công cụ. |
| E37 | DEC-0032 | TK-0042, #124 @ a47f692; TK-0045, #138 @ 8c84d2a | `tools/hooks/pre-push`, `tools/tests/test_hooks_secret.py` | Mới thấy ON_CRASH ở pre-push; chưa chứng minh mọi hook. |
| E38 | DEC-0032 | TK-0046, #162 @ 5f96465; TK-0044, #134 @ 771838b; TK-0050, #220 @ fdc8529 | `tools/c_checks.py`, `tools/tests/test_c_checks.py` | Kiểm tên tệp bí mật không phân biệt hoa thường chưa xác minh; luật đọc trước khi sửa cho tuyến free hoãn Đợt 2. |
| E39 | DEC-0032 | TK-0073, #157 @ 9b372ef; TK-0074, #158 @ 91eb773 | `tools/injection_scan.py`, `tools/tests/test_injection_scan.py`, `tools/ci/run_checks.py` | Chặn 06_sources hoãn Đợt 2. |
| E40 | DEC-0032 | TK-0042, #124 @ a47f692; TK-0043, #130 @ 9899902 | `harness/schemas/run.schema.json`, `tools/validate.py`, `tools/tests/test_validate_core.py` | Chỉ mô tả claim được kiểm trong code. |
| E43 | DEC-0032 | TK-0059, #104 @ 0306734; TK-0043, #130 @ 9899902; TK-0050, #220 @ fdc8529 | `tools/verify_doc_artifact.py`, `tools/validate_task_schema.py`, `tools/tests/test_c_checks.py` | Ruleset JSON/script hoãn Đợt 2; chưa chứng minh toàn bộ cổng có đối chứng, phát hiện danh sách bị cắt hay runner assertion. |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Đưa điều tra điểm dừng 15% vào Đợt 2; đo lại trước khi kết luận nguyên nhân, không tạo thẻ trong PR này.
- Đ5-C chỉ chốt danh sách; mỗi PR chuyển phần đã xác minh về repo mẹ mang theo test.
- OWNER bật verify bắt buộc trên main; LEAD kiểm sau khi OWNER bật.
<!-- END: CONSEQUENCES -->

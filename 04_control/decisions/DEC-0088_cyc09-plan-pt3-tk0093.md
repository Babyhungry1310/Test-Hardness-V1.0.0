---
schema: 1
id: DEC-0088
date: "2026-12-22"
title: "CYC-09: cập nhật PLAN, tách PT-3 và phạm vi workflow của TK-0093"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0082#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, SRC-0010, harness/rules/LEAD.md, harness/HARNESS.md, 01_plan/PLAN.md, TK-0093, TK-0090, TK-0088, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, plan, pt-3, tk-0093, workflow, product-paths]
---
## Status (newest first)
- 2026-12-22 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
TK-0090 R1 BLOCKED, hồ sơ đã merge (PR #252). PLAN cần thêm TK-0093; LEAD luật 24 đòi DEC, dòng trạng thái và tăng version khi sửa plan đã duyệt. TK-0093 ghi `.github/workflows/`, ngoài `product_paths` của `harness.yaml`, trong khi LEAD luật 22 và `harness/HARNESS.md` mục dự án code giới hạn `write_scope` trong `product_paths` và `03_output/CYC-nn/checks/`. `harness/schemas/harness.schema.json` không nhận đường dẫn bắt đầu bằng dấu chấm trong `product_paths`.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Thêm hai workflow vào `product_paths`: `harness.yaml` sai schema của khung.
- Sửa schema trong `harness/`: đổi khung trong chu kỳ thử, ngoài phạm vi.
- Cho ngoại lệ hẹp bằng DEC, giữ nguyên `harness.yaml` và schema. OWNER chọn.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. PLAN lên version 14: thêm TK-0093 và lịch B4; gom TK-0089, TK-0092 theo DEC-0082 Đ9.
2. Tách PT-3 thành hai phần. Phần 1: thẻ TK-0093. Phần 2: thẻ TK-0088 ở PR `lead/` sau, merge trước Run TK-0093, sửa PLAN theo LEAD luật 24. Thứ tự Run giữ nguyên: TK-0090, TK-0093, TK-0088.
3. Phạm vi TK-0093 gồm đúng `.github/workflows/verify.yml` và `.github/workflows/test.yml`. `verify.yml` giữ chỉ `pull_request`; `test.yml` chạy khi `main` thay đổi. Việc này khác vai trò của `test.yml` ở `harness/HARNESS.md` mục dự án code và rộng hơn SRC-0010 §5.2 một tệp; chỉ áp cho TK-0093, không sửa `harness/`.
4. Ngoại lệ chỉ cho phần "chỉ ghi trong `product_paths`" của LEAD luật 22 và dòng phạm vi ghi ở `harness/HARNESS.md` mục dự án code; phần còn lại của luật giữ nguyên. Chỉ cho TK-0093 và đúng hai tệp ở mục 3, gồm cả lần chạy lại theo DEC-0082 B5 nếu có. Hết hiệu lực khi TK-0093 DONE đã merge hoặc bị hủy. Không sửa `harness.yaml`, không mở rộng cho task hay tệp khác.
5. `.github/` vẫn là vùng 🔒. Trước Run TK-0093 cần lệnh trực tiếp của OWNER, xác nhận hai lần (WORKER luật 5); Run khai `touched_protected: "yes"`.
6. DEC này không cấp Go cho TK-0090 R2 hay TK-0093, không miễn kiểm định, gate, review hoặc test nào, không thêm ngoại lệ gate, không hợp thức hóa việc đã làm trước khi có hiệu lực.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge PR hợp lệ. PR tiếp theo cập nhật thẻ TK-0090 cho R2 và `02_work/cycles/CYC-09.md`; merge trước khi Go R2. STATE bỏ DEC-0078 khỏi danh sách gần đây; DEC-0078 vẫn ACTIVE.
<!-- END: CONSEQUENCES -->

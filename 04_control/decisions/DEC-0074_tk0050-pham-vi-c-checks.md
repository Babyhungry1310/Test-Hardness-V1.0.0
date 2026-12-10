---
schema: 1
id: DEC-0074
date: "2026-12-10"
title: "TK-0050: pham vi C5, C7, C12, C13 Dot 1; tach noi CI (TK-0086) va H3-7 (TK-0087)"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0070
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0050
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  - tools/validate.py
keywords: [tk-0050, c5, c7, c12, c13, h3-7, ci]
---
## Status (newest first)
- 2026-12-10 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | SRC-0003 dòng TK-0050 gộp C5, C7, C12, C13, nối CI và nén output H3-7; không có khối YAML cho TK-0050. | SRC-0003 |
| A2 | Tại base sau TK-0049: `harness/rules/WORKER.md` 54/50 dòng, `01_plan/PLAN.md` 121/120, `01_plan/SPEC_TOOLS.md` 85/80, hai DSC và hai run vượt giới hạn. | đo trên `main` |
| A3 | Chạy thử C5 trên 201 commit của `main`: 3 lần sửa dòng cũ của sổ (RSK-0004 hai lần, DEC-0032). Thêm nội dung vào thân sổ (đóng RSK-0007, dòng B3-fill DEC-0057) là thực hành đang có. | thử trước của LEAD |
| A4 | `tools/ci/run_checks.py` là cổng A′ (DEC-0055): chỉ hook pre-push và quét bí mật. | DEC-0055 |
| A5 | Mục 8.4 cấm ghi chú cả trong code bàn giao; `tools/*.py` hiện có docstring và dòng `#`. | DATA_CONTRACT 8.4 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): TK-0050 chỉ làm C5, C7, C12, C13 trong `tools/validate.py` qua `tools/c_checks.py`; nối CI và H3-7 thành thẻ riêng.
- E2: giữ nguyên dòng SRC-0003: vượt `write_scope` ≤ 5 tệp và trộn cổng A′ với validate.
- E3: C5 nghiêm theo chữ (mọi dòng thêm phải là dòng trạng thái): chặn thực hành ghi chú đóng rủi ro trong thân sổ; cần đổi quy trình trước.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | TK-0050 làm C5, C7, C12, C13 Đợt 1 (W1, `task/`, depends_on TK-0049). TK-0086 nối `validate` vào CI bằng bước riêng trong `.github/workflows/verify.yml` (`lead/` + 🔒, depends_on TK-0050). TK-0087 nén output H3-7 (depends_on TK-0050), xong độc lập. TK-0051 depends_on TK-0050 và TK-0086. | OWNER chốt 2026-12-10 |
| B2 | C5 với sổ `DEC`, `RSK`, `REQ`, `DSC` đã có ở base: giữ nguyên nội dung và thứ tự mọi dòng cũ; dòng trạng thái mới chỉ chèn ngay dưới `## Status (newest first)`; dòng không phải trạng thái được thêm. Đóng sổ: thêm trạng thái đóng và chuyển đúng thư mục kho lạnh trong cùng PR, một chiều. `DSC` không có kho lạnh: xóa là FAIL. `01_plan/PLAN.md` không tính là sổ. | OWNER chốt 2026-12-10 |
| B3 | C7 kiểm tệp thêm hoặc sửa trong diff theo trần từng loại (bảng `LIMITS` trong `tools/c_checks.py`, test đối chiếu cây `harness/HARNESS.md`; `harness/rules/LEAD.md` thêm trần 1300 từ, `split()`). Chỉ miễn cho sổ đã vượt trần ở base khi toàn bộ thay đổi là thêm dòng trạng thái hợp lệ theo C5. Sổ lần đầu vượt trần trong PR vẫn bị chặn. | OWNER chốt 2026-12-10 |
| B4 | C13 Đợt 1, tệp thêm hoặc sửa trong diff, loại task, run, DEC, RSK, REQ, DSC, RVW. Đã kiểm: khóa YAML đầu tệp ngoài `properties` của schema; chú thích YAML `#` (ngoài chuỗi); thiếu tệp schema của loại khi repo có `harness/schemas/`. Chưa kiểm (hoãn): kiểu và giá trị theo schema (G10 kiểm cho run), mục Markdown ngoài mẫu, code, JSON, CSV. Neo `ANCHOR` là ngoại lệ. Đây là tạm miễn mục 8.4 cho phần chưa kiểm; trường `waives` chỉ nhận mã TK nên ghi tại đây. | OWNER chốt 2026-12-10 |
| B5 | C12 chạy khi diff chạm `harness/VERSION` hoặc `harness/HARNESS.md`: đọc cả hai ở bản sau thay đổi; chỉ đạt khi có đủ hai giá trị và khớp nhau. | OWNER chốt 2026-12-10 |
| B6 | Không mở thẻ rút gọn trước TK-0050. Thẻ nào sửa `harness/rules/WORKER.md`, `01_plan/PLAN.md` hoặc `01_plan/SPEC_TOOLS.md` phải đưa chính tệp đó về trần trước khi đóng task; ghi điều kiện vào `done_when` của thẻ đó. | OWNER chốt 2026-12-10 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- SRC-0003 có khối YAML cho TK-0050; gate chạy `--task TK-0050`.
- TK-0086, TK-0087 soạn khối YAML khi tới lượt, cùng PR thẻ.
- SRC-0003 và STATE ghi TK-0051 depends_on [TK-0050, TK-0086].
<!-- END: CONSEQUENCES -->

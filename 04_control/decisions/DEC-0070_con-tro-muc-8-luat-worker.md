---
schema: 1
id: DEC-0070
date: "2026-12-07"
title: "Cập nhật con trỏ mục 8.x sau TK-0077 và luật WORKER: ba thẻ TK-0080..TK-0082, phần LEAD.md gộp vào TK-0049"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0069"
supersedes: ""
cancels: []
waives: []
affects: [TK-0080, TK-0081, TK-0082, TK-0049, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md"]
keywords: [muc-8, data-contract, con-tro, luat-worker, tu-kiem-the, version]
---
## Status (newest first)
- 2026-12-07 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | TK-0077 R2 đã chuyển mục 8 sang `harness/DATA_CONTRACT.md`, giữ số 8.1–8.4; `HARNESS.md` giữ tiêu đề `## 8` và dòng chuyển hướng. Chỗ nhắc cũ vẫn dẫn đúng qua dòng chuyển hướng. | #198 |
| A2 | Ngoài `HARNESS.md` và `LEAD.md`, 9 tệp còn nhắc mục 8.1–8.4 của `HARNESS.md`, có chỗ ghi tên tệp, có chỗ không. Không tệp nào thuộc `freeze_manifest.json` hay bảng A7 của DEC-0064. | grep trên `main` |
| A3 | Không sửa: `RATIONALE.md` (không nhắc mục 8), `DATA_CONTRACT.md` (tự trỏ 8.4), `LEGACY_TERMS.md` và `MAIN_PROTECTION.md` (mục 8 của tệp khác), DEC, DSC, SRC (bản ghi lịch sử). | grep trên `main` |
| A4 | TK-0049 viết lại `LEAD.md` xuống ≤ 1300 từ và đã có `VERSION`, `HARNESS.md` trong `write_scope`. | SRC-0003 |
| A5 | DEC-0069 B4 hẹn ghi danh sách tự kiểm thẻ vào luật LEAD bằng một thẻ riêng. Các Run gần đây gặp lỗi về mã hóa trên Windows, cờ của `validate` và mũi tên trong `done_check`. | DEC-0068, DEC-0069 |
| A6 | `write_scope` tối đa 5 mục (`task.schema.json`). Các PR trước sửa `harness/` đều nâng `VERSION`; C12 chỉ đòi `VERSION` khớp dòng `Phiên bản` của `HARNESS.md`. | `task.schema.json`; lịch sử `harness/VERSION` |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): ba thẻ (luật WORKER; 5 tệp `harness/`; 2 tệp `schemas/` và 2 tệp `01_plan/`), phần `LEAD.md` và `HARNESS.md` gộp vào TK-0049, một lần nâng `VERSION` ở TK-0049.
- Mỗi thẻ tự nâng `VERSION`. Không chọn: mỗi thẻ mất 2 ô `write_scope` cho `VERSION` và `HARNESS.md`, thành 4–5 thẻ.
- Sửa `LEAD.md` ngay trong thẻ luật. Không chọn: TK-0049 viết đè.
- Để nguyên, chờ lần nâng cấp sau. Không chọn: chỗ nhắc không tên tệp ("mục 8.4") dễ đọc nhầm khi `HARNESS.md` không còn nội dung mục 8.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Lập TK-0080 (thêm luật 15–18 vào `WORKER.md`), TK-0081 (5 tệp `harness/`), TK-0082 (`schemas/EVOLUTION.md`, `schemas/STATUS_GRAMMAR.md`, `01_plan/SPEC_ORCA_PROMPT.md`, `01_plan/SPEC_TOOLS.md`) theo bản thẻ trong SRC-0003. | OWNER chốt 2026-12-07 |
| B2 | Con trỏ mục 8.x trong `LEAD.md` và `HARNESS.md`, cùng luật tự kiểm thẻ của LEAD (DEC-0068 B5, DEC-0069 B4), đưa vào ràng buộc TK-0049. | OWNER chốt 2026-12-07 |
| B3 | TK-0080..TK-0082 không nâng `VERSION`; TK-0049 nâng một mức gồm cả ba thẻ. | OWNER chốt 2026-12-07 |
| B4 | Thứ tự: TK-0080 → TK-0081 → TK-0082 → TK-0049 → TK-0050. Mỗi Run cần lệnh 🔒 riêng do OWNER cấp khi Run bắt đầu. | OWNER chốt 2026-12-07 |
| B5 | Kết quả tự kiểm (DEC-0068 B5, DEC-0069 B4) cho ba thẻ, 2026-12-07, `main` `d39ed19`: (1) `write_scope` 1, 5, 4 mục, không trùng manifest hay A7; (2) không ràng buộc nào chứa chuỗi hex dài; (3) hồ sơ hook cho `findings` rỗng với bản thẻ và với 10 tệp sau khi áp thử; (4) mỗi thẻ ghi tệp có hit kế thừa; (5) không hằng số SHA mới. | LEAD chạy |
| B6 | Thẻ theo mẫu lượt thường (luật LEAD 28): BLOCKED lần một thì sửa thẻ kèm DEC; lần hai thì hỏi OWNER. | OWNER chốt 2026-12-07 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- `harness/VERSION` giữ 1.1.3 tới TK-0049.
- Mã TK-0078 vẫn để dành cho thẻ sửa regex E20.
- O3.4 vẫn tắt.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0067
date: "2026-12-07"
title: "TK-0048: ghi nhận R3 BLOCKED, hủy TK-0048, lập thẻ TK-0079 không sửa tệp đóng băng, TK-0077 đổi depends_on"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0066"
supersedes: ""
cancels: [TK-0048]
waives: []
affects: [TK-0048, TK-0079, TK-0077, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md", "02_work/runs/TK-0048_R3_BLOCKED.md"]
keywords: [tk-0048, tk-0079, blocked, tep-dong-bang, freeze-manifest, luat-lead-28]
---
## Status (newest first)
- 2026-12-07 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Run TK-0048 R3 (lượt cuối theo DEC-0066 B6) nộp BLOCKED. Thẻ yêu cầu thêm một dòng vào `harness/schemas/POINTER_GRAMMAR.md`; tệp này có trong `tools/tests/data/freeze_manifest.json` với blob cũ. Sau khi sửa, pytest đầy đủ có 6 test mới hỏng: `test_storage_freeze` (5) và `test_trace_open` (1). Manifest nằm ngoài `write_scope` và ngoài lệnh 🔒 của OWNER nên WORKER dừng đúng. Nguyên nhân ở thẻ, không ở WORKER. | `02_work/runs/TK-0048_R3_BLOCKED.md` |
| A2 | Mọi kiểm khác của R3 đạt: digest khối phụ lục A–D khớp `sha256:fd87c424a3ea9aaafa963df8a9d0cbbfdf283bd53ab634db16f6ffa71ceb0542` (DEC-0066 A7); quét không có lý do mới; hồ sơ hook rỗng; `validate` PASS; `run_checks` OK; test của thẻ 2 passed; đối chứng DEC-0045 hai bản sao đều FAIL. | `03_output/CYC-08/checks/TK-0048_R3_*.txt` |
| A3 | PR #188 (nhánh R3 gộp kết quả tác phẩm và hồ sơ) đã đóng không merge theo OWNER; hồ sơ R3 lên PR `lead/` riêng (#189), như #185 và #186. | #188, #189 |
| A4 | DEC-0064 B4: 33 tệp ở bảng A7 (gồm `tools/tests/data/freeze_manifest.json`, lớp TX) không được sửa; sửa chỉ theo DEC-0053 và cần DEC hoặc lệnh OWNER. `POINTER_GRAMMAR.md` có trong manifest đóng băng. | DEC-0064 A7, B4 |
| A5 | Luật LEAD 28: sau BLOCKED, hủy thẻ kèm DEC ghi mã ở `cancels`. DEC-0066 B6: R3 BLOCKED thì hủy TK-0048, không có R4. | `harness/rules/LEAD.md` luật 28; DEC-0066 B6 |
| A6 | Kiểm thử của LEAD (không phải Run): trên `main` `2cefbde`, áp bốn tệp `HARNESS.md`, `RATIONALE.md`, `VERSION`, `test_harness_split.py` từ nhánh R3 và không sửa `POINTER_GRAMMAR.md`: `test_storage_freeze`, `test_trace_open`, `test_harness_split` 11 passed, `validate --strict --drift` PASS. Không công cụ nào trong `tools/` đọc nội dung bảng mục 3 của `POINTER_GRAMMAR.md`; chỉ `test_trace_open.py` liệt kê tệp này là tệp đóng băng. | LEAD thử 2026-12-07 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- D1 (chọn, có sửa): hủy TK-0048, lập thẻ TK-0079 không sửa `POINTER_GRAMMAR.md`, giữ TK-0077 và đổi `depends_on`.
- D2: hủy cả TK-0048 và TK-0077, lập lại hai thẻ. Không chọn: TK-0077 chưa có Run nào, hủy rồi lập lại chỉ thêm một lần sửa SRC-0003.
- R4 trên TK-0048 với manifest trong `write_scope`. Không chọn: sửa tệp đóng băng cần DEC theo DEC-0064 B4 và OWNER đã không mở ngoại lệ.
- Sửa định nghĩa tệp đóng băng cho `POINTER_GRAMMAR.md`. Không chọn: việc này là thẻ riêng về sau.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Ghi nhận nguyên nhân R3 BLOCKED: thẻ TK-0048 sửa tệp đóng băng (A1, A4); LEAD không đối chiếu `write_scope` với `freeze_manifest.json` và bảng A7 của DEC-0064 khi sửa thẻ ở DEC-0066. Không do WORKER. | OWNER chốt 2026-12-07 |
| B2 | Hủy TK-0048 (`cancels: [TK-0048]`). Hồ sơ R1, R2, R3 giữ nguyên trong `02_work/runs/`. | OWNER chốt 2026-12-07 |
| B3 | Lập thẻ mới TK-0079 trong SRC-0003 thay TK-0048: cùng mục tiêu chuyển phụ lục A–D sang `harness/RATIONALE.md`, nhưng `write_scope` chỉ còn 4 tệp: `harness/HARNESS.md`, `harness/RATIONALE.md`, `harness/VERSION`, `tools/tests/test_harness_split.py`. Không sửa `POINTER_GRAMMAR.md`; `freeze_manifest.json` không vào `write_scope`. Dòng định nghĩa con trỏ sang RATIONALE đặt ở câu đầu của `RATIONALE.md` (và trong câu chuyển hướng ở `HARNESS.md`). Giữ các ràng buộc quét kế thừa và SHA 12 ký tự của DEC-0066 B4, B5. Digest khối phụ lục A–D của R3 (A2) là giá trị đối chứng. | OWNER chốt 2026-12-07 |
| B4 | Muốn sửa ngữ pháp con trỏ (thêm dòng `harness/RATIONALE.md` vào bảng mục 3 của `POINTER_GRAMMAR.md`) thì làm một thẻ riêng về sau, kèm DEC xử lý sửa tệp đóng băng theo DEC-0064 B4. | OWNER chốt 2026-12-07 |
| B5 | Giữ TK-0077, chỉ sửa thẻ: `depends_on` đổi từ `[TK-0048]` sang `[TK-0079]`; thêm bước rà tệp đóng băng. TK-0077 chưa có Run nào nên không hủy. | OWNER chốt 2026-12-07 |
| B6 | Quy tắc LEAD mới: trước khi giao bất kỳ thẻ nào, LEAD đối chiếu `write_scope` với `tools/tests/data/freeze_manifest.json` và bảng A7 của DEC-0064; trùng thì sửa thẻ trước, không giao. LEAD ghi kết quả rà vào lời giao. Đây là lần thứ ba lỗi nằm ở thẻ hoặc đặc tả. Ghi vào luật WORKER hay LEAD (vùng 🔒) để một thẻ riêng sau; trước đó áp dụng theo DEC này. | OWNER chốt 2026-12-07 |
| B7 | Kết quả rà của LEAD cho TK-0079 và TK-0077 (2026-12-07): `write_scope` của TK-0079 (`harness/HARNESS.md`, `harness/RATIONALE.md`, `harness/VERSION`, `tools/tests/test_harness_split.py`) và của TK-0077 (`harness/HARNESS.md`, `harness/DATA_CONTRACT.md`, `harness/VERSION`, `tools/tests/test_harness_split.py`) không trùng mục nào của `freeze_manifest.json` và không trùng 33 tệp A7. | LEAD rà trên `main` `2cefbde` |
| B8 | Hồ sơ R3 đã lên PR `lead/` riêng (#189), không lẫn kết quả tác phẩm. Lệnh 🔒 cho TK-0079 OWNER cấp riêng khi Run bắt đầu; lệnh 🔒 R3 đã hết hiệu lực khi Run báo BLOCKED. | OWNER chốt 2026-12-07 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Thứ tự: TK-0079 rồi TK-0077, rồi TK-0049, TK-0050. TK-0079 là Run R1 (số Run theo mã thẻ), nhãn loop đầu `L01`.
- `harness/VERSION` vẫn 1.1.1 ở `main`; dự kiến 1.1.2 sau TK-0079 và 1.1.3 sau TK-0077.
- Mã TK-0078 để dành cho thẻ sửa regex E20 đang chờ ý kiến chuyên gia.
- O3.4 vẫn tắt.
<!-- END: CONSEQUENCES -->

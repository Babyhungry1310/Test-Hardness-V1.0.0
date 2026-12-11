---
schema: 1
id: DEC-0075
date: "2026-12-11"
title: "TK-0087: nen output H3-7 bang tools/luu_output.py; nhanh task/ T2"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0074
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0087
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  - tools/luu_output.py
keywords: [tk-0087, h3-7, luu-output, log]
---
## Status (newest first)
- 2026-12-11 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | H3-7: output thô ghi vào tệp kèm hash; ngữ cảnh chỉ giữ tóm tắt, đường dẫn và hash; FAIL lưu đủ, ngữ cảnh nhận đầu và đuôi. | upstream 03 mục 7; SRC-0002 |
| A2 | SRC-0003 ghi TK-0087 là `lead/`, nhưng việc là mã trong `tools/` (thuộc `product_paths`), có subprocess cần thử trên Linux và Windows. | SRC-0003; DEC-0074 B1 |
| A3 | G7 trong `tools/gate.py` chỉ giữ 3 dòng cuối của `verify` trước khi in; bọc bên ngoài gate chỉ lưu được những gì gate in ra. | `tools/gate.py` G7 |
| A4 | DEC-0072 B4 đo thời gian `tools/tests` bằng `Measure-Command` theo quy trình trong STATE. | DEC-0072; STATE |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): công cụ bọc lệnh mới `tools/luu_output.py` + test + README; log thô ngoài repo.
- E2: sửa `gate.py`, `validate.py` tự ghi bản đủ: đụng phạm vi thẻ tồn đọng của `gate.py`.
- E3: commit log đủ vào `03_output`: repo nặng, nguy cơ lộ đường dẫn hoặc tên người dùng.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | TK-0087 làm `tools/luu_output.py`, `tools/tests/test_luu_output.py` và mục README. Tiêu chí: lưu nguyên byte đầu ra gộp của lệnh được bọc. Thu log nội bộ G7 thuộc thẻ phụ trách `tools/gate.py`, không thuộc TK-0087. | OWNER chốt 2026-12-11 |
| B2 | Log thô ở `<project>.local`, tên theo task, run, tên lần gọi và số thứ tự; không ghi đè. Bằng chứng trong `03_output` ghi đường dẫn tương đối, số byte và SHA-256 đủ 64 ký tự. Reviewer ở máy khác được cấp bản log khi đối chiếu. Phần trích đầu và đuôi phải qua quy tắc bảo mật trước khi đưa vào Git hoặc chat. | OWNER chốt 2026-12-11 |
| B3 | Phần trích: FAIL 10 dòng đầu và 30 dòng cuối, không lặp dòng khi output ngắn; PASS 1 dòng cuối; trần 8 KiB, vượt thì ghi rõ đã rút gọn. | OWNER chốt 2026-12-11 |
| B4 | Mã thoát: lệnh con chạy xong và log ghi đủ thì trả nguyên mã. Không khởi chạy được (127), hết thời gian (124, dừng cả cây tiến trình) hoặc lỗi wrapper/ghi đĩa (125): báo lỗi wrapper, mã khác 0, đánh dấu `LOG_CHUA_DAY_DU`. | OWNER chốt 2026-12-11 |
| B5 | Hai đợt: TK-0087 chỉ có công cụ. Thẻ Run kế tiếp ghi rõ lệnh nào bọc và log nào làm bằng chứng; chỉ bọc `verify` riêng khi quy trình có lần gọi đó. Luật chung vào `harness/rules/WORKER.md` ở thẻ rút gọn sau (DEC-0074 B6). | OWNER chốt 2026-12-11 |
| B6 | TK-0087 đổi từ `lead/` (SRC-0003) sang `task/`, hạng T2; độc lập với TK-0051. L5.1 ghi cả SHA được đo và lệnh thực chạy. | OWNER chốt 2026-12-11 |
| B7 | DEC-0072 B4 giữ `Measure-Command` là phép đo chính thức; thời gian của wrapper chỉ để chẩn đoán. | OWNER chốt 2026-12-11 |
| B8 | TK-0087 đóng khi chứng minh trên Linux và Windows: log khớp từng byte, tóm tắt có giới hạn, trạng thái báo đúng; Windows gồm ca hết thời gian có tiến trình con và ca hai lần gọi trùng tên. | OWNER chốt 2026-12-11 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- SRC-0003 có khối YAML TK-0087; gate chạy `--task TK-0087`.
- Thẻ tồn đọng của `tools/gate.py` thêm mục thu log nội bộ G7.
<!-- END: CONSEQUENCES -->

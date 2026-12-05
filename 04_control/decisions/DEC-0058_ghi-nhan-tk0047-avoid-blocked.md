---
schema: 1
id: DEC-0058
date: "2026-12-05"
title: "Ghi nhận TK-0047 R2, khép kế hoạch Avoid Blocked, chuyển việc còn mở"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0057#CONSEQUENCES"
supersedes: ""
cancels: []
waives: []
affects: [TK-0047, TK-0067, TK-0044, DEC-0033, DEC-0053, DEC-0055, DEC-0057, "02_work/cycles/CYC-08.md", "04_control/STATE.md"]
keywords: [tk-0047, avoid-blocked, c9, ghi-nhan, quy-uoc-bang-chung]
---
## Status (newest first)
- 2026-12-05 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | TK-0047 R2 merge ở #168 (`10fd24d16334860f71d9c82eddd5d4bc4b0a515b`). Sau merge, `python tools/validate.py --base origin/main --json` trên main trả `{"status": "PASS", "c9": "PASS", "issues": []}`. | `git log`; lệnh chạy trên main |
| A2 | CI A′ của #168 chặn vì blob `37b2c7b1acc1` (bản L03 của `TK-0047_R2_tk0018_r3.txt`, dòng `probe_head` là mã đầy đủ 40 ký tự hex của commit tạm) bị Hex High Entropy String bắt. CI quét mọi blob của các commit chưa có trên main nên sửa bằng commit mới không đủ. Lịch sử nhánh được gộp thành một commit, chỉ đổi dòng đó thành 12 ký tự kèm "commit tạm, không lưu"; code trùng sản phẩm L05. Lịch sử cũ lưu trong bundle `tk0047_r2_lich_su_cu_6468482.bundle` (sha256 `1acb9795dd7ad6689bb6eaf9ce656cd3e9abf2ef47112f1be3cd6e9d87b64238`). | `tools/ci/run_checks.py`; log CI #168 |
| A3 | Bằng chứng `TK-0047_R2_L03.txt` bị ghi đè ở L05, mất số liệu L03 gốc (còn tra được trong bundle ở A2). | Diff #168 |
| A4 | DEC-0057 B3 được điền ở #170: chấp nhận Grok làm WORKER cho TK-0047 R2 và L05, chỉ áp cho task này. | `git log b4bc1c1 -1` |
| A5 | Kế hoạch Avoid Blocked: các thẻ TK-0045…TK-0047 đã qua soát V2 và merge (TK-0056 tách thành TK-0073, TK-0074). Không đạt điều kiện "không có PR nâng max_loops" (TK-0045, TK-0070, TK-0047). G11 trên máy sạch không còn test hỏng; gate trên Windows của WORKER còn ghi 16 test hỏng kế thừa. Kiểm máy B9 trước O3.4 chưa làm. | Gate các PR #138–#168; DEC-0055 |
| A6 | `04_control/STATE.md` trên main dài 506 từ, vượt trần 300 từ của DEC-0033 mục F. Nguyên nhân: `tools/drift_check.py` (C6, TK-0044) bắt mục 2 và mục 3 chép đúng tiêu đề mọi RSK đang mở và 9 DEC ACTIVE mới nhất, nên không thể vừa đúng C6 vừa dưới 300 từ. `02_work/cycles/CYC-08.md` thiếu TK-0046, TK-0047, TK-0070…TK-0074. | `len(split())`; `tools/drift_check.py`; file trên main |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): một PR `lead/` ghi nhận TK-0047, khép Avoid Blocked, chuyển các việc còn mở thành việc riêng không chặn Bước 4, đồng bộ CYC-08 và STATE.
- B: giữ Avoid Blocked mở tới khi xong O3.4 và TK-0067. Không chọn: hai việc này không chặn TK-0048.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | TK-0047 R2 DONE. C9 PASS trên main mở cổng vào TK-0048 (Bước 4). | OWNER chốt 2026-12-05 |
| B2 | Việc gộp lịch sử nhánh #168 ở A2 không tính là loop: code không đổi, chỉ đổi một dòng bằng chứng. | OWNER chốt 2026-12-05 |
| B3 | Quy ước bằng chứng từ nay: (1) commit tạm không có trong repo ghi SHA 12 ký tự kèm "commit tạm, không lưu"; (2) WORKER chạy `python tools/ci/run_checks.py --base <base> --head <HEAD>` trên máy trước khi đẩy; (3) mỗi loop giữ file bằng chứng riêng, không ghi đè bằng chứng của loop trước. | OWNER chốt 2026-12-05 |
| B4 | Khép kế hoạch Avoid Blocked. Việc còn mở thành việc riêng, không chặn Bước 4: TK-0067 (SAME_MODEL, trước Đ5-C); O3.4 theo DEC-0055 kèm kiểm máy B9; điều tra 16 test hỏng chỉ có trên Windows ở G11; quy ước Hex theo DEC-0053 và B3; đổi nguồn số run (P4) và tối ưu hook (khảo sát A/B) để đợt sau. | OWNER chốt 2026-12-05 |
| B5 | Đồng bộ `CYC-08.md` tới TK-0047. `STATE.md` theo phép chiếu C6 của `drift_check.py` cho mục 1, 2, 3, 5; trần 300 từ của DEC-0033 mục F chỉ còn áp cho phần viết tay (mục 4), mục 4 giữ ngắn. | OWNER chốt 2026-12-05 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Kế tiếp: TK-0048 (Bước 4). Phiếu WORKER từ nay có bước chạy `run_checks.py` trước khi đẩy (B3).
<!-- END: CONSEQUENCES -->

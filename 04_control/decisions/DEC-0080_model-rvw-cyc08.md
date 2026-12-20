---
schema: 1
id: DEC-0080
date: "2026-12-12"
title: "Kết thúc ngoại lệ Đ5-C và chuẩn bị RVW-CYC-08"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0079
supersedes: ""
cancels: []
waives: []
affects: [04_control/STATE.md, 04_control/MODEL_CATALOG.md, 03_output/CYC-08/checks/RVW-CYC-08.md]
keywords: [model, rvw, cyc-08]
---
## Status (newest first)
- 2026-12-12 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- DEC-0039 B3 hết hiệu lực tại Đ5-C. DEC-0079 đã chốt Đ5-C.
- Hồ sơ TK-0040 R1 ghi GPT-6.2 và TK-0041 R2 ghi codex. Hai cửa sổ usageHistory dưới đây chỉ chứng minh có các model quan sát được trong cửa sổ, chưa xác minh actual cho Run.
<!-- END: CONTEXT -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Sửa đúng dòng Bước 5 ở mục 4 STATE, ghi Đ5-C DONE (DEC-0079), tiếp RVW-CYC-08, CYC-08_PASS và digest. Mốc này tắt ngoại lệ DEC-0039 B3 trong validator. | OWNER chốt 2026-12-12 |
| B2 | Danh sách đối chiếu worker_models cho RVW-CYC-08: gpt-6-luna, gpt-6.1-terra, grok-4.5, gemini-3.8-flash, gemini-3.8-flash-n, claude-opus-5-5, claude-haiku-5-5, solar-mini-4-5, cùng các ứng viên chưa xác minh gpt-6.2-sol (TK-0040 R1), gpt-5.6-luna và gpt-6.1-sol (TK-0041 R2). Ghi rõ trạng thái ứng viên trong findings. | OWNER chốt 2026-12-12 |
| B3 | OWNER khai Worker của các Run CYC-08 ghi UNKNOWN là Gemini, ở mức khai báo chưa xác minh. Cho phép Grok 4.6 kiểm định phạm vi có Run UNKNOWN với điều kiện tự chạy lại verify của các task đó và TK-0040, TK-0041. Ghi SHA, lệnh, kết quả và mã thoát vào findings. Giữ nguyên hồ sơ Run lịch sử. | OWNER chốt 2026-12-12 |
| B4 | Bổ sung gpt-6.3-astra, claude-opus-5-5, claude-haiku-5-5, solar-mini-4-5 và gpt-6.2-sol vào catalog, ghi nguồn và trạng thái tuyến. | OWNER chốt 2026-12-12 |

Nguồn B2: 9Router usageHistory (+07:00), đọc bằng tools/usage_9router.py.
- TK-0040 R1, 2026-11-24 21:00–23:25: gpt-6-luna 332 dòng, gemini-3.8-flash 6 dòng.
- TK-0041 R2, 2026-11-25 06:55–09:25: gpt-6-luna 140 dòng, gpt-6.1-terra 54 dòng.
- gpt-6.3-astra, grok-4.6 và xai/grok-4.6 không xuất hiện trong cả hai cửa sổ. Ba mã ứng viên không quan sát được trong các cửa sổ tương ứng.
- OWNER chọn grok-4.6 làm REVIEWER dự kiến. Mã này khác mã gốc với toàn bộ danh sách đối chiếu và các ứng viên B2. Xác minh actual từ chính phiên Grok trước khi kiểm định.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Sau khi DEC merge, giao Grok 4.6 kiểm định CYC-08 theo REVIEWER.md và điều kiện B3.
- Ghi X1–X5 về Kaizen 2, PR #109 tiêu đề R1 chứa R2–R4 và TK-0041_R2_DONE.md ghi nhánh task/TK-0041-R1 vào findings.
<!-- END: CONSEQUENCES -->

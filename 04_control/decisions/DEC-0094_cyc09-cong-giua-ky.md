---
schema: 1
id: DEC-0094
date: "2026-12-25"
title: "CYC-09: cổng giữa kỳ, kết luận GO"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0082#ACCEPTANCE"
supersedes: ""
cancels: []
waives: [TK-0093]
affects: [DEC-0082, DEC-0089, DEC-0092, DEC-0093, TK-0091, TK-0095, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, midcycle-gate, go, gd3]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- TK-0091 R1 merge ở PR #271 (`eaa715f`), là Run cuối trước cổng (SRC-0010 §7.1).
- Điều kiện 5 không đạt nguyên văn: PR #257 merge khi 4 ca CI chưa chạy và job `test` trên `a2c2182` đỏ 5 ca (DEC-0092).
- TK-0088: tệp bằng chứng Linux ghi giờ xuất 2026-12-24 23:08 +0700, sau giờ Run bắt đầu 23:06:35. OWNER xác nhận ngày 2026-12-25: không có lượt Linux đúng gói nào chạy sớm hơn. Comment LEAD ở PR #269 có nêu một bản Linux sơ bộ không đưa vào repo, không ghi giờ hay gói; bản đó không được dùng làm bằng chứng.
- PR #241, #246, #251, #265, #266 được merge bằng tài khoản tác tử trước O-1. OWNER trả lời ngày 2026-12-25 cho cả năm PR: "Tôi làm hoặc ra lệnh". Repo không có bản ghi thao tác riêng cho từng PR.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Điều kiện 5: miễn yêu cầu nguyên văn và tính đạt; hoặc tính không đạt, kết luận REPLAN. OWNER chọn miễn.
- TK-0093 được ghi DONE khi `test` đỏ: coi là chấm đạt sai (NO-GO); hoặc không. OWNER chọn không.
- Bằng chứng Linux TK-0088: ghi là chỗ lệch; hoặc bổ sung tệp chạy sớm hơn. Không có tệp như vậy.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Tám điều kiện của DEC-0082 neo `ACCEPTANCE`:

| Điều | Kết luận | Bằng chứng |
| --- | --- | --- |
| 1 | Đạt | TK-0089 R2 DONE, PR #243 @ `0cf3031` |
| 2 | Đạt theo hồ sơ, có chỗ lệch đã ghi | TK-0092 R2 DONE, PR #250 @ `5c0a09f`; review trên head cuối chưa tìm thấy (DEC-0087) |
| 3 | Đạt theo hồ sơ | TK-0090 R2 DONE, PR #255 @ `2c84e4d`; `TK-0090_R2_L02_verify.txt` |
| 4 | Đạt | DEC-0093; `O1_bang-chung-quyen.md`; RSK-0004 `CLOSED` |
| 5 | Miễn yêu cầu nguyên văn, tính đạt cho cổng này | DEC-0092; job `test` trên `e2cf6a2` xanh; 4 ca backfill #261–#264 |
| 6 | Đạt, có chỗ lệch trình tự | TK-0088 R1 DONE, PR #269 @ `d9cebd4` |
| 7 | Đạt | TK-0091 R1 DONE, PR #271 @ `eaa715f`; `TK-0091_R1_L01_verify.txt`; job `test` trên `eaa715f` (run 51711586640) phải xanh trước khi merge DEC này |
| 8 | Đạt theo các mục 3 đến 6 dưới đây | bảng lỗi lọt ở mục 6 |

2. Miễn điều kiện 5 chỉ cho cổng này. Không sửa DEC-0082, không tiền lệ, không nói bốn ca đã chạy trước merge. Riêng cổng này, điều 5 được miễn tính là đạt khi áp B7 và Đ13 của DEC-0082. TK-0093 không tính là một lần chấm đạt sai.
3. Sai trình tự DEC-0089 mục 8 ở TK-0088: gói chưa có bằng chứng đạt Linux trước `Go`. Ghi là chỗ lệch, không hợp thức hóa hồi tố. Bằng chứng Linux và Windows của sản phẩm vẫn có trước merge.
4. Quyền: F01 đã ghi ở DEC-0085 E6, mức tác động vẫn chưa rõ. Năm PR ở Context được ghi theo lời OWNER. Token tác tử lúc soạn DEC này vẫn có scope `workflow` dù không có thẻ CI đang chạy, lệch DEC-0093 mục 8; OWNER bỏ scope này.
5. Ngoại lệ gate đã dùng theo hồ sơ: TK-0089 R1 (DEC-0082 B2, Run BLOCKED, trước DEC-0083), TK-0089 R2 và TK-0092 R1 (DEC-0083 C2, C4), TK-0092 R2 (DEC-0085 E2). Mọi loop của các Run CYC-09 có tệp bằng chứng trong `03_output/CYC-09/checks/`.
6. Bảng lỗi lọt tại cổng:

| Lỗi vào `main` | Phát hiện | Trạng thái |
| --- | --- | --- |
| PR #250: `TestTaskCard` thiếu danh tính committer khi rebase, đỏ 5 ca trên runner CI | sau merge, lộ ở job `test` của PR #257 | đã sửa ở TK-0094 (PR #260) |
| `validate` chạy từ thư mục con bỏ qua phép kiểm thẻ thiếu lịch mà không báo | review PR #271, trước merge, không chặn | còn mở |
| Thẻ thiếu lịch chưa commit không bị báo vì `validate` đọc HEAD | Run và review PR #271, trước merge | còn mở, đã khai |
| Symlink lạ trong thư mục thẻ gây traceback; CLI `batch_check` không bắt YAMLError của PLAN | review PR #271, trước merge, không chặn | còn mở |
| `luu_output` trả 125 thay 124 khi đọc lại log hỏng sau hết giờ; Ctrl+C không dừng cây tiến trình con (có từ trước) | review PR #269, trước merge, không chặn | còn mở |

7. Kết luận: **GO**. Mở GĐ3 trong phạm vi: LEAD lập bảng D2 → TK bằng PR `lead/` riêng; TK-0095 được xét `Go` khi có thêm một thẻ CYC-09 chưa xong trên `main` (DEC-0093). DEC này không cấp `Go`, không cho giao song song, không cho thử K5 và không nới gate, test hay review.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge; merge là OWNER chốt kết luận GO. CYC-09 đạt mức N (DEC-0082 B8); chưa đạt T, nên chưa được tạo `CYC-09_PASS`. STATE bỏ DEC-0085 khỏi danh sách gần đây, DEC-0085 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

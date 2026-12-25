---
schema: 1
id: DEC-0095
date: "2026-12-25"
title: "CYC-09: bảng D2 sang TK sau cổng giữa kỳ"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0094#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, DEC-0094, TK-0095, TK-0096, CYC-09, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, d2, gd3, k5]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- DEC-0094 kết luận GO và mở GĐ3 để LEAD lập bảng D2 → TK bằng PR `lead/` riêng (SRC-0010 §5.3, nguồn SRC-0004 Phần A).
- SRC-0004 soạn trước MODEL_POLICY 2.0.0 và DEC-0086; một số mục đã lỗi thời hoặc đã làm.
- `PLAN.md` đang đúng trần 120 dòng.
- OWNER trả lời bốn câu của LEAD ngày 2026-12-25: bảng thu gọn; giữ D2-06, D2-07 bản thu gọn trước K5; tuyến thử K5 là Haiku; chưa có kết quả K5 thì giữ CYC-09 mở.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Bảng D2: thu gọn; hoặc làm đủ mười mục kèm DEC sửa DEC-0086 và ngoại lệ phạm vi. OWNER chọn thu gọn.
- D2-06, D2-07: giữ bản thu gọn; hoặc miễn điều kiện trước K5 của DEC-0082. OWNER chọn giữ.
- Chưa đạt T: đóng có điều kiện theo Đ15; hoặc giữ chu kỳ mở. OWNER chọn giữ mở.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Xử lý mười mục D2:

| D2 | Quyết định | Lý do |
| --- | --- | --- |
| 01 | LEAD làm phần còn lại (`MAIN_PROTECTION` theo DEC-0093 mục 9) bằng PR `upgrade/` | luật E11, CODEOWNERS, ruleset đã có; `harness/` là 🔒 |
| 02 | Bỏ | trái MODEL_POLICY mục 2 và DEC-0086: model metadata không chặn giao việc |
| 03 | Hoãn sang Đợt 3 | cần đổi schema 🔒; chưa cần cho thử K5 |
| 04 | Coi đã xong | lõi CLAIM_MISMATCH đã làm ở TK-0043; phần đối chiếu commit và lệnh chưa làm, hoãn |
| 05 | LEAD viết `01_plan/SPEC_ROUTE_QUALIFICATION.md` bằng PR `lead/`; bỏ index và hai fixture mẫu của SRC-0004 | DEC-0082 đòi trước K5 |
| 06 | TK-0096, bản thu gọn | bỏ ELIGIBILITY, xác minh mã model và hạng; hạng chờ D2-03 |
| 07 | TK-0097, bản thu gọn | ngưỡng truyền qua đối số, không ghi cứng |
| 08 | LEAD ghi một tệp kết quả sau khi thử K5 | không cần thẻ riêng |
| 09 | Hoãn sang Đợt 3 | LEAD luật 34, 38 đã bắt `scan` trước khi thêm nguồn |
| 10 | LEAD ghi số đo khi đóng theo bốn nhóm của DEC-0082 B8 | không cần thẻ |

2. Mã dự kiến và thứ tự, mỗi thẻ một batch, một Run mở: TK-0095 (B8), TK-0096 (B9), TK-0097 (B10), TK-0098 là thẻ K5 (B11), TK-0099 sửa `validate` để `MODEL_UNKNOWN` và `SAME_MODEL` thôi chặn theo MODEL_POLICY 2.0.0 (B12), TK-0100 là thẻ K5 dự phòng (B13). Chỉ TK-0096 được tạo ở PR này; mỗi PR thêm thẻ sau vẫn kèm DEC theo LEAD luật 24, trỏ về bảng này.
3. TK-0096 và TK-0097 được xét `Go` khi đủ điều kiện ghi trong thẻ. Đây là phần mở thêm so với phạm vi GĐ3 của DEC-0094 mục 7. `SPEC_ROUTE_QUALIFICATION` phải có trên `main` trước `Go` TK-0096. `Go` cho TK-0098 đến TK-0100 mở bằng DEC đi kèm PR thẻ của chúng. SPEC trên `main`, TK-0096 và TK-0097 DONE được tính là D2-05, D2-06, D2-07 DONE theo DEC-0082.
4. Thử K5 chưa được phép; cần một DEC riêng trước Run đầu. Tham số OWNER đã chọn để DEC đó ghi: Worker là Haiku; một thẻ T0 trước rồi mới xét thẻ thứ hai; LEAD viết test trước và khóa `--frozen`; ngắt khi 3 lỗi trong 30 phút, nghỉ 60 phút.
5. Chưa có kết quả K5 hợp lệ thì giữ CYC-09 mở, không đóng theo Đ15, không tạo `CYC-09_PASS`. Riêng CYC-09, mục này thay Đ15 của DEC-0082 ở phần đóng khi chưa đạt T. OWNER đổi được bằng DEC sau.
6. PLAN: gom TK-0088, TK-0091 vào dòng đã DONE; bỏ các dòng batch của CYC-03 đến CYC-08 (chu kỳ đã đóng), giữ neo và tiêu đề. Bản cũ: `git show 6157f85:01_plan/PLAN.md`.
7. Ghi số đo: từ TK-0095, LEAD ghi vào dòng kết quả của mỗi Run trong `CYC-09.md`: token (vào/ra/cache, tách Worker và reviewer, kèm nguồn), số loop `FAIL` loại `MA` và loại `MOI_TRUONG`, số phút OWNER tự khai (DEC-0082 Đ7). Không có nguồn thì ghi `UNKNOWN`, không ước lượng. `UNKNOWN` không chặn `Go`, review, merge hay DONE. Số này chỉ mô tả; phép đo thay thế và cách kết luận M chốt ở DEC cho thử K5.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. Sau merge, TK-0095 có thêm một thẻ CYC-09 chưa xong trên `main` nên đủ điều kiện để OWNER xét `Go`. DEC này không cấp `Go`, không cho giao song song, không cho thử K5 và không nới gate, test hay review. STATE bỏ DEC-0086 khỏi danh sách gần đây, DEC-0086 không đổi hiệu lực.
<!-- END: CONSEQUENCES -->

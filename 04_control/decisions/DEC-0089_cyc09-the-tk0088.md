---
schema: 1
id: DEC-0089
date: "2026-12-23"
title: "CYC-09: thẻ TK-0088, gói TK0087 V2.6 và bốn ca nghiệm thu"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0088#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0075, DEC-0076, SRC-0010, harness/rules/LEAD.md, 01_plan/PLAN.md, TK-0088, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, tk-0088, luu-output, ac, job-object]
---
## Status (newest first)
- 2026-12-23 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- TK-0090 DONE (PR #255); DEC-0088 đòi thẻ TK-0088 merge trước Run TK-0093.
- DEC-0076 A1 ghi 6 điểm lệch của `tools/luu_output.py`; B3 chỉ định gói V2.2. Đọc mã V2.2: wrapper để lệnh con ghi thẳng vào tệp log nên không thấy lỗi ghi giữa chừng, và không bắt lỗi đóng log.
- Gói V2.6 sửa hai điểm trên và các lỗi phát hiện thêm. Lúc ra DEC này: 48 test đạt trên Windows; Linux chưa chạy; V2.6 chưa có review độc lập.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Dùng nguyên V2.2: thiếu AC1 và phần đóng log của AC4.
- Tách hai thẻ: thẻ đầu không tự đạt AC1 đến AC4.
- Một thẻ dùng V2.6, vượt mốc số dòng bằng ngoại lệ hẹp. OWNER chọn.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Trần: TK-0088 được tối đa 550 dòng đổi (thêm cộng bớt, đo bằng `git diff --numstat BASE...HEAD`), đúng ba path `tools/luu_output.py`, `tools/tests/test_luu_output.py`, `tools/README.md`; không tính tệp Run và bằng chứng. Ngoại lệ này chỉ cho mốc khoảng 400 dòng của LEAD luật 22 và khoảng 150 dòng của SRC-0010 §5.1. Không tự cấp R2 hoặc ngoại lệ khác; thẻ khác không kế thừa. Đổi gói hoặc checksum phải đánh giá lại.
2. Bốn ca nghiệm thu (SRC-0010 §4.2, §5.2). Đây là bốn nhóm, không giới hạn số test.
   - AC1: ghi log hỏng giữa chừng thì mã 125, có `LOG_CHUA_DAY_DU`, không báo thành công giả.
   - AC2: log đầy đủ khớp từng byte đầu ra gốc, đúng số byte và SHA-256, giữ nguyên mã thoát lệnh con.
   - AC3: hết thời gian thì mã 124, có `LOG_CHUA_DAY_DU`, dừng toàn bộ cây tiến trình; test chứng minh tiến trình con đã được tạo rồi bị dừng.
   - AC4: lỗi tạo, đọc lại, đóng log được kiểm riêng từng tình huống: mã 125, có `LOG_CHUA_DAY_DU`, không có traceback ngoài kiểm soát.
   Đối chứng phải thất bại đúng assertion dự kiến; lỗi setup, import, cú pháp không tính.
3. Phạm vi "cây tiến trình" của AC3: tiến trình con cháu thuộc nhóm tiến trình (POSIX) hoặc job (Windows) của lệnh, kể cả cháu mồ côi. Giới hạn đã biết: (a) POSIX: tiến trình tự tách nhóm hoặc phiên; (b) Windows: tiến trình sinh trước khi gán job xong; (c) Windows: không gán hoặc không dừng được job thì chỉ còn `taskkill /T`, phải ghi lý do; (d) tiến trình do dịch vụ khác tạo hộ. Lệnh tự thoát trước hạn thì wrapper không dừng tiến trình nền. Kết quả có lý do không gán hoặc không dừng được job hoặc cây, hay thiếu bằng chứng, không dùng để đạt AC3.
4. Giữ nguyên DEC-0075 B4: 127 là không khởi chạy được lệnh, gồm cả không tìm thấy; 125 là lỗi wrapper, log hoặc pipe. Lệnh con tự thoát 124, 125 hoặc 127 chỉ không gắn `LOG_CHUA_DAY_DU` khi log thực sự đầy đủ; lỗi wrapper hoặc lỗi log đồng thời không được che.
5. Trên Windows, lệnh chạy qua công cụ không được tạo tiến trình tách khỏi job (`CREATE_BREAKAWAY_FROM_JOB`); lệnh cần cờ này thì không chạy qua công cụ.
6. Lệnh con đã thoát mà đầu ra còn bị giữ quá 10 giây thì mã 125, có `LOG_CHUA_DAY_DU`; wrapper không dừng tiến trình nền đó, và tiến trình đó không ghi thêm được vào log đã công bố.
7. Điều chỉnh DEC-0076 B3: TK-0088 dùng gói TK0087 V2.6 ghim trong thẻ thay V2.2; phần còn lại của B3 giữ nguyên. Tác giả V2.2 là `UNKNOWN`; V2.3 đến V2.6 do Claude Opus viết. Luồng đọc pipe không khởi động được (lỗi của V2.5) phải có test hồi quy.
8. PR thẻ được merge trước khi có kết quả Linux. Không phát `Go` TK-0088 khi đúng gói chưa đạt trên Linux và Windows. PR sản phẩm chỉ merge khi Run có bằng chứng trên cả hai hệ. DEC-0076 B2 giữ tới khi TK-0088 DONE.
9. DEC này không cấp `Go`, không miễn kiểm định, gate, review hoặc test nào, không thêm ngoại lệ gate.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC-0075 và DEC-0076 giữ `ACTIVE`, đọc kèm DEC này ở B4 và B3. PLAN lên version 15 với TK-0088 và lịch B5. STATE bỏ DEC-0079 khỏi danh sách gần đây; DEC-0079 vẫn ACTIVE. Sửa gói sau khi thẻ đã merge cần PR `lead/` mới và đánh giá lại trần.
<!-- END: CONSEQUENCES -->

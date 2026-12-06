---
schema: 1
id: DEC-0061
date: "2026-12-06"
title: "Đóng khảo sát A/B hook pre-push ở CHƯA KẾT LUẬN, giữ baseline"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0060#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0059, DEC-0060, RSK-0007, "04_control/STATE.md"]
keywords: [khao-sat-ab, pre-push, dong-khao-sat, treo]
---
## Status (newest first)
- 2026-12-06 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Mã dùng trong DEC này. Phương án A: hook hiện tại (baseline). B, B′: đặt phép thử canary một lần ở đầu, hoặc ở đầu và cuối. D: quét song song 4 luồng. W1, W2: hai vai đo. `v23_w1`, `v23_w1_r2`: lượt đo vai W1 của vòng 2 và lượt chạy lại. `n5`: tập đo 5 blob. D1 đến D5: các phép chẩn đoán do tư vấn đề xuất; D2 là đọc đặc tính blob. P6: pha tiếp theo trong prompt bàn giao khảo sát. O3.4: việc mở từ DEC-0051, đang tắt. | Kế hoạch bản 2.2, gói tư vấn; ngoài repo |
| A2 | Vòng 1 là CHƯA KẾT LUẬN (DEC-0060 B1). Vòng 2: `v23_w1` và `v23_w1_r2` đều thoát mã 1 ở bước đo thời gian vì lời gọi `detect-secrets` trong hàm quét của hook quá hạn 120 giây. W2 chưa chạy. DEC-0060 B4 không còn lượt chạy lại cho W1. | Log console `sha256:a8b714fc1d3a7af531e86c059fbf21e2d7aa67e4f2370b8cd2f06ac3046dd047`, `sha256:15a8caf0379c067e028803379ff4bf2484d9c09e41e08f4cb31af051cf417c74`; hồ sơ dừng `sha256:560c3c9876816d5daf180b6692d63046620217dc038d713072e0ec8e32a62a1c`; ngoài repo |
| A3 | Cả hai lần quá hạn: phương án D, tập `n5`, blob `git:19ff34007d335eab6f55fd03552604c19373dfd5`, đứng thứ 5 trên 5 trong tập. Ở tập này D đã quét xong 5 lần, lỗi 2 lần; A, B, B′ lỗi 0 trên 18. | Như A2 |
| A4 | Khung khảo sát gói 2.3 không bắt lỗi quá hạn của hook ở tiến trình đo, và canh gác không thử lại khi tiến trình con thoát mã khác 0. | Phiếu đối chiếu và hồ sơ dừng, ngoài repo |
| A5 | D2, chỉ đọc: blob ở A3 dài 166 byte, 11 dòng, dòng dài nhất 26 byte, chỉ có byte ASCII. | `git cat-file`; `TIEN_DO.md` bản chốt `sha256:d31614049fbaf520d9dab80f1fb7737253ae6d5d719b87142ea74d5978e368f6` |
| A6 | Phản hồi tư vấn sau `v23_w1_r2` và phần đối chiếu của LEAD, gồm các ý tư vấn không khớp dữ liệu và đã được tư vấn nhận. | Phiếu đối chiếu `sha256:fa93bc25877ae56a271a37f55262333be46723fa8275f966ea82a769c883108e`, ngoài repo |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): đóng khảo sát ở CHƯA KẾT LUẬN, ghi nhận riêng hiện tượng treo.
- B: mở vòng 3 với gói mới ghi lỗi quá hạn thành một kết quả đo.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Đóng khảo sát A/B hook `pre-push` ở CHƯA KẾT LUẬN cho so sánh thời gian. Không dùng số đo nào để chọn phương án. Giữ hook baseline. | OWNER chốt 2026-12-06 |
| B2 | Ghi nhận dữ kiện ở A3. Cơ chế chưa chứng minh. Vị trí thứ 5 trên 5 của blob là giả thuyết để ngỏ, dữ liệu hiện có không kiểm được. | OWNER chốt 2026-12-06 |
| B3 | Không triển khai phương án D; xét lại chỉ qua thẻ mới. | OWNER chốt 2026-12-06 |
| B4 | Cập nhật RSK-0007 theo hiện tượng treo tiến trình: hook có thể chờ quá hạn 120 giây không giới hạn khi tiến trình cháu còn giữ pipe. | OWNER chốt 2026-12-06 |
| B5 | Điều kiện đóng RSK-0007, áp cho thẻ sửa hook sau này: sau một lần quá hạn có chủ ý bằng lệnh giả tạo tiến trình cháu giữ pipe, hook trả về trong một hạn tổng, in BLOCKED mã 1, không còn tiến trình mồ côi, thư mục tạm được dọn, lần đẩy mã sau không bị ảnh hưởng. Hạn tổng do thẻ đó định và ghi trong thẻ. PR của DEC này không thêm test vào repo hay CI; RSK-0007 giữ trạng thái mở. | OWNER chốt 2026-12-06 |
| B6 | Cho phép chẩn đoán D2 (chỉ đọc); không làm D1, D3, D4, D5. | OWNER chốt 2026-12-06 |
| B7 | P6 chỉ mở khi OWNER ra lệnh. O3.4 vẫn tắt. Không sửa hook, profile quét, allowlist hay script khảo sát. | OWNER chốt 2026-12-06 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Không còn lượt đo nào được phép theo DEC-0059 và DEC-0060; muốn đo lại cần DEC mới. W2 không chạy.
- Không có thẻ triển khai từ khảo sát này.
- Đầu ra các lượt đo vẫn giữ nguyên ngoài repo; DEC này không cho phép xóa.
<!-- END: CONSEQUENCES -->

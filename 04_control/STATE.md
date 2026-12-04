PHASE: EXECUTE
CYCLE: CYC-08
PROFILE: SHORT

## Handover board (updated: 2026-12-03, base đã kiểm @ ccc3040)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | EXECUTE | Kaizen Đợt 1 | Bước 1–2 DONE; Bước 3 đã qua TK-0045 (#138), TK-0069 R2 DONE (#146); chi tiết trong hồ sơ CYC-08
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0050 | ACTIVE | Thẻ TK-0069 dạng khối cho gate; R1 BLOCKED, mở R2
- DEC-0049 | ACTIVE | Sửa hai fixture TK-0045 sau merge
- DEC-0048 | ACTIVE | TK-0045 R1: sửa tương thích stdin trong Git sh
- DEC-0047 | ACTIVE | Cấp L04 cho TK-0045 R1; sửa hai test cũ trái yêu cầu mới
- DEC-0046 | ACTIVE | Cấp L03 và chấp nhận một phát hiện G5 cho TK-0045
- DEC-0045 | ACTIVE | TK-0044 L03: strict drift verify và đối chứng V2
- DEC-0044 | ACTIVE | Cấp L06 để sửa E20 và C1 trong TK-0043 R2
- DEC-0043 | ACTIVE | Soát thẻ: mỗi done_when có phép kiểm đối chiếu được trước khi giao
- DEC-0055 | ACTIVE | Tách TK-0056 thành TK-0073, TK-0074; CI A′; tách O3.4
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- Kế tiếp: giao TK-0073 (DEC-0055 thay TK-0056); TK-0074 sau TK-0073 merge và lệnh 🔒 cho verify.yml; soát TK-0046, TK-0047. TK-0067 xử lý SAME_MODEL trước Đ5-C.
- O3.4 (DEC-0055, không phụ thuộc TK-0073/TK-0074): phân loại finding còn lại, xử lý finding chưa rõ hoặc rủi ro, kiểm scanner qua Git sh từng máy, rồi lệnh bật riêng của OWNER.
- TK-0046 cần lệnh OWNER 🔒 trước khi mở PR sửa harness/.
- Chuỗi Bước 3–5: TK-0055 → TK-0043 → TK-0044 → TK-0045 → TK-0073 → TK-0074 → TK-0046 → TK-0047 → Bước 4, 5; đồ thị SRC-0003 mục 2
- Câu mở DEC-0036 C1, C2: chờ OWNER
- Gate chuẩn: tools/gate.py v5 từ checkout origin/main, với --run-verify --run-tools-tests
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

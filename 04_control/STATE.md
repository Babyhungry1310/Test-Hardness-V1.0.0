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
- DEC-0056 | ACTIVE | TK-0047: quy tắc neo TASKS, cycle liên quan và ngày lập; R1 BLOCKED, mở R2
- DEC-0055 | ACTIVE | Tách TK-0056 thành TK-0073 và TK-0074; CI A′ không baseline; tách O3.4
- DEC-0054 | ACTIVE | TK-0072: fixture scan integrity and evidence conventions
- DEC-0053 | ACTIVE | Task 2: xử lý finding Hex bằng sửa nội dung, chưa cấp ngoại lệ
- DEC-0052 | ACTIVE | TK-0070 R1: trần 8 lượt và xác minh patch test ở L04
- DEC-0051 | ACTIVE | TK-0070: toàn vẹn phép quét hook trước O3.4; C16 tách riêng
- DEC-0050 | ACTIVE | Thẻ TK-0069 dạng khối cho gate; R1 BLOCKED, mở R2
- DEC-0049 | ACTIVE | Sửa hai fixture TK-0045 sau merge
- DEC-0048 | ACTIVE | TK-0045 R1: sửa tương thích stdin trong Git sh
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- O3.4 (DEC-0055, không phụ thuộc TK-0073/TK-0074): phân loại finding còn lại, xử lý finding chưa rõ hoặc rủi ro, kiểm scanner qua Git sh từng máy, rồi lệnh bật riêng của OWNER.
- TK-0047 R1 BLOCKED (#164, DEC-0056). Ghi ho so R1 va luu L02; chi giao R2 sau khi the va DEC co tren main va OWNER duyet.
- TK-0073 (#157), TK-0074 (#158) va TK-0046 (#162) da merge. TK-0067 xu ly SAME_MODEL truoc D5-C.
- Chuỗi Bước 3–5: TK-0055 → TK-0043 → TK-0044 → TK-0045 → TK-0073 → TK-0074 → TK-0046 → TK-0047 → Bước 4, 5; đồ thị SRC-0003 mục 2
- Câu mở DEC-0036 C1, C2: chờ OWNER
- Gate chuẩn: tools/gate.py v5 từ checkout origin/main, với --run-verify --run-tools-tests
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

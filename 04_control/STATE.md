PHASE: EXECUTE
CYCLE: CYC-08
PROFILE: SHORT

## Handover board (updated: 2026-12-06, base đã kiểm @ 8dc0fea)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | EXECUTE | Kaizen Đợt 1 | Bước 1–3 DONE (#168); Avoid Blocked khép (DEC-0058)
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
- RSK-0007 | OPEN | MEDIUM | owner: OWNER | Hook pre-push trên Windows có thể không trả về khi lệnh con hết hạn
### 3. Recent decisions
- DEC-0062 | ACTIVE | TK-0075: hook pre-push trả về trong hạn tổng khi lệnh con quá hạn (RSK-0007)
- DEC-0061 | ACTIVE | Đóng khảo sát A/B hook pre-push ở CHƯA KẾT LUẬN, giữ baseline
- DEC-0060 | ACTIVE | Mở vòng 2 khảo sát A/B hook pre-push bằng gói 2.3 có canh gác
- DEC-0059 | ACTIVE | Cho phép khảo sát A/B hook pre-push song song TK-0048
- DEC-0058 | ACTIVE | Ghi nhận TK-0047 R2, khép kế hoạch Avoid Blocked, chuyển việc còn mở
- DEC-0057 | ACTIVE | TK-0047 R2: cấp L05 sửa luật R3 khi Status ghi lùi ngày
- DEC-0056 | ACTIVE | TK-0047: quy tắc neo TASKS, cycle liên quan và ngày lập; R1 BLOCKED, mở R2
- DEC-0055 | ACTIVE | Tách TK-0056 thành TK-0073 và TK-0074; CI A′ không baseline; tách O3.4
- DEC-0054 | ACTIVE | TK-0072: fixture scan integrity and evidence conventions
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- TK-0048 (Bước 4); cổng C9 PASS trên main đã mở (DEC-0058 B1).
- Việc riêng (DEC-0058 B4): TK-0067 trước Đ5-C; O3.4 kèm kiểm máy B9; G11 Windows.
- Khảo sát A/B hook pre-push đã đóng, CHƯA KẾT LUẬN; hook giữ baseline; RSK-0007 còn mở (DEC-0061).
- TK-0075 (DEC-0062): chờ OWNER merge, ra lệnh 🔒 cho `tools/hooks/pre-push` và giao Run.
- Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

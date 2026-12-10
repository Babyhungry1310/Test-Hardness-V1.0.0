PHASE: EXECUTE
CYCLE: CYC-08
PROFILE: SHORT

## Handover board (updated: 2026-12-07, base đã kiểm @ f2cb02c)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | EXECUTE | Kaizen Đợt 1 | Bước 1–3 DONE (#168); Avoid Blocked khép (DEC-0058)
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0072 | ACTIVE | Follow-up TK-0083: ghi CYC-08, mục tools/README.md cho ap_dung_goi.py, xem lại timeout 600 giây của gate (TK-0084)
- DEC-0071 | ACTIVE | Nhập ap_dung_goi 0.7 vào tools/ (TK-0083) và chấp nhận kết quả Phiếu 2/3
- DEC-0070 | ACTIVE | Cập nhật con trỏ mục 8.x sau TK-0077 và luật WORKER: ba thẻ TK-0080..TK-0082, phần LEAD.md gộp vào TK-0049
- DEC-0069 | ACTIVE | TK-0077: ghi nhận R1 BLOCKED (hằng số SHA bị hook báo), sửa thẻ TK-0077, R2 là lượt cuối
- DEC-0068 | ACTIVE | TK-0079: ghi nhận R1 BLOCKED, sửa thẻ TK-0079 và TK-0077 (không hằng số hex dài), R2 là lượt cuối
- DEC-0067 | ACTIVE | TK-0048: ghi nhận R3 BLOCKED, hủy TK-0048, lập thẻ TK-0079 không sửa tệp đóng băng, TK-0077 đổi depends_on
- DEC-0066 | ACTIVE | TK-0048: ghi nhận R1 và R2 BLOCKED, sửa thẻ TK-0048 và TK-0077, cho phép R3 là lượt cuối
- DEC-0065 | ACTIVE | Tách HARNESS.md: TK-0048 (phụ lục A–D → RATIONALE.md) và TK-0077 (mục 8 → DATA_CONTRACT.md)
- DEC-0064 | ACTIVE | Ghi nhận phân loại finding O3.4 chạy lại trên Windows và điều kiện bật; O3.4 vẫn tắt
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- Bước 4 theo DEC-0065 và DEC-0070: TK-0079 và TK-0077 xong (VERSION 1.1.3), TK-0080 (#202), TK-0081 (#203) và TK-0082 (#213) xong; tiếp TK-0049 → TK-0050, mỗi Run cần lệnh 🔒 riêng do OWNER cấp khi Run bắt đầu. TK-0080..TK-0082 không nâng VERSION; TK-0049 nâng một mức gồm cả ba (DEC-0070 B3). LEAD chạy danh sách tự kiểm thẻ (DEC-0068 B5, DEC-0069 B4) và dán kết quả vào PR sửa thẻ trước khi giao. TK-0083 (#207) và TK-0084 (#210) xong; `tools/ap_dung_goi.py` 0.7 đã vào `tools/`. Theo DEC-0072 B3, trên Windows chạy gate với `--run-tools-tests --timeout 1800`; hết 1800 giây vẫn là FAIL. Theo DEC-0072 B4, đo thời gian `tools/tests` ở base và head qua 3 PR tiếp theo bằng `Measure-Command` bọc lệnh gate; TK-0082 R1 không kích hoạt G11 nên không tính là một mẫu đo; hiện chưa có số đo nào.
- Việc riêng (DEC-0058 B4): TK-0067 trước Đ5-C; O3.4 kèm kiểm máy B9; G11 Windows.
- Khảo sát A/B hook pre-push đã đóng, CHƯA KẾT LUẬN; hook giữ baseline (DEC-0061).
- TK-0075 xong (PR #176): hook trả về trong hạn tổng 150 giây; RSK-0007 đóng (DEC-0062 B4). O3.4 vẫn tắt, còn các điều kiện của DEC-0055.
- Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

PHASE: EXECUTE
CYCLE: CYC-08
PROFILE: SHORT

## Handover board (updated: 2026-12-11, base đã kiểm @ fdc8529)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | EXECUTE | Kaizen Đợt 1 | Bước 1–3 DONE (#168); Avoid Blocked khép (DEC-0058)
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0077 | ACTIVE | Buoc 5: the TK-0051 (16 dong L5.1), co dinh SHA va cap model L5.1, ghi huy TK-0048, hoan TK-0088
- DEC-0076 | ACTIVE | Chap nhan TK-0087 R1 kem loi da biet; chua dung luu_output.py lam bang chung; sua o the sau
- DEC-0075 | ACTIVE | TK-0087: nen output H3-7 bang tools/luu_output.py; nhanh task/ T2
- DEC-0074 | ACTIVE | TK-0050: pham vi C5, C7, C12, C13 Dot 1; tach noi CI (TK-0086) va H3-7 (TK-0087)
- DEC-0073 | ACTIVE | Ngoại lệ một lần cho model solar-mini-4-5 trong TK-0049 R1
- DEC-0072 | ACTIVE | Follow-up TK-0083: ghi CYC-08, mục tools/README.md cho ap_dung_goi.py, xem lại timeout 600 giây của gate (TK-0084)
- DEC-0071 | ACTIVE | Nhập ap_dung_goi 0.7 vào tools/ (TK-0083) và chấp nhận kết quả Phiếu 2/3
- DEC-0070 | ACTIVE | Cập nhật con trỏ mục 8.x sau TK-0077 và luật WORKER: ba thẻ TK-0080..TK-0082, phần LEAD.md gộp vào TK-0049
- DEC-0069 | ACTIVE | TK-0077: ghi nhận R1 BLOCKED (hằng số SHA bị hook báo), sửa thẻ TK-0077, R2 là lượt cuối
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- DEC-0072 B4 mẫu đo 2 (Windows 11, Python 3.14, Measure-Command, base 47c99f6): tools/tests 581 giây (663 passed, 1 failed sẵn có test_hooks pre-push). Mẫu đo 3 (TK-0087 R1, Linux, bash time): base 113 giây, head 123 giây.
- DEC-0072 B4 mẫu đo 1 (TK-0050 R1, Linux, Bash SECONDS): tools/tests base 118 giây, head 115 giây; nguồn TK-0050_R1_L01_gate.txt. TK-0049 R1 và TK-0082 R1 không kích hoạt G11.
- Bước 5 (DEC-0077): L5.1 đo theo cặp (12 lượt, SHA khung mới cố định) ∥ PR thẻ TK-0051; sau đó TK-0051, O5.1, TK-0052, O5.2–O5.3, RVW-CYC-08, CYC-08_PASS.
- Bước 4 theo DEC-0065 và DEC-0070: TK-0079 và TK-0077 xong (VERSION 1.1.3), TK-0080 (#202), TK-0081 (#203), TK-0082 (#213), TK-0049 (#216), TK-0050 (#220), TK-0086 (#223) và TK-0087 (#224) xong; tiếp TK-0088 (sửa TK-0087) ∥ TK-0051 (B5a), mỗi Run cần lệnh 🔒 riêng do OWNER cấp khi Run bắt đầu. TK-0080..TK-0082 không nâng VERSION; TK-0049 nâng một mức gồm cả ba (DEC-0070 B3). LEAD chạy danh sách tự kiểm thẻ (DEC-0068 B5, DEC-0069 B4) và dán kết quả vào PR sửa thẻ trước khi giao. TK-0083 (#207) và TK-0084 (#210) xong; `tools/ap_dung_goi.py` 0.7 đã vào `tools/`. Theo DEC-0072 B3, trên Windows chạy gate với `--run-tools-tests --timeout 1800`; hết 1800 giây vẫn là FAIL. Theo DEC-0072 B4, đo thời gian `tools/tests` ở base và head qua 3 PR tiếp theo bằng `Measure-Command` bọc lệnh gate; TK-0082 R1 không kích hoạt G11; TK-0050 R1 là mẫu đo thứ nhất được ghi nhận: Linux đo riêng pytest base 118,03 giây, head 114,09 giây (gate.txt); chưa phải phép đo chính thức Measure-Command theo DEC-0072 B4 và DEC-0075 B7.
- Việc riêng (DEC-0058 B4): TK-0067 xong (#180); O3.4 kèm kiểm máy B9; G11 Windows. TK-0088 hoãn sang Đợt 2 (DEC-0077 B4).
- Khảo sát A/B hook pre-push đã đóng, CHƯA KẾT LUẬN; hook giữ baseline (DEC-0061).
- TK-0075 xong (PR #176): hook trả về trong hạn tổng 150 giây; RSK-0007 đóng (DEC-0062 B4). O3.4 vẫn tắt, còn các điều kiện của DEC-0055.
- Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

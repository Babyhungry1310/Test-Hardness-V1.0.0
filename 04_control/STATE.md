PHASE: EXECUTE
CYCLE: CYC-09
PROFILE: SHORT

## Handover board (updated: 2026-12-20, main @ 5535354)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | PASS | Kaizen Đợt 1 | 47 DONE, TK-0048 CANCELLED | RVW-CYC-08 vòng 1 PASS (grok-4.6-build) | thẻ cycle/CYC-08 @ a012da0; Q7 CONDITIONAL (DEC-0081)
- CYC-09 | EXECUTE | Kaizen Đợt 2, phương án A+ (DEC-0082, SRC-0010) | GĐ2 trước cổng giữa kỳ | TK-0089 R1 BLOCKED (PR #241), R2 DONE (PR #243); TK-0092 R1 BLOCKED (PR #245 MERGED @ 5535354; run/evidence on main), R2 chưa bắt đầu; TK-0090 ASSIGNED
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0086 | ACTIVE | Model metadata and independent review: scoped CYC-09 amendments
- DEC-0085 | ACTIVE | Xử lý TK-0092 R1 BLOCKED và kiểm soát R2
- DEC-0083 | ACTIVE | Sau TK-0089 R1 BLOCKED: ngoại lệ --scope cho TK-0089 R2, gia hạn ngoại lệ, sửa thẻ TK-0089 và TK-0092
- DEC-0082 | ACTIVE | Mở CYC-09 (Kaizen Đợt 2) theo phương án A+ của SRC-0010: thứ tự, ngoại lệ gate, chạy lại, cổng giữa kỳ, N/T/M
- DEC-0081 | ACTIVE | Ghi nhận đóng CYC-08: thẻ cycle/CYC-08 và Q7 CONDITIONAL
- DEC-0080 | ACTIVE | Kết thúc ngoại lệ Đ5-C và chuẩn bị RVW-CYC-08
- DEC-0079 | ACTIVE | Cong D5-C: goi Kaizen 2, diem dung 15%, verify main va nhom E rao may
- DEC-0078 | ACTIVE | Buoc 5: O5.1 YES cho bang L5.1, Q11 thu cong, Q12 diem do L5.1; the TK-0052
- DEC-0077 | ACTIVE | Buoc 5: the TK-0051 (16 dong L5.1), co dinh SHA va cap model L5.1, ghi huy TK-0048, hoan TK-0088
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- Con trỏ tiếp quản: SRC-0010 §9.1; thứ tự §4.2; cổng giữa kỳ là neo ACCEPTANCE của DEC-0082. Một Run mở tại một thời điểm tới cổng; WORKER mạnh; OWNER đọc 100%; reviewer ở phiên độc lập, không tạo phần được kiểm.
- Run kế: TK-0092 R2 chưa bắt đầu. PR #245 đã merge vào main @ 5535354 (2026-12-19) và run R1 BLOCKED cùng evidence L01-L03 đã có trên main; DEC-0085 ACTIVE, F01 đã ghi. Chờ preflight quyền/hook và reviewer độc lập dự kiến sẵn sàng; model metadata nếu có, nếu không UNKNOWN. Go OWNER có điều kiện đã phát; không xin lại mặc định. Chỉ tiếp tục khi E2 còn hạn và mọi điều kiện E7 còn lại đạt. Không kế thừa R1. Dừng --scope khi PR sản phẩm TK-0092 merge hoặc 2026-12-30T00:00+07:00, mốc sớm hơn.
- Tiếp: PT-3 thẻ TK-0093 và TK-0088; Lượt-3 TK-0090 R1 sau khi TK-0092 merge, dùng `gate --task`. `BLOCKED` lần đầu: chạy lại một lần bằng Run mới có `Go`, không kèm ngoại lệ; lần hai: REPLAN bằng DEC (DEC-0082 B5).
- Không đổi cài đặt GitHub trước khi TK-0090 merge và DEC sau K4 được OWNER phê duyệt (DEC-0082 B9).
- Tới khi TK-0093 xong: PR chạm `tools/` hoặc `MODEL_CATALOG.md`, kể cả `lead/`, chạy gate `--run-tools-tests`; Windows thêm `--timeout 1800` (DEC-0072 B3).
- Số nền @ 8915eec (DEC-0082 B10, dữ kiện): `tools/tests` Linux 0 failed; Windows 1 FAIL lỗi môi trường (thiếu `sh`).
- Còn mở: đồng bộ X1, X2 của RVW-CYC-08 (hoãn); điều tra điểm dừng 15% (đề xuất Đợt 3). F01: ghi nhận override hook `61a3281`; quyền/hook/động cơ/mức ảnh hưởng chưa rõ; chưa tự chấm điều kiện 8. Hook pre-push giữ baseline (DEC-0061); O3.4 vẫn tắt (DEC-0055). Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

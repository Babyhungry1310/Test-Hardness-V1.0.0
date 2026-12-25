PHASE: EXECUTE
CYCLE: CYC-09
PROFILE: SHORT

## Handover board (updated: 2026-12-25, main @ 8fe005b)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | PASS | Kaizen Đợt 1 | 47 DONE, TK-0048 CANCELLED | RVW-CYC-08 vòng 1 PASS (grok-4.6-build) | thẻ cycle/CYC-08 @ a012da0; Q7 CONDITIONAL (DEC-0081)
- CYC-09 | EXECUTE | Kaizen Đợt 2, phương án A+ (DEC-0082, SRC-0010) | GĐ3 sau cổng giữa kỳ GO (DEC-0094) | TK-0089 R2 DONE (PR #243); TK-0092 R2 DONE (PR #250); TK-0090 R2 DONE (PR #255); TK-0093 R1 DONE (PR #257 @ a2c2182); TK-0094 R1 DONE (PR #260 @ e2cf6a2); TK-0088 R1 DONE (PR #269 @ d9cebd4); TK-0091 R1 DONE (PR #271 @ eaa715f); TK-0095 R1 DONE (PR #275 @ 601af6c); TK-0096 R1 DONE (PR #277 @ 30ea2d5); TK-0097 R1 DONE (PR #279 @ 2d4689f); TK-0098 R1 DONE (PR #281 @ 9fd86cb); TK-0100 R1 DONE (PR #283 @ 8fe005b); TK-0101 ASSIGNED; TK-0099 ASSIGNED
### 2. Open risks
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0100 | ACTIVE | CYC-09: thêm thẻ TK-0099 sửa validate, phần tools/tests của G11 lấy từ CI
- DEC-0099 | ACTIVE | CYC-09: phần tools/tests của G11 lấy từ CI trên đúng SHA thay cho chạy trên máy
- DEC-0098 | ACTIVE | CYC-09: thử K5 với Haiku, ba thẻ soạn sẵn, cách đo và điều kiện dừng
- DEC-0097 | ACTIVE | CYC-09: đặc tả kiểm tuyến (D2-05), thẻ TK-0097 và ghi TK-0095 DONE
- DEC-0096 | ACTIVE | CYC-09: sửa dòng E20 của thẻ TK-0095 và xử lý lượt R1 dừng trước khi nộp
- DEC-0095 | ACTIVE | CYC-09: bảng D2 sang TK sau cổng giữa kỳ
- DEC-0094 | ACTIVE | CYC-09: cổng giữa kỳ, kết luận GO
- DEC-0093 | ACTIVE | CYC-09: DEC sau K4, giữ quyền merge cho OWNER bằng hai ruleset
- DEC-0092 | ACTIVE | CYC-09: ghi nhận TK-0093/0094 và chuẩn bị PT-5 TK-0091
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- Con trỏ tiếp quản: SRC-0010 §9.1; thứ tự theo DEC-0095 mục 2; cổng giữa kỳ theo DEC-0082#ACCEPTANCE. Cổng giữa kỳ GO (DEC-0094); reviewer ở phiên độc lập.
- Run kế: TK-0101 để OWNER xét `Go`; chưa có `Go`; trước `Go`, `test` trên SHA base phải `success` (DEC-0099 mục 5). Sau đó TK-0099 (DEC-0100); các thẻ K5 theo DEC-0098 (Haiku), mỗi Run một `Go`. TK-0098, TK-0100, TK-0101 lấy phần `tools/tests` của G11 từ CI (DEC-0099). Trước `Go` TK-0099 cần OWNER quyết cách xét strict cho thẻ cuối (`C6_UNKNOWN`). D2-01 còn một PR `upgrade/`. Đã đạt N, chưa đạt T (DEC-0082 B8); chưa đạt T thì giữ CYC-09 mở. Token tác tử trên máy làm việc đã bỏ scope `workflow` ngày 2026-12-25 (DEC-0093 mục 8).
- PT-3 (DEC-0088): TK-0093, TK-0088, TK-0094 đã lập; PT-4: DEC-0093 đã lập, TK-0095 đã lập; O-1 đã làm 2026-12-24, bằng chứng ở `03_output/CYC-09/checks/O1_bang-chung-quyen.md`; phép kiểm OWNER merge đạt (PR #267); RSK-0004 `CLOSED`. `.github/` là 🔒.
- Không đổi cài đặt GitHub ngoài DEC-0093 (DEC-0082 B9); tác tử không merge được `main`, chỉ OWNER merge.
- Số nền @ 8915eec (DEC-0082 B10): `tools/tests` Linux 0 failed; Windows 1 FAIL lỗi môi trường (thiếu `sh`).
- Còn mở: đồng bộ X1, X2 của RVW-CYC-08 (hoãn); điều tra điểm dừng 15% (đề xuất Đợt 3). F01: commit `61a3281`, quyền/hook/động cơ/mức ảnh hưởng chưa rõ; điều kiện 8 đã chấm ở DEC-0094. Hook pre-push giữ baseline (DEC-0061); O3.4 vẫn tắt (DEC-0055). Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

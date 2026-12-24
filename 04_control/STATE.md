PHASE: EXECUTE
CYCLE: CYC-09
PROFILE: SHORT

## Handover board (updated: 2026-12-24, main @ e65e37b)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | PASS | Kaizen Đợt 1 | 47 DONE, TK-0048 CANCELLED | RVW-CYC-08 vòng 1 PASS (grok-4.6-build) | thẻ cycle/CYC-08 @ a012da0; Q7 CONDITIONAL (DEC-0081)
- CYC-09 | EXECUTE | Kaizen Đợt 2, phương án A+ (DEC-0082, SRC-0010) | GĐ2 trước cổng giữa kỳ | TK-0089 R2 DONE (PR #243); TK-0092 R2 DONE (PR #250); TK-0090 R2 DONE (PR #255); TK-0093 R1 DONE (PR #257 @ a2c2182); TK-0094 R1 DONE (PR #260 @ e2cf6a2); TK-0088 ASSIGNED; TK-0091 ASSIGNED (PR #265 @ dd86f9e); TK-0095 ASSIGNED (PR #266 @ e65e37b)
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge
- RSK-0005 | OPEN | MEDIUM | owner: LEAD | Kết quả PROVISIONAL trên nền tích hợp tạm bị hiểu là nghiệm thu hoặc lệch với main thực tế
- RSK-0006 | OPEN | MEDIUM | owner: LEAD | LEAD tự chọn model: REVIEWER cùng dòng với WORKER, model thực tế khác tên tuyến, hạn mức chưa xác minh
- RSK-0001 | OPEN | MEDIUM | owner: LEAD | Ngân hàng câu hỏi thật có thể chứa tên học viên
### 3. Recent decisions
- DEC-0093 | ACTIVE | CYC-09: DEC sau K4, giữ quyền merge cho OWNER bằng hai ruleset
- DEC-0092 | ACTIVE | CYC-09: ghi nhận TK-0093/0094 và chuẩn bị PT-5 TK-0091
- DEC-0091 | ACTIVE | CYC-09: sửa thẻ TK-0094 trước Run (khai E20, nguyên nhân, nghiệm thu CI)
- DEC-0090 | ACTIVE | CYC-09: thẻ TK-0094 sửa test_gate và thứ tự trước Run TK-0088
- DEC-0089 | ACTIVE | CYC-09: thẻ TK-0088, gói TK0087 V2.6 và bốn ca nghiệm thu
- DEC-0088 | ACTIVE | CYC-09: cập nhật PLAN, tách PT-3 và phạm vi workflow của TK-0093
- DEC-0087 | ACTIVE | TK-0092 R2: ghi nhận sai lệch và khắc phục hồ sơ
- DEC-0086 | ACTIVE | Model metadata and independent review: scoped CYC-09 amendments
- DEC-0085 | ACTIVE | Xử lý TK-0092 R1 BLOCKED và kiểm soát R2
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- Con trỏ tiếp quản: SRC-0010 §9.1; thứ tự §4.2; cổng giữa kỳ theo DEC-0082#ACCEPTANCE. Một Run mở tại một thời điểm tới cổng; OWNER đọc 100%; reviewer ở phiên độc lập.
- Run kế: TK-0088 sau khi TK-0094 DONE đã merge, TK-0091 ASSIGNED đã merge (xong), và gói đạt Linux + Windows (DEC-0089, DEC-0090). TK-0091 chưa được Go: cần TK-0088 DONE và một thẻ CYC-09 khác chưa xong trên main (DEC-0092 mục 6). Điều kiện 5 không đạt nguyên văn tại lúc PR #257 merge; OWNER chấp nhận backfill trên M + job xanh trên M thay thế chỉ cho TK-0093 (DEC-0092), không thành tiền lệ.
- PT-3 (DEC-0088): TK-0093, TK-0088, TK-0094 đã lập; PT-4: DEC-0093 đã lập, TK-0095 đã lập; O-1 đã làm 2026-12-24, bằng chứng ở `03_output/CYC-09/checks/O1_bang-chung-quyen.md`; còn phép kiểm OWNER merge. `.github/` là 🔒.
- Không đổi cài đặt GitHub ngoài DEC-0093 (DEC-0082 B9); tác tử không merge được `main`, chỉ OWNER merge.
- Số nền @ 8915eec (DEC-0082 B10): `tools/tests` Linux 0 failed; Windows 1 FAIL lỗi môi trường (thiếu `sh`).
- Còn mở: đồng bộ X1, X2 của RVW-CYC-08 (hoãn); điều tra điểm dừng 15% (đề xuất Đợt 3). F01: commit `61a3281`, quyền/hook/động cơ/mức ảnh hưởng chưa rõ; chưa tự chấm điều kiện 8. Hook pre-push giữ baseline (DEC-0061); O3.4 vẫn tắt (DEC-0055). Gate: `tools/gate.py` v5 từ origin/main; WORKER chạy `run_checks.py` trước khi đẩy.
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

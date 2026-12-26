---
schema: 1
cycle: CYC-09
date: 2026-12-26
keywords: [kaizen, dot-2, a-plus, gate, ruleset, k5, haiku]
---
<!-- ANCHOR: RESULTS -->
## Results
- TK-0089 | DONE R2 | PR #243 @ 0cf3031 | model ghi: gpt-6.2-sol
- TK-0092 | DONE R2 | PR #250 @ 5c0a09f | model ghi: UNKNOWN
- TK-0090 | DONE R2 | PR #255 @ 2c84e4d | model ghi: gpt-6-sol
- TK-0093 | DONE R1 | PR #257 @ a2c2182 | model ghi: UNKNOWN
- TK-0094 | DONE R1 | PR #260 @ e2cf6a2 | model ghi: UNKNOWN
- TK-0088 | DONE R1 | PR #269 @ d9cebd4 | model ghi: claude-opus-5-6
- TK-0091 | DONE R1 | PR #271 @ eaa715f | model ghi: claude-opus-5-6
- TK-0095 | DONE R1 | PR #275 @ 601af6c | model ghi: claude-opus-5-6
- TK-0096 | DONE R1 | PR #277 @ 30ea2d5 | model ghi: claude-opus-5-6
- TK-0097 | DONE R1 | PR #279 @ 2d4689f | model ghi: claude-opus-5-6
- TK-0098 | DONE R1 | PR #281 @ 9fd86cb | model ghi: claude-haiku-5-5
- TK-0100 | DONE R1 | PR #283 @ 8fe005b | model ghi: claude-haiku-5-5
- TK-0101 | DONE R1 | PR #285 @ acafbd5 | model ghi: claude-haiku-5-5
- TK-0099 | DONE R1 | PR #286 @ 2c9c3ab | model ghi: claude-opus-5-6
- D2-01 | PR #288 @ 4c079e8 | khung 2.0.1 (DEC-0101)
- RVW-CYC-09 | PR #289 @ 9085d27 | vòng 1 PASS 14/14
- K5 | mã đạt ở R1 3 trên 3; 2 trên 3 thẻ không cần nhắc mở PR; cả ba có sai biệt bằng chứng
<!-- END: RESULTS -->
<!-- ANCHOR: DECISIONS -->
## Decisions
- DEC-0082 | Mở CYC-09 (Kaizen Đợt 2) theo phương án A+ của SRC-0010: thứ tự, ngoại lệ gate, chạy lại, cổng giữa kỳ, N/T/M
- DEC-0083 | Sau TK-0089 R1 BLOCKED: ngoại lệ --scope cho TK-0089 R2, gia hạn ngoại lệ, sửa thẻ TK-0089 và TK-0092
- DEC-0085 | Xử lý TK-0092 R1 BLOCKED và kiểm soát R2
- DEC-0086 | Model metadata and independent review: scoped CYC-09 amendments
- DEC-0087 | TK-0092 R2: ghi nhận sai lệch và khắc phục hồ sơ
- DEC-0088 | CYC-09: cập nhật PLAN, tách PT-3 và phạm vi workflow của TK-0093
- DEC-0089 | CYC-09: thẻ TK-0088, gói TK0087 V2.6 và bốn ca nghiệm thu
- DEC-0090 | CYC-09: thẻ TK-0094 sửa test_gate và thứ tự trước Run TK-0088
- DEC-0091 | CYC-09: sửa thẻ TK-0094 trước Run (khai E20, nguyên nhân, nghiệm thu CI)
- DEC-0092 | CYC-09: ghi nhận TK-0093/0094 và chuẩn bị PT-5 TK-0091
- DEC-0093 | CYC-09: DEC sau K4, giữ quyền merge cho OWNER bằng hai ruleset
- DEC-0094 | CYC-09: cổng giữa kỳ, kết luận GO
- DEC-0095 | CYC-09: bảng D2 sang TK sau cổng giữa kỳ
- DEC-0096 | CYC-09: sửa dòng E20 của thẻ TK-0095 và xử lý lượt R1 dừng trước khi nộp
- DEC-0097 | CYC-09: đặc tả kiểm tuyến (D2-05), thẻ TK-0097 và ghi TK-0095 DONE
- DEC-0098 | CYC-09: thử K5 với Haiku, ba thẻ soạn sẵn, cách đo và điều kiện dừng
- DEC-0099 | CYC-09: phần tools/tests của G11 lấy từ CI trên đúng SHA thay cho chạy trên máy
- DEC-0100 | CYC-09: thêm thẻ TK-0099, cho TK-0101 và TK-0099 chạy song song, G11 lấy từ CI
- DEC-0101 | Khung 2.0.1: MAIN_PROTECTION theo thiết kế hai ruleset của DEC-0093
- DEC-0084 đã bị thay thế.
<!-- END: DECISIONS -->
<!-- ANCHOR: RISKS -->
## Risks carried over
- RSK-0001 | Ngân hàng câu hỏi thật có thể chứa tên học viên; MEDIUM; hạn 2027-01-31
- RSK-0005 | Kết quả PROVISIONAL bị hiểu là nghiệm thu; MEDIUM; hạn 2027-01-31
- RSK-0006 | LEAD tự chọn model; MEDIUM; hạn 2027-01-31
- RSK-0008 | Năm PR vào `main` do tài khoản tác tử merge trước khi có ruleset; LOW; hạn 2027-01-31
- Lỗi lọt còn mở (DEC-0094 mục 6): `validate` từ thư mục con bỏ qua phép kiểm thẻ thiếu lịch; thẻ thiếu lịch chưa commit không bị báo; symlink lạ gây traceback (phần YAMLError của PLAN đã sửa ở TK-0098); `luu_output` trả 125 thay 124 và Ctrl+C không dừng cây tiến trình
- Việc sau D2-01: `github_audit` dòng 9 còn theo tài khoản chung; `.github/README.md` còn câu tài khoản chung
- RSK-0005, RSK-0006: OWNER chốt giữ mở ngày 2026-12-26; điều kiện đóng cũ (cổng CYC-07) đã qua, cần viết lại
- Hoãn: phần D2 ngoài bảng thu gọn (DEC-0095); điều tra điểm dừng 15% (đề xuất Đợt 3); đồng bộ X1, X2 của RVW-CYC-08
<!-- END: RISKS -->
<!-- ANCHOR: LESSONS -->
## Lessons
- Bằng chứng gắn commit trung gian hoặc chỉ ở thân PR lặp ở nhiều thẻ; reviewer chạy lại đạt không thay được hồ sơ ban đầu.
- Merge sát review làm mất dấu: cần comment review có trên PR trước khi merge (TK-0096, TK-0097).
- Model rẻ làm trọn được ba thẻ nhỏ có test khóa; chưa nói được gì về thẻ lớn hơn.
- Lấy `tools/tests` từ CI thay cho chạy trên máy rút ngắn gate (DEC-0099).
<!-- END: LESSONS -->

---
schema: 1
id: DEC-0087
date: "2026-12-21"
title: "TK-0092 R2: ghi nhận sai lệch và khắc phục hồ sơ"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0085#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, DEC-0083, DEC-0085, TK-0092, TK-0090, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, tk-0092, remediation, review]
---
## Status (newest first)
- 2026-12-21 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
TK-0092 R2 DONE, PR #250 đã được merge. Dòng CYC-09 được chuẩn bị bổ sung sau merge; chưa tìm thấy duyệt riêng thay đổi thời điểm theo DEC-0085 E5. Chưa tìm thấy bằng chứng review độc lập trước merge trên head cuối `30cee2d`; review độc lập PASS trước đó gắn với `4cdd548`. Astra kiểm kỹ thuật head cuối; Sol kiểm delta từ head cũ tới head cuối sau merge và báo PASS kỹ thuật, không xác nhận review trước merge. Ba kiểm bù và bằng chứng được ghi trong thân PR #250; dòng CYC-09 được bổ sung trong PR này. Không suy kết quả kiểm sau merge chứng minh các bước đã làm trước merge.

LEAD tự kiểm: `git diff --stat 4cdd548 30cee2d` exit 0, chỉ một tệp bằng chứng, thêm 5 dòng; `git diff --quiet 4cdd548 30cee2d -- tools/gate.py tools/tests/test_gate.py` exit 0; `git diff --quiet 30cee2d 5c0a09f -- tools/gate.py tools/tests/test_gate.py` exit 0.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Giữ hai sai lệch và dừng vô thời hạn mà không ghi biện pháp khắc phục.
- Ghi rõ hai sai lệch, đồng bộ hồ sơ và dùng kết quả kiểm sau merge làm biện pháp khắc phục hẹp, chỉ để xem xét giao TK-0090 khi mọi điều kiện khác đạt.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
OWNER chọn phương án thứ hai cho riêng TK-0092 R2: ghi nhận hai sai lệch và kết quả kiểm đúng thời điểm; đồng bộ CYC-09 và STATE qua PR này. Dùng hồ sơ đã đồng bộ cùng kiểm tra kỹ thuật bổ sung làm biện pháp khắc phục để tiếp tục xét giao TK-0090. Không khẳng định C5/E5 hoặc review độc lập trước merge trên head cuối đã đạt; không hợp thức hóa hồi tố, không thay tiêu chí cho Run khác, không cấp Go và không miễn bất kỳ kiểm định chưa làm.

DEC-0082 Đ5 đặt ba điều kiện liên quan chuyển phương án B; chỉ OWNER tuyên bố bằng DEC. Trong bằng chứng đã rà có hai sai lệch thủ tục nêu trên, chưa có bằng chứng đủ để kết luận có chấm đạt sai sản phẩm hoặc sự cố quyền mới. F01 R1 đã ghi trong DEC-0085 E6, tác động còn chưa rõ. Tài khoản merge dùng chung không tự chứng minh ai thao tác. Trình OWNER đánh giá các dữ kiện liên quan Đ5 trước hiệu lực; không tự tuyên bố chuyển B. Giữ sai lệch và nguồn bằng chứng để tổng hợp điều kiện 8 tại cổng giữa kỳ, không kết luận điều kiện 8 đạt; các yêu cầu còn lại của điều kiện 8 vẫn áp dụng.

Từ TK-0090, review độc lập gắn với head cuối trước merge. Nếu sau review head chỉ đổi tệp bằng chứng, reviewer ghi xác nhận delta trước merge.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Quyết định có hiệu lực vào ngày OWNER merge PR hợp lệ. Trước Run TK-0090, kiểm verify_default trên main hiện hành, bundle PT-2 và checksum, quyền và hook theo luật áp dụng, reviewer độc lập và Go còn hiệu lực cho đúng Run. Dùng gate theo thẻ TK-0090; không dùng ngoại lệ --scope TK-0092 đã hết. Không thay quyền, hook, scanner, test hoặc CI bằng quyết định này.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0084
date: "2026-12-19"
title: "Chuyển tiếp model cho hồ sơ quản trị CYC-09"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: DEC-0082
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, harness/MODEL_POLICY.md, harness/HARNESS.md]
keywords: [model, cyc09, blocked, review]
---
## Status (newest first)
- 2026-12-20 | SUPERSEDED_BY DEC-0086
- 2026-12-19 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- Hồ sơ BLOCKED không phải nghiệm thu sản phẩm. Quyết định này chỉ có hiệu lực theo thủ tục duyệt và merge; không tự miễn kiểm định chính PR chứa nó.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Giữ luật hiện hành hoặc chuyển tiếp giới hạn PR quản trị và hồ sơ BLOCKED, không mở rộng sang nghiệm thu sản phẩm.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
- Áp dụng điều khoản chuyển tiếp trong MODEL_POLICY sau khi có hiệu lực hợp lệ. Giữ kiểm định độc lập, OWNER đọc toàn bộ diff, các kiểm định kỹ thuật, bảo mật và quyền merge. Không tự miễn DEC-0082 B1 cho Run hoặc sản phẩm.
- Với nâng cấp này, OWNER xem xét ghi nhận hai finding HARNESS đã có tại base theo phương pháp so chênh lệch tương tự DEC-0066 A3, A4, B4: giữ mức QUARANTINE và decoded_skipped, đối chiếu rule, lớp, fingerprint và profile; không dùng G5 hay profile thay nhãn scan. BLOCK hoặc finding mới phải dừng, báo OWNER. Đây không phải tự giải phóng dữ liệu ngoài theo HARNESS 10.2.
- DEC-0085 xử lý TK-0092 R2 phải có hiệu lực trước khi dùng điều kiện riêng của nó cho #245 hoặc R2.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Hết khi CYC-09 kết thúc hoặc chính sách thay thế có hiệu lực, mốc nào trước; không tự gia hạn. Không dùng PASS R1 nghiệm thu R2 và không cấp Go.
<!-- END: CONSEQUENCES -->

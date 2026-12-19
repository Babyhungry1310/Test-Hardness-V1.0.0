---
schema: 1
id: DEC-0085
date: "2026-12-19"
title: "Xử lý TK-0092 R1 BLOCKED và kiểm soát R2"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: DEC-0082
supersedes: ""
cancels: []
waives: []
affects: [DEC-0080, DEC-0082, DEC-0083, TK-0092, CYC-09, "02_work/tasks/CYC-09/TK-0092.md", "02_work/cycles/CYC-09.md", "04_control/STATE.md", harness/MODEL_POLICY.md, harness/rules/REVIEWER.md]
keywords: [tk-0092, blocked, gate-exception, model, hook, f01]
---
## Status (newest first)
- 2026-12-19 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- Quyết định OWNER: 2026-12-19; hiệu lực khi OWNER merge. Không cấp quyền, không phát Go hay hợp thức hóa hồi tố.
- #245 đã tạm đóng, chưa merge: head `7d372c05faacd8838b8889a0b56f41d544df0fdc`, base `0cf30310b11a835229ca6ee6801f20e723ed7e18`; TK-0092 R1 BLOCKED. Giữ hồ sơ và bốn blob bằng chứng. Sau DEC-0085 có hiệu lực và OWNER giao riêng, LEAD được chuẩn bị tích hợp main và mở lại #245 theo E1, không yêu cầu thêm DEC chỉ vì đã tạm đóng; phải giữ bốn blob, kiểm định/review độc lập trên head mới và CI đạt trước khi OWNER quyết định merge. R1 vẫn BLOCKED. Không thực hiện thao tác nào trên #245 trong nhiệm vụ này.
- F01: commit `61a3281` có override hook một lệnh và strict validation chạy sau commit; quyền override, hook từng cài, động cơ và mức ảnh hưởng chưa rõ. Không suy ra pre-push bị vô hiệu hóa.
- Worker R1 có 106 token_usage_record của chính session, model `gpt-6.1-sol`, session và response ID; chưa nối được với model upstream. Đây là bằng chứng cần giữ, không suy thành actual VERIFIED. Astra không có nhật ký runtime phù hợp. Kiểm tra model đúng thời điểm vẫn chưa chứng minh.
- DEC-0080 B3 cho kiểm phạm vi Run UNKNOWN với reviewer actual xác minh và tự chạy lại verify; là tiền lệ có giới hạn, không miễn mọi quy định. MODEL_POLICY 4.2, 5, 6 và REVIEWER vẫn yêu cầu kiểm actual/độc lập; E1/E3 cần OWNER chốt phạm vi thay thế có thẩm quyền; A mặc định, B/C5 riêng cần phê duyệt; không dùng UNKNOWN để chứng minh khác dòng.
- DEC-0084 yêu cầu DEC-0085 có hiệu lực trước khi áp dụng điều kiện riêng cho #245 hoặc R2. Lượt này chưa cấp Go R2.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A: tìm actual Worker và reviewer hợp lệ theo luật hiện hành, #245 trước rồi PR quản trị. Chưa có đủ nguồn để kết luận.
- B: DEC có hiệu lực trước #245 với E1 phạm vi hẹp; B1/MODEL_POLICY 4.2 có thể cần thay đổi luật vùng bảo vệ. Không mặc định DEC tự đủ thẩm quyền; kiểm tra quyền và phụ thuộc trước khi trình.
- E3 fallback model R2 chỉ là phương án riêng chờ OWNER quyết; không mặc định do E1.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Điều khoản và điều kiện áp dụng |
| --- | --- |
| E1 | Chỉ ghi nhận hồ sơ #245 TK-0092 R1 BLOCKED; #245 đã CLOSED, chưa merge. Giữ Worker actual UNKNOWN, ưu tiên reviewer actual xác minh. Nếu reviewer UNKNOWN, chỉ áp dụng khi đủ thẩm quyền: reviewer thuộc phiên độc lập, không tham gia tạo sản phẩm R1, tự kiểm lại bốn blob/hồ sơ, bằng chứng, lịch sử Git, schema, validate, scan/profile, runner và gate hồ sơ trên head thực; ghi lệnh, exit, SHA, UNKNOWN và giới hạn. L01 49 đạt/1 lỗi; L02–L03 mỗi loop 50 đạt. Gate sản phẩm bị dừng; HEAD --task/G9, run_checks cuối và Đ3 chưa hoàn tất. OWNER đọc toàn bộ diff; Astra chỉ bằng chứng kỹ thuật tham khảo. Không nghiệm thu R1; không dùng R1 để nghiệm thu R2; không cấp Go; không mở rộng Run khác. Việc tạm đóng #245 phục vụ PREFLIGHT 15. Sau khi DEC-0085 có hiệu lực và OWNER giao riêng, LEAD được chuẩn bị tích hợp main và mở lại #245 theo E1, không yêu cầu thêm DEC chỉ vì đã tạm đóng. Phải giữ nguyên bốn blob hồ sơ, kiểm định và review độc lập trên head mới, CI đạt trước khi OWNER quyết định merge. R1 vẫn BLOCKED. |
| E2 | Chỉ cho TK-0092 R2 dùng `--scope` theo lệnh thẻ; không kế thừa R1. Hết khi PR sản phẩm TK-0092 merge hoặc `2026-12-30T00:00+07:00`, mốc trước; PR #245 CLOSED không phải PR sản phẩm. Dừng scope sau hạn, không hồi tố. Điều kiện 8 giữ TK-0089 R2 và TK-0092 R1 đã cho phép, thêm TK-0092 R2; phần còn lại giữ nguyên. Quyết định OWNER: 2026-12-19. DEC-0085 có hiệu lực khi merge. Không cấp quyền bằng thẻ. Tác động: điều kiện 8, thời điểm bắt đầu, cách dừng kể cả giữa Run. |
| E3 | Chỉ TK-0092 R2, tối đa thời hạn E2 và chỉ sau khi quyết định tương ứng có đủ thẩm quyền và hiệu lực: A ưu tiên actual Worker và reviewer VERIFIED từ nguồn đúng phiên theo B1, khác dòng. B dự phòng khi môi trường không cung cấp VERIFIED: SELF_REPORTED có nguồn từ chính phiên làm việc, ghi rõ nguồn và không coi là actual VERIFIED; không suy diễn actual từ tên agent, route, requested model hoặc cấu hình. Worker và reviewer khác dòng theo nguồn khai báo được chấp nhận, làm việc trong phiên độc lập; reviewer không tham gia tạo sản phẩm, LEAD kiểm chứng lại bằng chứng, OWNER đọc toàn bộ PR; giữ nguyên tiêu chuẩn kỹ thuật, quyền, bảo mật, test và DONE. Không xác định được dòng model thì ghi UNKNOWN, dừng và báo OWNER. B chỉ chờ OWNER quyết; A là mặc định, B cần OWNER duyệt riêng; không mặc định do E1; không miễn B1 cho sản phẩm. Nếu chưa đủ thẩm quyền, giữ phương án mặc định và báo OWNER. Không dùng UNKNOWN để chứng minh khác dòng. |
| E4 | Tái sử dụng sản phẩm R1 chỉ sau DEC này được duyệt và ACTIVE, kiểm SHA-256 đủ 64 ký tự với nguồn đáng tin, base, hai path và blob L03; không mang lịch sử hay metadata cách ly. Quét profile, scanner, privacy; chạy toàn bộ kiểm R2 mới. Không dùng PASS R1. Không dùng hash patch DEC-0084 hoặc TK-0089. Thiếu bằng chứng thì ghi rõ chưa được tái dùng. |
| E5 | Chỉ TK-0092 R2: giữ đủ ba kiểm bù Đ3 trước nghiệm thu, ghi lệnh/kết quả/SHA/evidence vào thân PR sản phẩm. Trình OWNER thay đổi riêng cho R2 để đồng bộ dòng CYC-09 sau merge sản phẩm và trước Run tiếp theo (đây là đề xuất, chưa tự kích hoạt); LEAD chịu trách nhiệm cập nhật, OWNER duyệt riêng phần điều chỉnh C5; thiếu hoặc lệch thì dừng giao Run kế tiếp. Nếu chưa được duyệt, C5 hiện hành vẫn áp dụng. Không đổi kiểm định. |
| E6 | F01 là sự cố kiểm soát quyền và sai lệch quy trình, tác động chưa đủ thông tin. Ghi tại DEC này: commit `61a3281` có override hook một lệnh và strict validation chạy sau commit; chưa rõ quyền override, hook từng cài, động cơ và mức ảnh hưởng. Không suy ra pre-push bị vô hiệu. Đối chiếu nơi ghi sự cố quyền và cách tổng hợp ở DEC cổng giữa kỳ theo DEC-0082 điều kiện 8 và SRC-0010 §7.1. Không tự kết luận điều kiện 8 đạt hay chuyển phương án B. R2 cần kiểm chứng hook thật bằng ca cho phép và ca chặn trong môi trường cô lập, quyền giới hạn, log lệnh và strict trước commit trên đúng nội dung; nếu validate chỉ đọc commit, nêu cách kiểm bản sao và đối chiếu cây trước/sau, không tuyên bố đã kiểm thay đổi chưa commit. |
| E7 | R2 là lần chạy lại duy nhất theo B5. Chỉ xem xét Go R2 sau khi đồng thời: (1) DEC-0085 có hiệu lực sau merge và #245 đã merge; (2) hồ sơ R1 BLOCKED đã có trên main; (3) sự cố quyền F01 của R1 (override hook) đã được ghi nhận; (4) preflight về quyền, hook và model đều đạt; (5) E2 vẫn còn hiệu lực theo thời hạn trong quyết định; và (6) OWNER đưa ra quyết định Go riêng. Preflight quyền/hook trước L04; tối đa ba loop L04–L06. Nếu R2 BLOCKED lần hai thì dừng, báo OWNER và REPLAN theo B5. Không mở sẵn Run khác. |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Quyết định OWNER: 2026-12-19; hiệu lực khi merge. Không thay MODEL_POLICY hay công cụ trong PR này, cần xác nhận thẩm quyền cho E1/E3. Không dùng UNKNOWN để chứng minh khác dòng.
- Chưa quyết K5: theo B8 và Đ15, có N mà chưa có T chỉ đóng nền xong, mục tiêu model rẻ chưa đánh giá kèm DEC hoãn, không PASS đầy đủ.
- E5 là đề xuất; nếu C5 chưa được OWNER duyệt riêng, C5 hiện hành vẫn áp dụng; không dùng E5 để miễn kiểm định.
<!-- END: CONSEQUENCES -->

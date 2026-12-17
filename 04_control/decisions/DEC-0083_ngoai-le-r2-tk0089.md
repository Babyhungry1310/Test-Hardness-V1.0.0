---
schema: 1
id: DEC-0083
date: "2026-12-17"
title: "Sau TK-0089 R1 BLOCKED: ngoại lệ --scope cho TK-0089 R2, gia hạn ngoại lệ, sửa thẻ TK-0089 và TK-0092"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: DEC-0082
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, TK-0089, TK-0092, 02_work/cycles/CYC-09.md, 04_control/STATE.md]
keywords: [cyc-09, tk-0089, blocked, gate-exception, e20, rerun]
---
## Status (newest first)
- 2026-12-17 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- TK-0089 R1 BLOCKED (PR #241): `validate --strict` báo E20 trên `tools/tests/test_preflight_main.py`. `declared_test` (`tools/validate.py`) đòi một đoạn constraint có đường dẫn tệp test, từ cho phép, từ sửa và không có từ phủ định; thẻ tại base không có đoạn đó. Validate đọc thẻ ở base nên Worker không sửa được trong Run.
- Thẻ TK-0092 có cùng lỗi với `tools/tests/test_gate.py`.
- Gate chính thức dùng `--scope` không chạy G9: `check_run_file` của `tools/gate.py` cần `--task`; `gate --task` tại base chưa đọc được thẻ CYC-09 (việc của TK-0092).
- DEC-0082 B5: quyền chạy lại không kèm ngoại lệ gate; R2 cần ngoại lệ thì cần DEC được duyệt trước. SRC-0010 §4.3b đã nêu trường hợp này.
<!-- END: CONTEXT -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| C1 | TK-0089 R1 là `BLOCKED` lần đầu theo DEC-0082 B5 (lỗi thẻ). Không khôi phục R1; R1 không được nghiệm thu. | OWNER chốt 2026-12-16 |
| C2 | Ngoại lệ `--scope` áp cho đúng hai Run: **TK-0089 R2** và **TK-0092 R1**. Điều chỉnh DEC-0082 B2 về danh sách Run (bỏ TK-0089 R1 đã kết thúc, thêm TK-0089 R2). Run mới khác không kế thừa. Nội dung DEC mở rộng theo DEC-0082 Đ14: mã Run như trên; lý do ở Context và C1; thời hạn ở C3; lệnh gate thay thế là câu `Gate` của thẻ TK-0089 (`--scope` ba tệp write_scope, `--branch task/TK-0089-R2`, `--run-tools-tests`; Windows thêm `--timeout 1800`) và câu `Gate chinh thuc` của thẻ TK-0092; ngày OWNER phê duyệt là ngày ACTIVE của DEC này. | OWNER chốt 2026-12-16 |
| C3 | Thời hạn ngoại lệ của C2: tới `2026-12-30T00:00+07:00` (Asia/Ho_Chi_Minh), hoặc khi TK-0092 merge, mốc nào tới trước. Thay "7 ngày kể từ ngày DEC-0082 ACTIVE" ở DEC-0082 B2 và B3. Mốc "khi TK-0092 merge" ở DEC-0082 B2, B3 và Đ14 giữ nguyên. Không tự gia hạn. Hết hạn giữa Run thì dừng `--scope` theo DEC-0082 B3 và Đ11. Không hợp thức hóa hồi tố lần gọi gate nào ngoài thời hạn. | OWNER chốt 2026-12-16 |
| C4 | Điều kiện 8 của cổng giữa kỳ (DEC-0082 neo `ACCEPTANCE`): đọc "ngoại lệ gate chỉ dùng cho đúng TK-0089 R2 và TK-0092 R1 (DEC-0083)" thay cho "TK-0089 R1 và TK-0092 R1". Phần còn lại của điều kiện 8 giữ nguyên. | OWNER chốt 2026-12-16 |
| C5 | Đ3 với Run `BLOCKED`: không nghiệm thu nên không áp ba kiểm bù; PR ghi nhận ghi trung thực phép kiểm đã chạy, chưa chạy và nguồn bằng chứng, không ghi PASS cho phép chưa chạy. Kết quả R1 không dùng để nghiệm thu R2. Run dùng ngoại lệ và được nghiệm thu (TK-0089 R2, TK-0092 R1): LEAD chạy đủ ba kiểm bù của Đ3 trước nghiệm thu, ghi ở thân PR Run và dòng thẻ trong `CYC-09.md`. | OWNER chốt 2026-12-16 |
| C6 | Sửa thẻ TK-0089 và TK-0092: khai quyền sửa đúng tệp test trong constraints; giữ logic và assertion test cũ, cấm xóa, làm yếu, skip, xfail; làm rõ câu mã hóa; ghi cách kiểm G9 khi gate dùng `--scope`; yêu cầu che định danh tài khoản và đường dẫn máy trong bằng chứng trước commit. Kiểm soát khác của TK-0092 giữ nguyên. Câu chữ phép kiểm G9 thay thế trong thẻ TK-0089 là đề xuất (O4), OWNER duyệt cùng PR này. | OWNER chốt 2026-12-16 |
| C7 | Tái sử dụng bản vá R1 cho R2: chỉ trong vùng làm việc cách ly; trước khi áp kiểm SHA-256 đủ 64 ký tự với `patch_digest` của `03_output/CYC-09/checks/TK-0089_R1_blocked_metadata.txt`, kiểm base và đúng ba tệp sản phẩm; hash khác hoặc xung đột cần sửa ngoài phạm vi thì dừng. Sau khi áp chạy lại toàn bộ kiểm và tạo bằng chứng R2 mới. Không đổi trạng thái QUARANTINE của bản vá, không đưa bản vá thô vào repo. | OWNER chốt 2026-12-16 |
| C8 | Cải tiến scanner cho đường dẫn tạm chứa tên tài khoản: đưa vào backlog sau cổng giữa kỳ, kèm test hồi quy. Trước mắt kiểm thủ công cộng `git grep` trên bằng chứng R2. | OWNER chốt 2026-12-16 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- PR này (5 tệp): DEC-0083; thẻ TK-0089, TK-0092; `02_work/cycles/CYC-09.md` thêm dòng TK-0089 R1 BLOCKED; STATE.
- DEC-0082 giữ ACTIVE; các dòng B2, B3, Đ14 và điều kiện 8 đọc kèm C2–C4.
- Merge PR này không phát `Go`. TK-0089 R2 cần `Go` riêng của OWNER; sau đó TK-0092 R1.
- Mã DEC-0083 dự kiến cho DEC sau K4 (SRC-0010 §4.2, dòng PT-4) chuyển sang số kế tiếp; SRC-0010 ghi mọi mã chưa có trên `main` là mã dự kiến.
- Rủi ro tên tài khoản máy trong lịch sử Git (PR #241 và các tệp đã có trên `main`): OWNER chốt ghi RSK và xử lý toàn repo bằng task riêng. Tệp RSK chưa có trong PR này vì trần 5 path; [ĐX] tạo ở PR `lead/` kế tiếp, lịch do OWNER quyết.
<!-- END: CONSEQUENCES -->

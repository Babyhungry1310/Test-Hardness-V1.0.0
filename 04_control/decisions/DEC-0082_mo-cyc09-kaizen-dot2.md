---
schema: 1
id: DEC-0082
date: "2026-12-16"
title: "Mở CYC-09 (Kaizen Đợt 2) theo phương án A+ của SRC-0010: thứ tự, ngoại lệ gate, chạy lại, cổng giữa kỳ, N/T/M"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: DEC-0081
supersedes: ""
cancels: []
waives: []
affects: [01_plan/PLAN.md, 02_work/cycles/CYC-09.md, 04_control/STATE.md, TK-0089, SRC-0010, DEC-0045]
keywords: [cyc-09, kaizen-dot2, open, a-plus, gate-exception, mid-gate]
---
## Status (newest first)
- 2026-12-16 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- CYC-08 đã đóng (DEC-0081, thẻ `cycle/CYC-08`). Kế hoạch Đợt 2 là SRC-0010 (PR #238), phương án A+; SRC-0004 Phần A giữ nguồn D2-01…D2-10.
- OWNER phát lệnh GO GĐ2 ngày 2026-12-16 tại `main` `git:52a9750`, sau khi đủ sáu điều kiện mở GĐ2 (SRC-0010 §4.1). Điều kiện 1: review khác dòng do Grok (xAI) thực hiện; mã model cụ thể chưa được xác nhận, các hồ sơ ghi khác nhau. Điều kiện 4: phiên mới tiếp quản được từ repo. Điều kiện 5: LEAD xác nhận hiện trạng tại `git:52a9750`. GO GĐ2 không thay `Go` từng Run, phê duyệt 🔒 hay quyền merge của OWNER.
- Dự thảo B1 bản 2 (ngoài repo, 2026-12-13) không dùng; DEC này soạn lại theo SRC-0010.
- [ĐÃ KIỂM tại `git:8915eec`] `gate --task` chỉ đọc thẻ trong SRC-0003, thẻ ở `02_work/tasks/` trả mã 2; CI không chạy `tools/tests`; PLAN 121 dòng, vượt trần 120.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
1. Mở Đợt 2 đúng như SRC-0004 (L2-00 rồi D2-01…D2-10).
2. Dự thảo B1 bản 2: luật mức PR, lấy mẫu review, bốn việc nền U-04…U-07 và U-08.
3. Phương án A+ của SRC-0010: một CYC-09, một cổng giữa kỳ; trước cổng một Run mở, Worker mạnh, review 100%; sáu thẻ nền.

OWNER chọn 3.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
Nguồn chuẩn của từng dòng là mục SRC-0010 ghi trong ngoặc; DEC không chép lại toàn văn.

| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Phương án A+: một CYC-09, một cổng giữa kỳ. Trước cổng: một Run mở tại một thời điểm, chỉ Worker mạnh, OWNER đọc 100%, reviewer khác dòng với Worker. Sau cổng mới giao song song và thử model rẻ (§2.5). | OWNER chốt 2026-12-14 |
| B2 | Ngoại lệ gate (Q3): đơn vị là Run, chỉ **TK-0089 R1** và **TK-0092 R1**; nhiều lần gọi gate trong cùng Run là một Run. Thời hạn 7 ngày kể từ ngày DEC này ACTIVE, hết sớm khi TK-0092 merge; không tự gia hạn. Run mới không kế thừa. Mọi mở rộng ngoại lệ cần OWNER duyệt DEC mới, đồng thời xử lý tiêu chí ngoại lệ tương ứng tại cổng giữa kỳ; DEC mở rộng phải được duyệt **trước** khi Run dùng ngoại lệ (§4.3). | OWNER chốt 2026-12-14 |
| B3 | Mốc hết hạn khi Run đang mở (Q19): hết 7 ngày, hoặc khi TK-0092 đã merge, thì dừng mọi `--scope`, kể cả Run đang mở. Lần gọi gate sau mốc đó không thuộc ngoại lệ đã cấp, dù cùng Run. Muốn tiếp tục thì cần DEC đã được duyệt trước (§4.3b). | OWNER chốt 2026-12-15 |
| B4 | TK-0089 R1 dùng ngoại lệ `--scope` thay `gate --task` (phạm vi: §4.2, §4.3; cách chạy: Đ3). PR mở chu kỳ này chỉ merge sau GO GĐ2 (Q2: OWNER trả lời ngoài repo, ghi tại DEC này). | OWNER chốt 2026-12-15 |
| B5 | Chạy lại trước cổng (Q17): `FAIL` theo `max_loops`, chưa phải `BLOCKED`. `BLOCKED` lần đầu: dừng giao Run khác; LEAD phân tích, sửa thẻ hoặc đổi Worker, chạy lại cùng task tối đa một lần bằng Run mới có `Go`. Quyền chạy lại không kèm quyền dùng ngoại lệ gate. `BLOCKED` lần hai: dừng và REPLAN bằng DEC. R2 không mặc định cần DEC riêng; R2 cần ngoại lệ thì cần DEC được duyệt trước, có thể gộp vào DEC khắc phục hoặc DEC REPLAN phù hợp. Không hợp thức hóa ngoại lệ hồi tố (§4.3a, §4.3b). | OWNER chốt 2026-12-14 |
| B6 | Chuyển phương án B (Q-B, Q20): dừng giao Run mới tới khi OWNER phê duyệt DEC khắc phục, ghi trạng thái thực tế, Run/PR/thao tác được phép, phụ thuộc cần giữ, điều kiện thoát B. TK-0090, TK-0092, TK-0093 chỉ là danh sách tham khảo. NO-GO mức 1–2 dẫn tới **xét** chuyển B; chỉ **đã chuyển B** khi OWNER phê duyệt DEC khắc phục. REPLAN là DEC khác, dùng khi `BLOCKED` lần hai hoặc kết luận cổng ở mức 3, không thay DEC khắc phục (§2.5). | OWNER chốt 2026-12-14, 2026-12-15 |
| B7 | Cổng giữa kỳ: 8 điều kiện ở neo `ACCEPTANCE` dưới đây. Ba kết luận GO, NO-GO, REPLAN; chỉ GO khi đủ 8; không có GO một phần. Kết quả ghi bằng một DEC giữa kỳ riêng, trỏ bằng chứng theo SHA (§6.5, §7.1). | OWNER chốt 2026-12-14 |
| B8 | N, T, M (Q-A, Q-C): PASS đầy đủ cần N và T. T cần ít nhất một lần chấm K5 hợp lệ: đúng thẻ, đúng SHA, đúng test đích, test bắt buộc thực sự chạy, có kết quả máy và bằng chứng; PASS hoặc FAIL do lỗi mã có đối chứng đều tính. Lỗi môi trường, thiếu pytest, không thu thập được test, bỏ qua test bắt buộc, mất phiên trước khi có kết quả không tính. M theo đủ §7.3: tách bốn nhóm (model rẻ tự hoàn thành; phải đổi model; hoàn thành sau đổi model; tổng chi phí nghiệm thu), 0 đạt sai, so với nền tương đương hoặc phương pháp đo thay thế chốt trước khi thử K5; không dùng tỷ lệ hoàn thành của cả tuyến để suy ra mở rộng; mở rộng tuyến model rẻ cần DEC riêng (§7.3). | OWNER chốt 2026-12-14 |
| B9 | Quyền merge: chỉ OWNER đưa thay đổi vào `main`; không giữ bypass `always`; CODEOWNERS chỉ bổ trợ. Không đổi cài đặt GitHub trước khi TK-0090 merge **và** DEC sau K4 được OWNER phê duyệt (§7.2). | OWNER chốt 2026-12-14 |
| B10 | Số nền tại `git:8915eec` (§3.5): Linux `tools/tests` 678 passed, 1 skipped; Windows không có `sh`: 676 passed, 1 failed (`test_hooks.py::test_pre_push_reject_and_allow`, lỗi môi trường), 2 skipped; có `sh` thì node đó đạt. G11 chấm chênh lệch base/head; đối chứng không dùng node này. | Dữ kiện đã kiểm 2026-12-13, không phải quyết định |
| B11 | Ngoài phạm vi CYC-09 theo §2.4; không mở lại điểm dừng 15% (DEC-0079 B2). | OWNER chốt 2026-12-13, 2026-12-14 |
<!-- END: RATIONALE -->
<!-- ANCHOR: PROPOSALS -->
## Đề xuất OWNER chốt khi review PR
OWNER chốt Đ1–Đ17 ngày 2026-12-16 theo nội dung đề xuất, kèm ba làm rõ đã ghi trong dòng Đ4, Đ8, Đ11. Các dòng có hiệu lực cùng DEC này.

| Mã | Đề xuất | Nguồn | Trạng thái |
| --- | --- | --- | --- |
| Đ1 | Thứ tự dự kiến PT-1…PT-5, Lượt-1…Lượt-6, O-1 theo §4.2: TK-0089 → TK-0092 → TK-0090 → TK-0093 → TK-0088 → TK-0091. Lịch có hiệu lực chỉ ở neo `CYC_09_BATCHES` của PLAN; mỗi PR thẻ thêm dòng lịch của thẻ đó. | §4.2 | OWNER chốt 2026-12-16 |
| Đ2 | Luật thẻ nền và bằng chứng: test nghiệm thu do LEAD hoặc model mạnh viết; đối chứng đạt khi dòng `FAILED <node id> - <đoạn lý do>` có trong `pytest -rf`, số test thu thập bằng số đã chốt, lần chạy không thuộc loại không hợp lệ (thay cách chấm đối chứng ở RATIONALE của DEC-0045, phần còn lại của DEC-0045 giữ nguyên); `loops` một dòng mỗi loop `Lnn \| PASS\|FAIL \| loai=<MA\|MOI_TRUONG> sha=<7>`; tệp `03_output/CYC-09/checks/TK-nnnn_Rn_Lnn_verify.txt` theo §6.4; model thực tế lấy từ nhật ký công cụ (§5.1, §6.4). | §5.1, §6.4 | OWNER chốt 2026-12-16 |
| Đ3 | Run dùng ngoại lệ chạy gate `--scope <đúng write_scope>`, không `--run-verify`, giữ `--run-tools-tests` và `--frozen` nếu thẻ có. LEAD chạy ba phép kiểm bù khi review, không đưa vào prompt Worker: `verify` của thẻ với `pytest -rf`, đối chứng theo Đ2, đúng một tệp Run trong diff; kết quả ghi ở thân PR Run và dòng thẻ trong `CYC-09.md` | §4.3; Q2 | OWNER chốt 2026-12-16 |
| Đ4 | Windows chạy gate với `--timeout 1800` (truyền cờ, áp chung); hết 1800 giây vẫn là FAIL; sửa mặc định để thẻ sau. Làm rõ: 1800 giây áp cho **mỗi** lượt pytest của gate (head, base), không phải tổng thời gian gate; bộ gọi bên ngoài không được cắt tổng sớm hơn hai lượt. Đo và ghi riêng thời gian head, base; hết giờ không bao giờ tính PASS | Q4; DEC-0072 B3 | OWNER chốt 2026-12-16 |
| Đ5 | Ba điều kiện chuyển B: thay đổi vào `main` không qua OWNER; một lần chấm đạt sai; điều kiện quyền ở cổng không đạt. OWNER là người tuyên bố, bằng DEC | Q5; §2.5 | OWNER chốt 2026-12-16 |
| Đ6 | Điều tra nguyên nhân điểm dừng 15% hoãn sang Đợt 3 | Q6; §2.4 | OWNER chốt 2026-12-16 |
| Đ7 | OWNER tự khai số phút cho mỗi PR, bắt đầu từ PR này | Q11 | OWNER chốt 2026-12-16 |
| Đ8 | Mọi Lượt trước cổng dùng Worker mạnh, kể cả Lượt-3 (TK-0090). Làm rõ: trùng B1; giữ dòng này chỉ để ghi rõ áp cả TK-0090 | Q14 | OWNER chốt 2026-12-16 |
| Đ9 | Thẻ DONE trong neo `CYC_09` gom về một dòng ở PR thẻ kế tiếp để PLAN ≤ 120 dòng | Q16; §4.4 | OWNER chốt 2026-12-16 |
| Đ10 | Quyền tác tử chưa rõ khi Run sắp chạy: hoãn `Go`, trừ khi có môi trường không quyền ghi repo gốc | Q18 | OWNER chốt 2026-12-16 |
| Đ11 | Run dừng vì hết hạn ngoại lệ ghi "chưa xong"; không tính `BLOCKED` của B5, không tiêu lần chạy lại. Làm rõ: Run đó trả lại suất Run mở; tiếp tục chỉ khi có DEC được duyệt trước (B3), không gia hạn ngầm. B3 chỉ áp cho ngoại lệ Run của B2; PR `lead/` chạy gate theo luật LEAD hiện hành | Q21 | OWNER chốt 2026-12-16 |
| Đ12 | Chỉ gộp quyết định ngoại lệ vào DEC REPLAN khi DEC đó là kết luận cổng mức 3 hoặc sau `BLOCKED` lần hai | Q22 | OWNER chốt 2026-12-16 |
| Đ13 | Thứ tự xét kết luận cổng: (1) thay đổi vào `main` không qua OWNER hoặc chấm đạt sai → NO-GO; (2) trượt điều kiện 4 → NO-GO; (3) trượt điều kiện khác, có hướng sửa → REPLAN; (4) đủ 8 → GO | §7.1 | OWNER chốt 2026-12-16 |
| Đ14 | Ngoại lệ Q3 hết khi TK-0092 merge; Run sau đó không dùng `--scope`, trừ khi có DEC mở rộng đã duyệt. Nội dung DEC mở rộng: mã Run, lý do, thời hạn, lệnh gate thay thế, ngày OWNER phê duyệt; chỉ điều chỉnh danh sách Run được dùng ngoại lệ ở điều kiện 8 | §4.3b | OWNER chốt 2026-12-16 |
| Đ15 | Theo kết luận DEC giữa kỳ: GO chuyển GĐ3; REPLAN ở lại GĐ2; NO-GO dừng giao Run mới. Có N mà chưa có T thì đóng "nền xong, mục tiêu model rẻ chưa đánh giá" kèm DEC hoãn | §4.1, §7.3 | OWNER chốt 2026-12-16 |
| Đ16 | Bằng chứng theo thời điểm và loại (D1, D3, D4): mỗi Run tự mang bằng chứng; dữ liệu không tái tạo được lưu bản đã che; kết quả cuối batch là dòng thẻ trong `CYC-09.md` | §6.2, §6.3, §6.5 | OWNER chốt 2026-12-16 |
| Đ17 | Bằng chứng Windows của TK-0088, TK-0089 chạy trên máy Windows của OWNER | Q13 | OWNER chốt 2026-12-16 |
<!-- END: PROPOSALS -->
<!-- ANCHOR: ACCEPTANCE -->
## Nghiệm thu CYC-09
CYC-08 không có neo trong `01_plan/ACCEPTANCE.md`; CYC-09 theo cùng cách, tiêu chí nằm ở đây.

Cổng giữa kỳ (đủ cả 8):
1. TK-0089 DONE trên `main`.
2. TK-0092 DONE; các ca bắt buộc ở SRC-0010 §5.2 đã chạy và đạt; `gate --task` chạy được với một thẻ CYC-09.
3. TK-0090 DONE; báo cáo K4 tái lập 9/9; quét riêng tư sạch.
4. DEC sau K4 ACTIVE **và** đủ bằng chứng quyền theo SRC-0010 §7.2.
5. TK-0093 DONE; 4 ca trước merge đạt; job `tools/tests` trên `main` sau merge đạt trên đúng SHA merge (bỏ qua hoặc đỏ là chưa đạt).
6. TK-0088 DONE (gỡ DEC-0076 B2).
7. TK-0091 DONE.
8. Chưa có lần chấm đạt sai; không có sự cố quyền chưa ghi; ngoại lệ gate chỉ dùng cho đúng TK-0089 R1 và TK-0092 R1; mọi mở rộng ngoại lệ cần OWNER duyệt DEC mới, đồng thời xử lý tiêu chí ngoại lệ tương ứng tại cổng giữa kỳ; mọi Run có tệp bằng chứng theo SRC-0010 §6.4; có bảng lỗi lọt (có thể rỗng).

Điều kiện trước thử K5 (ở GĐ3; không phải điều kiện cổng giữa kỳ, không phải điều kiện đóng chu kỳ): D2-05, D2-06, D2-07 DONE (SRC-0010 §7.1, §5.3).

Đóng chu kỳ: `CYC-09_PASS` chỉ khi đạt N (DEC giữa kỳ kết luận GO) và T (B8) (SRC-0010 §7.3). Có N mà chưa có T: đóng theo Đ15.
<!-- END: ACCEPTANCE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- PR này (5 tệp, trần G1): DEC-0082; `01_plan/PLAN.md` version 13 (thu gọn danh sách thẻ `CYC_03`…`CYC_07`, giữ mọi neo `CYC_nn_BATCHES`, thêm `CYC_09` và `CYC_09_BATCHES`); `02_work/cycles/CYC-09.md`; thẻ TK-0089; STATE sang `EXECUTE`/`CYC-09`.
- Ngoại lệ gate của B2 bắt đầu tính từ ngày DEC này ACTIVE (2026-12-16).
- Run đầu: TK-0089 R1 (Lượt-1), Worker mạnh, OWNER `Go` cho đúng Run. PR tiếp của LEAD: PT-2 (thẻ TK-0092 và TK-0090).
- Còn mở từ CYC-08: đồng bộ X1, X2 của `03_output/CYC-08/checks/RVW-CYC-08.md` hoãn (SRC-0010 §2.4); điều tra điểm dừng 15% theo Đ6.
- Khi xét giữa kỳ, B10 chỉ là số nền để so; không thay lần chạy lại.
<!-- END: CONSEQUENCES -->

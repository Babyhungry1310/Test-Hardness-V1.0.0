---
schema: 1
id: DEC-0069
date: "2026-12-07"
title: "TK-0077: ghi nhận R1 BLOCKED (hằng số SHA bị hook báo), sửa thẻ TK-0077, R2 là lượt cuối"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0068"
supersedes: ""
cancels: []
waives: []
affects: [TK-0077, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md", "02_work/runs/TK-0077_R1_BLOCKED.md"]
keywords: [tk-0077, blocked, hang-so-sha, quet-ho-so-hook, entropy, luat-lead-28]
---
## Status (newest first)
- 2026-12-07 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Run TK-0077 R1 (L01) nộp BLOCKED ở cổng quét trước commit. Đặc tả LEAD bảo WORKER dùng SHA 12 ký tự của base lúc giao (`27a9a64555bc`) làm hằng số trong `tools/tests/test_harness_split.py`; `quet_profile_hook` báo `Hex High Entropy String` ở dòng đó. WORKER dừng đúng quy tắc, không lách. | `02_work/runs/TK-0077_R1_BLOCKED.md` |
| A2 | LEAD thử lại trên dòng mẫu `BASE = "<SHA>"`: `27a9a64555bc` bị báo; `05c392643320` và `597159e059fa` sạch. Mức entropy phụ thuộc từng giá trị SHA 12 ký tự cụ thể, nên khẳng định trước đây "SHA 7–12 ký tự cho findings rỗng" (DEC-0066 A4) chỉ đúng với các giá trị đã thử. | LEAD thử 2026-12-07 |
| A3 | Phần còn lại của R1 đạt: test của thẻ 3 passed; `validate` PASS; đối chứng DEC-0045 (xóa tiêu đề 8.3) FAIL như kỳ vọng; đo nền `tools/tests` trên `main` 646 passed, 1 failed (`test_hooks.py::test_pre_push_reject_and_allow`, môi trường), 2 skipped; `HARNESS.md` chỉ có hai lý do quét kế thừa. Pytest đầy đủ trên cây đã sửa chưa chạy vì dừng ở bước quét. Bốn tệp `write_scope` làm xong nhưng chưa commit. | `03_output/CYC-08/checks/TK-0077_R1_*.txt` |
| A4 | `tools/tests/test_harness_split.py` ở `main` đã có hằng số `BASE_SHA` (`05c392643320`, sạch qua hook). Mục 8 của `harness/HARNESS.md` (59 dòng, từ `## 8.` đến trước `## 9.`) giống hệt từng byte ở `05c392643320` và ở `main` `27a9a64`. | LEAD kiểm trên `main` |
| A5 | PR #195 (nhánh `task/` nháp, chỉ hồ sơ) đã đóng không merge theo OWNER; hồ sơ R1 lên PR `lead/` riêng (#196), commit không BOM, mọi tệp qua `scan.py` ALLOW và `quet_profile_hook --file` cho `findings` rỗng. | #195, #196 |
| A6 | Luật LEAD 28: sau BLOCKED lần một, sửa thẻ hoặc đặc tả kèm DEC rồi mở lại. DEC-0068 B4 và B5: mẫu lượt cuối và danh sách tự kiểm thẻ. | `harness/rules/LEAD.md` luật 28; DEC-0068 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): sửa thẻ TK-0077 để test dùng lại `BASE_SHA` đã có; R2 là lượt cuối.
- Chấp nhận finding trên hằng số mới. Không chọn: CI A′ chặn blob còn chuỗi hex (DEC-0064 A8) và quy tắc DEC-0064 B4 không cho dùng allowlist.
- Đổi hằng số `BASE_SHA` đã có sang SHA base mới. Không chọn: không cần thiết, và mỗi giá trị mới là một lần thử entropy.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Ghi nhận nguyên nhân R1 BLOCKED: đặc tả LEAD chọn hằng số SHA mới mà LEAD chưa quét (A1, A2). Không do WORKER. | OWNER chốt 2026-12-07 |
| B2 | Sửa thẻ TK-0077 (hai ràng buộc, mọi thứ khác không đổi): (a) test mới so khối 8.1–8.4 với commit so sánh của test, dùng hằng số `BASE_SHA` đã có trong `test_harness_split.py` (đã quét sạch; khối mục 8 giống hệt ở commit đó và ở base lúc giao); không thêm hằng số SHA mới và không dùng chuỗi hex 40 ký tự; (b) ràng buộc "SHA so sánh trong test": test tự kiểm `git rev-parse --verify BASE_SHA^{commit}` trả đúng một commit; không lấy commit bằng lệnh Git động như `merge-base`; không thêm hằng số SHA hay hex nào khác vào tệp commit vì mức entropy của hook phụ thuộc từng giá trị. `write_scope`, `depends_on`, `verify`, `line_budget` và `done_when` không đổi. | OWNER chốt 2026-12-07 |
| B3 | R2 là lượt cuối của TK-0077, làm lại từ `main` mới (sau khi #196 và PR của DEC này merge). R2 BLOCKED thì hủy TK-0077 bằng DEC riêng ghi mã ở `cancels`, không có R3 (mẫu DEC-0068 B4). Số Run là 2, nhãn loop đầu `L02`. `validate.py` (C1 số Run, trình tự loop) cần hồ sơ R1 (#196) ở base, nên R2 chỉ mở sau khi #196 merge. Không dùng lại phần việc R1 chưa commit; R2 làm lại từ `main` để bằng chứng là của R2. | OWNER chốt 2026-12-07 |
| B4 | Bổ sung danh sách tự kiểm thẻ (DEC-0068 B5): (5) mọi hằng số SHA hoặc hex, kể cả SHA 12 ký tự, sẽ xuất hiện trong tệp commit phải được LEAD quét trước bằng `quet_profile_hook --file` trên một dòng mẫu và cho `findings` rỗng; thẻ và đặc tả chỉ dùng giá trị đã quét; không đưa SHA lúc giao vào tệp commit nếu không cần. Ghi vào luật LEAD (vùng 🔒) để một thẻ riêng sau; trước đó áp dụng theo DEC này. | OWNER chốt 2026-12-07 |
| B5 | Kết quả tự kiểm cho TK-0077 (2026-12-07, `main` `27a9a64`): (1) `write_scope` 4 mục, không trùng 50 mục manifest hay 33 đường dẫn A7 (kiểm lại bằng script); (2) không ràng buộc nào chứa chuỗi hex dài; (3) hồ sơ hook cho `findings` rỗng với SRC-0003, DEC-0069 và STATE đã sửa, và với dòng mẫu `BASE = "05c392643320"`; (4) thẻ ghi hit kế thừa của `HARNESS.md`; (5) hằng số SHA duy nhất của test là `BASE_SHA` đã quét sạch. | LEAD chạy |
| B6 | Lệnh 🔒 cho R2 do OWNER cấp riêng khi Run bắt đầu; lệnh 🔒 của R1 đã hết hiệu lực khi Run báo BLOCKED. | OWNER chốt 2026-12-07 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Thứ tự không đổi: TK-0077 R2 (lượt cuối) rồi TK-0049, TK-0050.
- `harness/VERSION` là 1.1.2 ở `main`; dự kiến 1.1.3 sau TK-0077.
- Mã TK-0078 vẫn để dành cho thẻ sửa regex E20.
- O3.4 vẫn tắt.
<!-- END: CONSEQUENCES -->

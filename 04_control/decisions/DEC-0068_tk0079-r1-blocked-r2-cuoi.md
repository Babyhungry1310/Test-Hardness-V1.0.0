---
schema: 1
id: DEC-0068
date: "2026-12-07"
title: "TK-0079: ghi nhận R1 BLOCKED, sửa thẻ TK-0079 và TK-0077 (không hằng số hex dài), R2 là lượt cuối"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0067"
supersedes: ""
cancels: []
waives: []
affects: [TK-0079, TK-0077, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md", "02_work/runs/TK-0079_R1_BLOCKED.md"]
keywords: [tk-0079, blocked, hang-so-hex, quet-ho-so-hook, bom, luat-lead-28]
---
## Status (newest first)
- 2026-12-07 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Run TK-0079 R1 (L01) nộp BLOCKED ở cổng quét trước commit. WORKER ghi hằng số digest khối phụ lục A–D (64 ký tự hex) vào `tools/tests/test_harness_split.py`; `quet_profile_hook` báo `Hex High Entropy String` ở dòng đó; WORKER dừng đúng quy tắc, không commit tệp, không lách. | `02_work/runs/TK-0079_R1_BLOCKED.md`; LEAD chạy lại `quet_profile_hook --file` cho cùng kết quả |
| A2 | Nguyên nhân ở thẻ và đặc tả LEAD: ràng buộc của TK-0079 viết "digest khối phải bằng `sha256:…`" mà không nói đó chỉ là phép kiểm của WORKER bằng script, không được ghi thành hằng số vào tệp commit. | SRC-0003 (thẻ TK-0079 trước DEC này) |
| A3 | Phần còn lại của R1 đạt: khối phụ lục A–D (375 dòng) khớp từng byte với base và khớp digest DEC-0066 A7; `test_storage_freeze` và `test_trace_open` 9 passed; `POINTER_GRAMMAR.md` và `freeze_manifest.json` không đổi; quét `HARNESS.md` chỉ có hai lý do kế thừa, `RATIONALE.md` và `VERSION` ALLOW; đối chứng DEC-0045 hai bản sao đều FAIL; đo nền `tools/tests` 644 passed, 1 failed (`test_hooks.py::test_pre_push_reject_and_allow`, môi trường), 2 skipped. `validate` và `run_checks` chưa chạy vì dừng ở cổng quét. | `03_output/CYC-08/checks/TK-0079_R1_*.txt` |
| A4 | PR #191 (nhánh `task/` nháp, chỉ hồ sơ) đã đóng không merge theo OWNER; hồ sơ R1 lên PR `lead/` riêng (#192), tiêu đề commit không BOM, mọi tệp qua `scan.py` ALLOW và `quet_profile_hook --file` cho `findings` rỗng. Commit của #191 có BOM ở tiêu đề (PowerShell). | #191, #192 |
| A5 | Luật LEAD 28: sau BLOCKED lần một, sửa thẻ hoặc đặc tả kèm DEC rồi mở lại; BLOCKED lần hai thì đưa OWNER. DEC-0066 B6 và DEC-0067 B6 là mẫu cho lượt cuối và quy tắc rà thẻ. DEC-0054: bằng chứng ghi digest có nhãn `sha256:`, tránh hex dài trần và dòng `key: hex` riêng. | `harness/rules/LEAD.md` luật 28; DEC-0054; DEC-0066; DEC-0067 |
| A6 | Ba lần BLOCKED liên tiếp (TK-0048 R1 đến R3) và lần này đều rơi vào một trong bốn nhóm lỗi thẻ: tệp đóng băng hoặc A7 trong `write_scope`, hằng số hex dài, hồ sơ hook chưa quét trước khi giao, hit kế thừa chưa ghi trong thẻ. | LEAD tổng hợp |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): sửa thẻ TK-0079 và TK-0077, R2 là lượt cuối của TK-0079; R2 BLOCKED thì hủy thẻ.
- Chấp nhận finding trên hằng số digest. Không chọn: CI A′ chặn blob còn chuỗi hex (DEC-0064 A8) và quy tắc DEC-0064 B4 không cho dùng allowlist.
- Dùng lại phần việc R1 (đã làm xong, chưa commit). Không chọn: R2 làm lại từ `main` để bằng chứng của R2 là của chính R2; phần khớp từng byte có thêm bằng chứng nhờ đối chiếu với R1.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Ghi nhận nguyên nhân R1 BLOCKED: lỗi thẻ và đặc tả của LEAD (A2), không do WORKER. | OWNER chốt 2026-12-07 |
| B2 | Sửa thẻ TK-0079: (a) digest khối chỉ kiểm bằng script một lần, so với giá trị trong `03_output/CYC-08/checks/TK-0048_R3_base.txt`, ghi kết quả vào bằng chứng `03_output`; thẻ không còn chuỗi hex; (b) không chuỗi hex dài (SHA đầy đủ, digest) trong tệp commit ngoài `03_output`, kể cả test và bản ghi run; test (c) chỉ so khối với base bằng `git show`; (c) bằng chứng ghi digest dạng `sha256:<hex>` liền trong câu, không trong ngoặc kép, không thành dòng `key: hex` riêng (theo tinh thần DEC-0054; "liền trong câu" và "không ngoặc kép" là bổ sung của DEC này); (d) chạy `quet_profile_hook --file` cho từng tệp bằng chứng và từng tệp commit, `findings` rỗng; (e) hit kế thừa của `HARNESS.md` ghi là kế thừa, không phải lỗi; (f) tin commit viết ra tệp UTF-8 không BOM rồi `git commit -F`, kiểm `git log -1 --format=%B` không bắt đầu bằng BOM trước khi đẩy. | OWNER chốt 2026-12-07 |
| B3 | Sửa thẻ TK-0077 cùng bốn ý (b) đến (f) của B2, trong cùng PR với DEC này. `write_scope`, `depends_on`, `verify`, `line_budget` và `done_when` của cả hai thẻ không đổi. | OWNER chốt 2026-12-07 |
| B4 | R2 là lượt cuối của TK-0079, làm lại từ `main` mới. R2 BLOCKED thì hủy TK-0079 bằng DEC riêng ghi mã ở `cancels`, không có R3 (mẫu DEC-0066 B6). Số Run của R2 là 2, nhãn loop đầu `L02` (loop liên tục giữa các Run). Digest khối A–D của R2 so với giá trị trong bằng chứng R1 và `TK-0048_R3_base.txt`; khớp thì có thêm bằng chứng. | OWNER chốt 2026-12-07 |
| B5 | Danh sách tự kiểm thẻ của LEAD, chạy trước khi giao bất kỳ thẻ nào và dán kết quả vào PR sửa thẻ: (1) `write_scope` không có mục trong `freeze_manifest.json` hay bảng A7 của DEC-0064 và không quá 5 mục; (2) không ràng buộc nào yêu cầu ghi hằng số hex dài vào tệp commit; (3) mọi tệp mẫu hoặc bản nháp có thể phát sinh hằng số đều quét bằng `quet_profile_hook --file` và cho `findings` rỗng; (4) tệp có hit kế thừa (như `HARNESS.md`) ghi trong thẻ là kế thừa. Mở rộng DEC-0067 B6. Ghi vào luật LEAD (vùng 🔒) để một thẻ riêng sau; trước đó áp dụng theo DEC này. | OWNER chốt 2026-12-07 |
| B6 | Kết quả tự kiểm (B5) cho TK-0079 và TK-0077 (2026-12-07, `main` `597159e`): (1) mỗi thẻ 4 mục `write_scope`, không trùng 50 mục manifest hay 33 đường dẫn A7; (2) không ràng buộc nào chứa chuỗi hex dài; (3) hồ sơ hook cho `findings` rỗng với SRC-0003 đã sửa và với bản test mẫu không có hằng số digest; (4) cả hai thẻ có ràng buộc ghi hit kế thừa của `HARNESS.md`. | LEAD chạy |
| B7 | Lệnh 🔒 cho R2 do OWNER cấp riêng khi Run bắt đầu; lệnh 🔒 của R1 đã hết hiệu lực khi Run báo BLOCKED. Hồ sơ R1 lên PR `lead/` riêng (#192). | OWNER chốt 2026-12-07 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Thứ tự không đổi: TK-0079 (R2, lượt cuối) rồi TK-0077, rồi TK-0049, TK-0050. TK-0077 vẫn `depends_on [TK-0079]` và dùng cùng ràng buộc.
- `harness/VERSION` vẫn 1.1.1 ở `main`; dự kiến 1.1.2 sau TK-0079 và 1.1.3 sau TK-0077.
- Mã TK-0078 vẫn để dành cho thẻ sửa regex E20.
- O3.4 vẫn tắt.
<!-- END: CONSEQUENCES -->

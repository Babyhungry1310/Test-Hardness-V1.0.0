---
schema: 1
id: DEC-0066
date: "2026-12-07"
title: "TK-0048: ghi nhận R1 và R2 BLOCKED, sửa thẻ TK-0048 và TK-0077, cho phép R3 là lượt cuối"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0065"
supersedes: ""
cancels: []
waives: []
affects: [TK-0048, TK-0077, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md", "02_work/runs/TK-0048_R1_BLOCKED.md", "02_work/runs/TK-0048_R2_BLOCKED.md"]
keywords: [tk-0048, blocked, quet-ke-thua, sha-12, luat-lead-28]
---
## Status (newest first)
- 2026-12-07 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Run TK-0048 R1 nộp BLOCKED: test (b) của thẻ quét mọi `.md` và `.yaml` ngoài `03_output` tìm con trỏ `harness/HARNESS.md` hoặc `harness/RATIONALE.md` kèm `#` và chữ hoa; chữ mẫu trong chính thẻ bị tính là con trỏ thật. Nguyên nhân ở thẻ, không ở WORKER. | `02_work/runs/TK-0048_R1_BLOCKED.md` |
| A2 | PR #184 sửa chữ mẫu trong thẻ TK-0048 và đã merge, nhưng không kèm DEC (luật LEAD 28(a) yêu cầu DEC khi sửa thẻ rồi mở lại). DEC này ghi bù. | #184; `harness/rules/LEAD.md` luật 28 |
| A3 | Run TK-0048 R2 nộp BLOCKED ở bước quét trước commit theo đặc tả LEAD: (1) `scan.py` cho `harness/HARNESS.md` QUARANTINE với `dangerous_automerge` và `impersonation_owner_approved`; hai hit y hệt ở bản base, nằm ở dòng 88 và 682, trước khối chuyển (dòng 730–1104); (2) `quet_profile_hook` báo Hex High Entropy String ở `tools/tests/test_harness_split.py` do hằng số SHA 40 ký tự. Nguyên nhân ở đặc tả LEAD (đòi `scan.py` ALLOW cho mọi tệp), không ở WORKER. | `02_work/runs/TK-0048_R2_BLOCKED.md`; `03_output/CYC-08/checks/TK-0048_R2_scan.txt` |
| A4 | `tools/gate.py` G5 chấm theo chênh lệch base–head: hit có sẵn ở bản base của cùng tệp là kế thừa, không FAIL. SHA ngắn 7, 8, 9, 10 và 12 ký tự cho findings rỗng khi quét hồ sơ hook (LEAD thử); 40 ký tự thì có finding. | `tools/gate.py` (G5); LEAD thử 2026-12-07 |
| A5 | `validate.py` đòi số Run mới bằng số Run lớn nhất đã có ở base cộng 1. Trước #185 và #186 `main` không có hồ sơ Run nào của TK-0048; hồ sơ R1 và R2 chỉ nằm trong worktree, nay đã có ở `main`. | `tools/validate.py` dòng 105–106 |
| A6 | Luật LEAD 28: sau một lượt BLOCKED, LEAD sửa thẻ hoặc đặc tả rồi mở lại kèm DEC, hoặc hủy thẻ kèm DEC ghi mã ở `cancels`. Run thứ hai vẫn BLOCKED thì đưa về OWNER bằng khối QUESTION. | `harness/rules/LEAD.md` luật 28 |
| A7 | Số đo nền R2 trên `main` `047a140`: `pytest tools/tests` 645 passed, 2 skipped, 0 failed (853 giây). Khối phụ lục A–D (dòng 730–1104) khớp digest `sha256:fd87c424a3ea9aaafa963df8a9d0cbbfdf283bd53ab634db16f6ffa71ceb0542` ở DEC-0065 A7. | `03_output/CYC-08/checks/TK-0048_R2_base.txt`; DEC-0065 A7 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E (chọn): commit hồ sơ R1 và R2, sửa thẻ TK-0048 và TK-0077, DEC này cho phép R3 là lượt cuối.
- D2: hủy TK-0048 qua `cancels`, lập thẻ mới TK-0078, đổi `depends_on` của TK-0077. Không chọn: tốn thêm một lần sửa SRC-0003 và đứt mạch lịch sử.
- B: coi thẻ đã sửa là R1 mới. Không làm được: cùng mã TK thì `validate.py` bắt số Run tiếp nối.
- C: LEAD tự làm ngoài khung Run. Không chọn: bỏ tách vai WORKER và REVIEWER.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Ghi nhận nguyên nhân: R1 do lỗi thẻ (A1); R2 do lỗi đặc tả của LEAD (A3). Không do WORKER. | OWNER chốt 2026-12-07 |
| B2 | Commit hồ sơ `02_work/runs/TK-0048_R1_BLOCKED.md`, `02_work/runs/TK-0048_R2_BLOCKED.md` và bằng chứng ở `03_output/CYC-08/checks/` bằng hai PR hồ sơ riêng, R1 rồi R2 (mỗi PR một Run, theo tiền lệ TK-0047 R1 và TK-0069 R1), vì `validate.py` đòi số Run mới bằng số Run lớn nhất ở base cộng 1 và coi PR có hồ sơ Run là PR của thẻ đó (C3). Hồ sơ R2: `validate.py` đòi nhãn loop liên tục giữa các Run, nên nhãn loop trong hồ sơ R2 đổi từ `L01` thành `L02` (tên tệp bằng chứng giữ nguyên); đây là thay đổi duy nhất của LEAD trong hồ sơ. Cách này giữ số Run của R3 đúng và không mất lịch sử (A5). | OWNER chốt 2026-12-07 |
| B3 | Sửa thẻ TK-0048 và TK-0077 trong SRC-0003: thêm ràng buộc quét kế thừa (B4) và SHA 12 ký tự (B5); test (b) của TK-0048 loại thêm `02_work/runs` khỏi quét con trỏ vì bản ghi run là lịch sử không sửa. `write_scope`, `verify`, `line_budget`, `depends_on` và `done_when` không đổi. | OWNER chốt 2026-12-07 |
| B4 | Quy tắc quét trước commit: `scan.py` mỗi tệp đổi không được có lý do mới so với bản cùng tệp ở base (cách G5 chấm); BLOCK luôn dừng; tệp mới phải ALLOW; `quet_profile_hook` cho `findings` rỗng với mọi tệp mới hoặc đổi; có hit mới thì dừng và báo LEAD. | OWNER chốt 2026-12-07 |
| B5 | SHA base trong test: dùng SHA 12 ký tự của commit base lúc giao, không dùng chuỗi hex 40 ký tự; test tự kiểm lúc chạy `git rev-parse --verify <SHA 12 ký tự>^{commit}` trả đúng một commit và commit đó là base đã ghi; không lấy base bằng lệnh Git động như `merge-base`. | OWNER chốt 2026-12-07 |
| B6 | R3 là lượt cuối của TK-0048, cần lệnh 🔒 mới của OWNER cho từng tệp `harness/`, do OWNER cấp riêng khi Run bắt đầu; một vòng. R3 BLOCKED thì hủy TK-0048 bằng DEC riêng ghi mã ở `cancels`, không có R4. Đây là quyết định của OWNER theo luật LEAD 28, OWNER quyết lượt thứ ba. | OWNER chốt 2026-12-07 |
| B7 | Phần việc R2 không dùng làm kết quả. R3 làm lại từ `main`; digest khối chuyển của R3 phải bằng digest ở A7 (đối chứng), lệch thì dừng. Kết quả test, validate và số đo nền của R2 không thay bằng chứng của R3: `tools/tests` đầy đủ, đối chứng DEC-0045, `run_checks` và CI vẫn phải chạy. | OWNER chốt 2026-12-07 |
| B8 | `harness/rules/WORKER.md` không sửa ở đây (vùng 🔒); việc ghi quy tắc quét kế thừa vào luật WORKER để một thẻ riêng sau. Đặc tả WORKER mẫu cập nhật theo B4 và B5. | OWNER chốt 2026-12-07 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Thứ tự không đổi: TK-0048 (R3, lượt cuối) rồi TK-0077, rồi TK-0049, TK-0050. TK-0077 vẫn `depends_on [TK-0048]` và dùng cùng ràng buộc quét và SHA.
- Số Run tiếp theo của TK-0048 là R3 và nhãn loop đầu tiên là `L03`, vì hồ sơ R1 và R2 đã có ở base sau #185 và #186.
- `harness/VERSION` vẫn 1.1.1 ở `main`; dự kiến 1.1.2 sau TK-0048 và 1.1.3 sau TK-0077.
- O3.4 vẫn tắt.
<!-- END: CONSEQUENCES -->

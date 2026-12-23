---
schema: 1
id: PLAN
date: 2026-11-12
based_on: [DEC-0002, DEC-0006, DEC-0010, DEC-0013, DEC-0015, DEC-0016, DEC-0017, DEC-0019, DEC-0020, DEC-0021, DEC-0026, DEC-0031, DEC-0033, DEC-0036, DEC-0082, DEC-0088, DEC-0089, DEC-0090]
---
## Status (newest first)
- 2026-12-23 | ACTIVE | version: 16
- 2026-12-23 | ACTIVE | version: 15
- 2026-12-22 | ACTIVE | version: 14
- 2026-12-16 | ACTIVE | version: 13
- 2026-11-27 | ACTIVE | version: 12
- 2026-11-23 | ACTIVE | version: 11
- 2026-11-22 | ACTIVE | version: 10
- 2026-11-19 | ACTIVE | version: 9
- 2026-11-19 | ACTIVE | version: 8
- 2026-11-14 | ACTIVE | version: 7
- 2026-11-14 | ACTIVE | version: 6
- 2026-11-14 | ACTIVE | version: 5
- 2026-11-14 | ACTIVE | version: 4
- 2026-11-13 | ACTIVE | version: 3
- 2026-11-12 | ACTIVE | version: 2
- 2026-11-12 | ACTIVE | version: 1
<!-- ANCHOR: CYC_01 -->
## CYC-01
- TK-0001 | Tìm id câu hỏi bị trùng | depends: none | assignee: W1
- TK-0002 | Tạo data/bank.json 5 câu và hàm đọc ngân hàng câu hỏi | depends: none | assignee: W2
- TK-0004 | Giới hạn pytest về tests/ để lệnh kiểm toàn repo chạy được | depends: TK-0001, TK-0002 | assignee: W1
<!-- END: CYC_01 -->
<!-- ANCHOR: CYC_02 -->
## CYC-02
- TK-0003 | Xuất handout Markdown từ ngân hàng câu hỏi | depends: TK-0001, TK-0002 | assignee: W1
- TK-0005 | Handout kết thúc bằng đúng một LF và ghi file với newline LF | depends: TK-0003 | assignee: W1
<!-- END: CYC_02 -->
<!-- ANCHOR: CYC_03 -->
## CYC-03
- Đã đóng (`04_control/gates/CYC-03_PASS.md`): TK-0006, TK-0007, TK-0008, TK-0032, TK-0034, TK-0035, TK-0018, TK-0027. Mô tả thẻ: `git show 8915eec:01_plan/PLAN.md` (DEC-0082#CONSEQUENCES)
<!-- END: CYC_03 -->
<!-- ANCHOR: CYC_03_BATCHES -->
## CYC-03 batches
- B1 | tasks: TK-0006, TK-0007, TK-0008 | after: none
- B2 | tasks: TK-0027, TK-0032, TK-0034 | after: B1
- B3 | tasks: TK-0035 | after: B2
- B4 | tasks: TK-0018 | after: B3
<!-- END: CYC_03_BATCHES -->
<!-- ANCHOR: CYC_04 -->
## CYC-04
- Đã đóng (`04_control/gates/CYC-04_PASS.md`): TK-0009, TK-0010, TK-0019, TK-0029. Mô tả thẻ: `git show 8915eec:01_plan/PLAN.md` (DEC-0082#CONSEQUENCES)
<!-- END: CYC_04 -->
<!-- ANCHOR: CYC_04_BATCHES -->
## CYC-04 batches
- B1 | tasks: TK-0009 | after: none
- B2 | tasks: TK-0010, TK-0019 | after: B1
- B3 | tasks: TK-0029 | after: B2
<!-- END: CYC_04_BATCHES -->
<!-- ANCHOR: CYC_05 -->
## CYC-05
- Đã đóng (`04_control/gates/CYC-05_PASS.md`): TK-0011, TK-0012, TK-0020, TK-0021. Mô tả thẻ: `git show 8915eec:01_plan/PLAN.md` (DEC-0082#CONSEQUENCES)
<!-- END: CYC_05 -->
<!-- ANCHOR: CYC_05_BATCHES -->
## CYC-05 batches
- B1 | tasks: TK-0011, TK-0012, TK-0020, TK-0021 | after: none
<!-- END: CYC_05_BATCHES -->
<!-- ANCHOR: CYC_06 -->
## CYC-06
- Đã đóng (`04_control/gates/CYC-06_PASS.md`): TK-0013, TK-0014, TK-0022, TK-0023. Mô tả thẻ: `git show 8915eec:01_plan/PLAN.md` (DEC-0082#CONSEQUENCES)
<!-- END: CYC_06 -->
<!-- ANCHOR: CYC_06_BATCHES -->
## CYC-06 batches
- B1 | tasks: TK-0013 | after: none
- B2 | tasks: TK-0014, TK-0022 | after: B1
- B3 | tasks: TK-0023 | after: B2
<!-- END: CYC_06_BATCHES -->
<!-- ANCHOR: CYC_07 -->
## CYC-07
- Đã đóng (`04_control/gates/CYC-07_PASS.md`): TK-0015, TK-0016, TK-0024, TK-0025, TK-0026, TK-0028, TK-0017. Mô tả thẻ: `git show 8915eec:01_plan/PLAN.md` (DEC-0082#CONSEQUENCES)
<!-- END: CYC_07 -->
<!-- ANCHOR: CYC_07_BATCHES -->
## CYC-07 batches
- B1 | tasks: TK-0015, TK-0016, TK-0024, TK-0025 | after: none
- B2 | tasks: TK-0026 | after: B1
- B3 | tasks: TK-0028 | after: B2
- B4 | tasks: TK-0017 | after: B3
<!-- END: CYC_07_BATCHES -->
<!-- ANCHOR: CYC_08 -->
## CYC-08
- TK-0036 | Copy H0–H4 DỰ THẢO vào 05_memory/upstream/ | depends: none | assignee: W1
- TK-0037 | Tạo DSC E1–E26, DEC-0031 Kaizen, cập nhật STATE và RSK-0004 theo E14=tách | depends: TK-0036 | assignee: W1
- TK-0038 | Đóng băng đặc tả 3 phiên chuẩn + chỉ số CS1–CS4 | depends: TK-0037 | assignee: W1
<!-- END: CYC_08 -->
<!-- ANCHOR: CYC_08_BATCHES -->
## CYC-08 batches
- B1 | tasks: TK-0036 | after: none
- B2 | tasks: TK-0037 | after: B1
- B3 | tasks: TK-0038 | after: B2
<!-- END: CYC_08_BATCHES -->
<!-- ANCHOR: CYC_09 -->
## CYC-09
- Đã DONE (DEC-0082 Đ9): TK-0089, TK-0092, TK-0090. Mô tả thẻ: `git show 86b5c8e:01_plan/PLAN.md`
- TK-0093 | Lượt-4: CI chạy tools/tests khi PR chạm tools/ hoặc catalog, và trên main (PT-3 phần 1, DEC-0088; TK-0088 lập lịch ở PR thẻ sau, trước Run TK-0093) | depends: TK-0090 | assignee: W1
- TK-0094 | Lượt-4b: sửa TestTaskCard trong tools/tests/test_gate.py để tools-tests xanh trên runner (DEC-0090) | depends: TK-0093 | assignee: W1
- TK-0088 | Lượt-5: luu_output ghi log hỏng giữa chừng thì mã 125 kèm dấu chưa đủ (PT-3 phần 2, DEC-0089; Go cần TK-0094 DONE, DEC-0090) | depends: TK-0093, TK-0094 | assignee: W1
<!-- END: CYC_09 -->
<!-- ANCHOR: CYC_09_BATCHES -->
## CYC-09 batches
- B1 | tasks: TK-0089 | after: none
- B2 | tasks: TK-0092 | after: B1
- B3 | tasks: TK-0090 | after: B2
- B4 | tasks: TK-0093 | after: B3
- B5 | tasks: TK-0088 | after: B6
- B6 | tasks: TK-0094 | after: B4
<!-- END: CYC_09_BATCHES -->
<!-- ANCHOR: RISKS -->
## Risks
- RSK-0001
- RSK-0004
- RSK-0005
- RSK-0006
<!-- END: RISKS -->

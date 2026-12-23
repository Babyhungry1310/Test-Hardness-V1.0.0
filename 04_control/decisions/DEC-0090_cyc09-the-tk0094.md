---
schema: 1
id: DEC-0090
date: "2026-12-23"
title: "CYC-09: thẻ TK-0094 sửa test_gate và thứ tự trước Run TK-0088"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0088#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0089, 01_plan/PLAN.md, TK-0094, TK-0088, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, tk-0094, tools-tests, test-gate, ci]
---
## Status (newest first)
- 2026-12-23 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- PR #257 (TK-0093 R1) đã merge `a2c21821ae60d86f6353f1f7bbc0d9d66d395a49`. Job `test` trên `main` (run 51353011600, sự kiện `push`) kết luận `failure`: bước `tools-tests` chạy `python -X utf8 -m pytest -q -rf tools/tests` ra `5 failed, 693 passed, 2 skipped, 9 subtests passed in 522.88s`.
- Cả 5 subtest lỗi đều ở `tools/tests/test_gate.py`: `TestTaskCard::test_task_card_duplicate_exit2` (case `broken`: `Committer identity unknown`; `missing_verify`, `wrong_id`, `missing_scope`: `already a rebase-merge directory`) và `TestTaskCard::test_task_card_tasks_dir_wins_over_src` (source `tasks`: `Committer identity unknown`). Lệnh lỗi: `git rebase -q main` do hàm trợ giúp `git()` của test gọi. Runner: Windows Server 2025, Python 3.12.10, git 2.56.1.windows.2.
- Nguyên nhân gốc chưa xác định. Quan sát từ mã, chưa kiểm chứng: `commit()` truyền danh tính trong `env`, còn `git("rebase", ...)` gọi với `env=None`. Chưa tái hiện cục bộ: tại `a2c2182`, `TestTaskCard` đạt 5 passed, 7 subtests trên máy Windows có cấu hình git toàn cục rỗng.
- `verify.yml` chạy `tools-tests` khi PR chạm `tools/`; TK-0088 chạm `tools/`, nên lỗi còn thì bước đó đỏ ở PR Run của TK-0088.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Không sửa: `main` đỏ; điều kiện 5 của cổng giữa kỳ (job `tools-tests` đạt trên đúng SHA merge) không đạt; PR Run TK-0088 đỏ vì lỗi không thuộc nó.
- Gộp sửa vào TK-0088: vượt phạm vi một hành vi và trần 550 dòng của DEC-0089, lẫn lỗi test với gói V2.6.
- Thẻ riêng một tệp, chạy trước TK-0088. Đề xuất của LEAD; OWNER quyết bằng merge.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Lập thẻ TK-0094: `write_scope` đúng `tools/tests/test_gate.py`, mục tiêu hai node trên không còn đỏ trên runner CI. Không sửa `tools/gate.py`, không nới assertion, không xóa hay skip test. Nguyên nhân gốc do Worker xác định bằng bằng chứng; DEC này không kết luận nguyên nhân.
2. Lịch: thêm B6 | TK-0094 | after: B4; B5 (TK-0088) đổi thành `after: B6`. TK-0094 `depends_on: [TK-0093]`; dòng PLAN của TK-0088 ghi thêm `depends: TK-0094`.
3. Điều chỉnh DEC-0089 mục 8, phần điều kiện `Go` TK-0088: thêm TK-0094 `DONE` đã merge. Điều kiện còn lại của mục 8 và điều kiện thẻ TK-0091 `ASSIGNED` giữ nguyên. Thẻ TK-0088 không đổi trong PR này (giữ trong 5 path của G1); điều kiện nằm ở DEC này và ở PLAN.
4. Bằng chứng nghiệm thu của TK-0094 là CI: bước `tools-tests` trên PR Run không `skipped` và `success`, không còn hai node trên; sau merge, job `test` trên `main` đạt trên đúng SHA merge.
5. Run TK-0094 chạm `tools/`: gate chạy `--run-tools-tests`, Windows thêm `--timeout 1800` (DEC-0072 B3).
6. Ngoài phạm vi: sổ CYC-09 cho TK-0093, ghi sai lệch của TK-0093 R1 (4 ca CI chưa chạy, strict trên worktree) và chạy bù 4 ca CI nằm ở PR thẻ TK-0091.
7. DEC này không cấp `Go`, không miễn kiểm định, gate, review hoặc test nào, không thêm ngoại lệ gate, không đổi cài đặt GitHub hay runner.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC-0089 giữ `ACTIVE`, đọc kèm DEC này ở mục 8. PLAN lên version 16 với TK-0094 và lịch B6. STATE bỏ DEC-0080 khỏi danh sách gần đây; DEC-0080 vẫn ACTIVE.
<!-- END: CONSEQUENCES -->

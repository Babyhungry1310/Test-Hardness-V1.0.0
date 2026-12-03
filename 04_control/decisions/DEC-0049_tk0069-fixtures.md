---
schema: 1
id: DEC-0049
date: "2026-12-03"
title: "Sửa hai fixture TK-0045 sau merge"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0048#CONSEQUENCES"
supersedes: ""
cancels: []
waives: []
affects: [TK-0045, TK-0069]
keywords: [fixture, windows, venv]
---
## Status (newest first)
- 2026-12-03 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
Sau #138, gate venv Windows tái lập hai lỗi fixture: PATH của ca missing còn scanner và ca without_cat ghép Scripts hai lần.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
OWNER chọn task riêng để sửa hai fixture.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
TK-0069 fixes TK-0045, chỉ sửa tools/tests/test_hooks_secret.py và có tối đa hai loop. Thẻ trong SRC-0003 phải merge trước Run. Nếu ca scanner thực sự vắng cho thấy hook vẫn cho phép push, báo BLOCK để OWNER quyết.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hoàn tất TK-0069 trước P0e và P1.
<!-- END: CONSEQUENCES -->

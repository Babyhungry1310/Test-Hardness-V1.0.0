---
schema: 1
id: DEC-0092
date: "2026-12-24"
title: "CYC-09: ghi nhận TK-0093/0094 và chuẩn bị PT-5 TK-0091"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0090#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, DEC-0088, DEC-0089, DEC-0090, DEC-0091, 01_plan/PLAN.md, TK-0091, TK-0093, TK-0094, TK-0088, CYC-09, 04_control/STATE.md]
keywords: [cyc-09, tk-0091, batch-check, tk-0093, tk-0094, midcycle-gate]
---
## Status (newest first)
- 2026-12-24 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- PR #257 merged at `a2c21821ae60d86f6353f1f7bbc0d9d66d395a49`. The four required CI cases were not run on GitHub before merge. The `test` job on that merge SHA failed: 5 failed, 693 passed, 2 skipped, 9 subtests passed in 522.88s (run 51353011600).
- PR #260 merged at `e2cf6a2e090497bf5e28e6148273b3d804dea289`. The `test` job on that main SHA succeeded (run 51572483444); this does not change the fact that the four cases were not run before PR #257 merged.
- PR #257 records Linux simulations of the four cases as not substituting for GitHub CI. Its current body and comments do not contain an OWNER backfill-results table.
- TK-0093 R1 strict before commit ran on the worktree, not an isolated snapshot. DEC-0090#RATIONALE item 6 assigned recording this deviation in CYC-09 and carrying the four-case backfill table in the PR for TK-0091.
- TK-0094 R1 records use of temporary `GIT_TEMPLATE_DIR` and `/cmd` at the start of PATH, limited to verify, comparison, and final gate commands.
- DEC-0082#ACCEPTANCE condition 5 states: “TK-0093 DONE; 4 ca trước merge đạt; job tools/tests trên main sau merge đạt trên đúng SHA merge (bỏ qua hoặc đỏ là chưa đạt).”
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Count the green `test` job after PR #260 as satisfying condition 5: this would omit its separate pre-merge four-case requirement.
- Record condition 5 as not met under its wording, ask OWNER whether documented backfill results are acceptable, and do not waive or rewrite the condition.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Record TK-0093 R1 as DONE at PR #257 and TK-0094 R1 as DONE at PR #260 in `CYC-09.md`, including the missed pre-merge cases, the failed job at `a2c2182`, the green job at `e2cf6a2`, and TK-0094's documented environment additions.
2. Keep DEC-0082#ACCEPTANCE condition 5 unchanged and not passed: the four cases were not run before PR #257 merged. Do not decide that later results satisfy the condition.
3. Add TK-0091 to PLAN version 17 as B7 after B5/TK-0088, matching DEC-0082#RATIONALE and SRC-0010 §4.2. Create the task to make `batch_check` report `WAIT_EXTRA` for an unscheduled task card and make `validate` call it.
4. Per DEC-0090#RATIONALE item 6, this PR records the TK-0093 strict-on-worktree deviation and is the destination for the four-case backfill table. OWNER decision requested: provide that table and state whether OWNER accepts its results as evidence for condition 5. Until OWNER decides, retain condition 5 as not met and do not issue a gate conclusion.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Effective when OWNER merges. PLAN advances to version 17 and adds TK-0091 in B7; CYC-09 records TK-0093/0094 DONE and TK-0091 ASSIGNED. No Run is started or authorized by this DEC. DEC-0082#ACCEPTANCE condition 5 remains unchanged; OWNER's backfill question stays open.
<!-- END: CONSEQUENCES -->

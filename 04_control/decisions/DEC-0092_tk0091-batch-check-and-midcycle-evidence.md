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
- PR #257 merged at `2026-12-23T14:13:17Z`, merge SHA `a2c21821ae60d86f6353f1f7bbc0d9d66d395a49`. The four required GitHub CI cases were not run before merge. Its `test` job failed (run [51353011600](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51353011600), job [158653263475](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51353011600/job/158653263475)): `5 failed, 693 passed, 2 skipped, 9 subtests passed in 522.88s`.
- PR #260 merged at `2026-12-24T11:09:58Z`, squash merge SHA `e2cf6a2e090497bf5e28e6148273b3d804dea289` (M). Its `test` job on M succeeded (run [51572483444](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51572483444), job [159394317835](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51572483444/job/159394317835)): `693 passed, 2 skipped, 14 subtests passed in 637.10s`. The `test` job on `a2c2182` was red; this record does not call it green.
- PR #257 records Linux simulations of the four cases as not substituting for GitHub CI. Its current body and comments do not contain an OWNER backfill-results table.
- TK-0093 R1 strict before commit ran on the worktree, not an isolated snapshot. DEC-0090#RATIONALE item 6 assigned recording this deviation in CYC-09 and carrying the four-case backfill table in the PR for TK-0091.
- Ancestry record for TK-0094: PR #260 head `854e10d99a3fb5b1bf91318a5e681a1fe1e7f261` is not an ancestor of `origin/main` (`git merge-base --is-ancestor` exit 1) because #260 was squash-merged. M's tree is `a3336af36ec119623b0a64f675d4618139f4b4f4`. This records the ancestry and tree facts without claiming when the tree comparison occurred relative to backfill runs.
- Four post-merge backfill cases ran against base M. PRs #261–#264 were all closed without merge; in each run, head equaled checkout SHA:

| Case | PR / run | Base M; head = checkout | `verify` / `tools-tests` | Expected red nodes | Exact pytest summary | Run updated UTC | Result |
|---|---|---|---|---|---|---|---|
| 1 | [#261](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/pull/261) / [51577466450](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51577466450/job/159410935508) | `e2cf6a2`; `519d88eec407c3ac6a50ee9f811a560273e2467d` | PASS / PASS | — | `693 passed, 2 skipped, 14 subtests passed in 515.49s` | `2026-12-24T11:51:32Z` | ĐẠT |
| 2 | [#262](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/pull/262) / [51577476610](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51577476610/job/159410968090) | `e2cf6a2`; `05cc4134b8486f5225f3486dd493154422011fc2` | FAIL / FAIL, đúng kỳ vọng | `test_branch_names.py::test_each_kind_has_exact_and_near_miss`<br>`test_branch_names.py::test_input_names_are_classified`<br>`test_branch_names.py::test_cli_exit_codes` | `3 failed, 690 passed, 2 skipped, 14 subtests passed in 584.01s` | `2026-12-24T11:52:53Z` | ĐẠT — chỉ đỏ đúng 3 node |
| 3 | [#263](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/pull/263) / [51577484957](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51577484957/job/159410996412) | `e2cf6a2`; `e54a5c52488428e9d23e75b14ead3fc62eff73ec` | FAIL / FAIL, đúng kỳ vọng | `test_model_check.py::test_live_catalog_passes` | `1 failed, 692 passed, 2 skipped, 14 subtests passed in 593.93s` | `2026-12-24T11:53:03Z` | ĐẠT — chỉ đỏ đúng 1 node |
| 4 | [#264](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/pull/264) / [51577496087](https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/51577496087/job/159411033193) | `e2cf6a2`; `77053c10ca5f6d9b1ab3fdb59f07bba46bba794d` | PASS / SKIPPED, như dự kiến | — | `tools-tests` không chạy (SKIPPED) | `2026-12-24T11:42:50Z` | ĐẠT |
- Ca 2 và 3 đạt vì chỉ đỏ đúng các node dự kiến, không có node đỏ thừa. Ca 4 đạt vì `tools-tests` SKIPPED như thiết kế.
- TK-0094 R1 records use of temporary `GIT_TEMPLATE_DIR` and `/cmd` at the start of PATH, limited to verify, comparison, and final gate commands.
- DEC-0082#ACCEPTANCE condition 5 states: “TK-0093 DONE; 4 ca trước merge đạt; job tools/tests trên main sau merge đạt trên đúng SHA merge (bỏ qua hoặc đỏ là chưa đạt).”
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- OWNER option A: accept the four backfill results on M and the green `test` job on M as substitute evidence for TK-0093 only.
- Alternative not selected: leave TK-0093 without accepted substitute evidence while preserving only the literal pre-merge evidence requirement.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Record TK-0093 R1 as DONE at PR #257 and TK-0094 R1 as DONE at PR #260 in `CYC-09.md`, including the missed pre-merge cases, the failed job at `a2c2182`, the green job at `e2cf6a2`, and TK-0094's documented environment additions.
2. Keep DEC-0082#ACCEPTANCE condition 5 verbatim and record that it was unmet as written when PR #257 merged: the four cases had not run before merge, and the `test` job on `a2c2182` was red.
3. Add TK-0091 to PLAN version 17 as B7 after B5/TK-0088, matching DEC-0082#RATIONALE and SRC-0010 §4.2. Create the task to make `batch_check` report `WAIT_EXTRA` for an unscheduled task card and make `validate` call it. The check covers only cycles that have a `CYC_nn_BATCHES` anchor and no `04_control/gates/CYC-nn_PASS.md`; closed CYC-03 (2 cards) and CYC-08 (10 cards) have unscheduled cards and are not rescheduled.
4. Per DEC-0090#RATIONALE item 6, this PR records the TK-0093 strict-on-worktree deviation and the four-case backfill table. Apply OWNER's option A: accept the results on M and the green `test` job on M as substitute evidence for TK-0093 only. This does not claim that the cases ran before PR #257 merged or that the job on `a2c2182` was green.
5. The acceptance is limited to TK-0093 R1, creates no precedent, changes no text in DEC-0082, and does not waive or alter any other acceptance condition.
6. TK-0091 is currently the last CYC-09 card. Once TK-0088 and TK-0091 are both DONE, `drift_check` returns `C6_UNKNOWN` and strict fails. Therefore `Go` for TK-0091 R1 also requires another real CYC-09 card on `main`, not DONE or CANCELLED, with its task file, PLAN line and batch line. LEAD adds it in a separate `lead/` PR. This does not relax strict or any gate.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Effective when OWNER merges. PLAN advances to version 17 and adds TK-0091 in B7; CYC-09 records TK-0093/0094 DONE, the deviations and backfill evidence, and TK-0091 ASSIGNED. No Run is started or authorized by this DEC. DEC-0082#ACCEPTANCE condition 5 remains unchanged; the evidence substitution is limited to TK-0093 R1.
<!-- END: CONSEQUENCES -->

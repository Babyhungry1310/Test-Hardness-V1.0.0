---
schema: 1
id: DEC-0086
date: "2026-12-20"
title: "Model metadata and independent review: scoped CYC-09 amendments"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: ""
supersedes: DEC-0084
cancels: []
waives: []
affects: [DEC-0082, DEC-0084, DEC-0085, harness/MODEL_POLICY.md, harness/HARNESS.md, harness/rules/REVIEWER.md, 04_control/STATE.md]
keywords: [model, metadata, independent-review, cyc-09]
---
## Status (newest first)
- 2026-12-20 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
Per OWNER confirmation, this scoped CYC-09 harness upgrade follows HARNESS.md section 11, including the DEC and STATE companion records. This confirms the section 11 upgrade and companion-record scope only. Whether the model-policy amendment also falls under LEAD rule 14 CHANGE, requiring a REQ-nnnn that is later resolved by this DEC, remains to be determined under that rule. No additional DEC is created, and this candidate does not preemptively create a REQ. If LEAD rule 14 applies, LEAD must create the REQ and have it resolved by this DEC before merge. This decision is prospective and takes effect only on valid merge; until then the base clauses control. The affected clauses are DEC-0082 B1 and Đ2 and DEC-0085 E3 and E7. DEC-0084 remains active and sets the transition until this DEC takes effect. The `affects` field records impact only and does not expand this scope.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Keep model-identity/catalog and different-line checks under the current decisions.
- Remove only model identity gates while preserving WORKER strength, test authorship competence, reviewer independence, exact-head evidence, and every other technical, security, access, hook, and Go condition.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Model identity is optional session metadata. Record `UNKNOWN` when a reliable source from that session is unavailable. Never infer actual identity from catalog, route, requested model, agent name, or configuration. `UNKNOWN` describes only metadata; it does not waive or prove independence, competence, authority, security, or any other fact. Metadata does not block work assignment, review, or merge; their existing task, independence, evidence, technical, security, and access controls still apply.
2. A REVIEWER is an independent session that did not create the material under review. It independently checks the diff, evidence, acceptance criteria, and technical, security, and access controls. The reviewer checks the full PR HEAD SHA before verdict and rechecks diff/evidence if that SHA changes. A model name or model difference is not evidence of independence.
3. On valid merge, this DEC makes only the following prospective model-identity changes:
   - DEC-0082 B1: retain the strong-WORKER competence condition, one open Run before the mid-cycle gate, OWNER's 100% read, and all other B1 conditions. Replace only the reviewer-different-model-line condition with clause 2. Strong WORKER is a competence/task condition and remains testable from task requirements and work evidence; it is not inferred from catalog/actual model identity.
   - DEC-0082 Đ2: retain verbatim the rule that acceptance tests are written by LEAD or a strong model, and retain the stated test count, `pytest -rf` failure evidence, valid-run criteria, loop format, verify path, and all technical evidence requirements. The strong-model author qualification remains a test-task competence condition; assess it from test design and evidence, never from catalog or actual-model identity. Replace only mandatory actual-model logging from tool logs with optional session metadata or `UNKNOWN`; never treat the metadata as test evidence or relax test quality.
   - DEC-0085 E3: only for TK-0092 R2 and within E2, replace the VERIFIED/SELF_REPORTED model-source tiers, different-line comparison, and stop solely because model identity is unknown with the metadata rule in clause 1. Preserve E3's task/time/authority limits, independent reviewer who did not author the product, LEAD evidence recheck, OWNER full-PR read, technical/security/access/test/DONE controls, and all other non-identity provisions. `UNKNOWN` is not evidence for any remaining condition.
   - DEC-0085 E7 condition 4: before L04, preflight only that an independent reviewer is expected to be available and has not participated in authoring. Do not require final-head review before the product/PR HEAD exists. After the product PR exists, review the full SHA of that exact HEAD and recheck evidence if the head changes. Keep permission and hook preflight unchanged.
4. Do not change DEC-0085 E6 rights/hook checks or E7 conditions 1-3 and 5-6. The OWNER's already issued conditional Go is retained; this amendment does not revoke or reissue it and does not request it again by default. Use it only within its existing conditions; do not infer authorization if those conditions are absent, withdrawn, or expired.
5. `affects` records impact only. OWNER has confirmed the limited prospective scope in item 3. DEC-0082 and DEC-0085 remain ACTIVE and their historical text/status lines are not edited; on merge only the listed model-identity clauses are replaced. All non-model and unlisted conditions remain in force. Until this DEC is merged, the active base clauses control.
6. DEC-0084 is the only whole DEC superseded, and only when this DEC takes effect. Preserve its non-model controls: independent review, OWNER full-diff read, technical/security/access controls, inherited scanner label/`decoded_skipped`/fingerprint/profile, stop and report on BLOCK or new finding, and the requirement that DEC-0085 is effective before its TK-0092-specific terms are used. A prior R1 PASS is not used to accept R2. The preserved controls do not expand the old scope or extend its CYC-09/replacement sunset. G5/profile never replaces the scan label; no external data is released. This DEC grants no new Go; the already-issued conditional Go remains subject to its original conditions.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
This DEC is effective only after explicit OWNER decision and valid merge. In the same PR, DEC-0086 is ACTIVE, DEC-0084 receives the append-only status `SUPERSEDED_BY DEC-0086` and is moved unchanged apart from that new status line into `decisions/superseded/`, and STATE is corrected/projected. DEC-0082 and DEC-0085 remain ACTIVE. STATE retains its recorded base reference for traceability; do not require or invent a future merge SHA. Run C6 on the exact simulated candidate HEAD before merge; do not defer C6 until after merge. No R2 Run is started by this DEC.
<!-- END: CONSEQUENCES -->

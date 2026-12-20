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
This candidate is presented for review as a possible harness upgrade under HARNESS.md section 11, which calls for a PR on upgrade/<version> with one DEC stating changes and impact. Whether the requested change is classified only as that upgrade or also as a CHANGE under LEAD rule 14 (line 18) is not established here. No REQ is claimed or fabricated. If LEAD classifies it as a CHANGE, the required REQ and later RESOLVED_BY linkage remain outstanding process requirements; this DEC does not supply them or grant itself authority. The affected clauses are DEC-0082 B1 and Đ2, and DEC-0085 E3 and E7. DEC-0084 remains active and sets a transition; DEC-0085 remains active. This decision is a proposal and does not gain authority merely by listing records under `affects`.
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
3. If OWNER has authority and this DEC becomes effective, it proposes only these prospective model-identity changes:
   - DEC-0082 B1: retain the strong-WORKER competence condition, one open Run before the mid-cycle gate, OWNER's 100% read, and all other B1 conditions. Replace only the reviewer-different-model-line condition with clause 2. Strong WORKER is a competence/task condition and remains testable from task requirements and work evidence; it is not inferred from catalog/actual model identity.
   - DEC-0082 Đ2: retain verbatim the rule that acceptance tests are written by LEAD or a strong model, and retain the stated test count, `pytest -rf` failure evidence, valid-run criteria, loop format, verify path, and all technical evidence requirements. The strong-model author qualification remains a test-task competence condition; assess it from test design and evidence, never from catalog or actual-model identity. Replace only mandatory actual-model logging from tool logs with optional session metadata or `UNKNOWN`; never treat the metadata as test evidence or relax test quality.
   - DEC-0085 E3: only for TK-0092 R2 and within E2, replace the VERIFIED/SELF_REPORTED model-source tiers, different-line comparison, and stop solely because model identity is unknown with the metadata rule in clause 1. Preserve E3's task/time/authority limits, independent reviewer who did not author the product, LEAD evidence recheck, OWNER full-PR read, technical/security/access/test/DONE controls, and all other non-identity provisions. `UNKNOWN` is not evidence for any remaining condition.
   - DEC-0085 E7 condition 4: before L04, preflight only that an independent reviewer is expected to be available and has not participated in authoring. Do not require final-head review before the product/PR HEAD exists. After the product PR exists, review the full SHA of that exact HEAD and recheck evidence if the head changes. Keep permission and hook preflight unchanged.
4. Do not change DEC-0085 E6 rights/hook checks or E7 conditions 1-3 and 5-6. The OWNER's already issued conditional Go is retained; this amendment does not revoke or reissue it and does not request it again by default. Use it only within its existing conditions; do not infer authorization if those conditions are absent, withdrawn, or expired.
5. `affects` declares impact only and grants no authority. DEC-0082 and DEC-0085 stay ACTIVE, their files and historical status lines are not edited, and their non-model requirements remain in force. OWNER must explicitly decide that the narrow B1/Đ2/E3/E7 changes are within OWNER authority. If that authority is not confirmed, the current clauses continue to control.
6. DEC-0084 is the only whole DEC superseded. Preserve its non-model controls: independent review, OWNER full-diff read, technical/security/access controls, inherited scanner label/`decoded_skipped`/fingerprint/profile, stop and report on BLOCK or new finding, and the requirement that DEC-0085 is effective before its TK-0092-specific terms are used. G5/profile never replaces the scan label; no external data is released by this DEC.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
This DEC is effective only after explicit OWNER decision and valid merge. In the same PR, DEC-0086 is ACTIVE, DEC-0084 receives the append-only status `SUPERSEDED_BY DEC-0086` and is moved unchanged apart from that new status line into `decisions/superseded/`, and STATE is corrected/projected. DEC-0082 and DEC-0085 remain ACTIVE. STATE retains its recorded base reference for traceability; do not require or invent a future merge SHA. Run C6 on the exact simulated candidate HEAD before merge; do not defer C6 until after merge. No R2 Run is started by this DEC.
<!-- END: CONSEQUENCES -->

---
schema: 1
id: DEC-0054
date: "2026-12-04"
title: "TK-0072: fixture scan integrity and evidence conventions"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0053#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [TK-0072]
keywords: [pre-push, evidence, fixture]
---
## Status (newest first)
- 2026-12-04 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
Post-TK-0071 audit on Windows and Linux agrees: 648 paths, 614 unique OIDs, 580 ALLOW and 34 BLOCK. The new TK-0071 scan evidence contributes a BLOCK that still needs classification. The intentional Hex detection in test_scan_integrity must remain covered.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
Keep merged artifacts intact. Apply the evidence convention prospectively and generate the synthetic regression input at test runtime.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Open TK-0072 for the fixture in test_scan_integrity, with E20 and the existing positive and negative assertions.
2. For new evidence, label verified digests with sha256: and Git object IDs with git:. Avoid bare long hex in quotes and single-line key: hex evidence files. Check each file before commit with scripts/quet_profile_hook.py --file from the verified support package. Findings must be empty.
3. Keep merged evidence intact. Preserve the hook and rule profile. Grant no exceptions and keep O3.4 off.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Assign TK-0072 after this card merges. Record classification of remaining audit findings separately.
<!-- END: CONSEQUENCES -->

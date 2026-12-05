---
schema: 1
task: TK-0047
run: 1
outcome: BLOCKED
model: "UNKNOWN"
branch: task/TK-0047-R1
outputs:
  - 02_work/runs/TK-0047_R1_BLOCKED.md
  - 03_output/CYC-08/checks/TK-0047_R1_L01.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02.txt
  - 03_output/CYC-08/checks/TK-0047_R1_scan.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02_gate_metadata.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02_aa3c128.patch
evidence:
  - 03_output/CYC-08/checks/TK-0047_R1_L01.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02.txt
  - 03_output/CYC-08/checks/TK-0047_R1_scan.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02_gate_metadata.txt
  - 03_output/CYC-08/checks/TK-0047_R1_L02_aa3c128.patch
done_check: []
loops:
  - "L01 | PASS | passed=21 failed=0 skipped=0 product=git:b11ac6a0c1b796ea5aa3c41a46124597df98f4aa"
  - "L02 | FAIL | passed=604 failed=1 check=G11 test=test_drift_check.py::test_validate_drift_and_readme head=git:aa3c128fb7f940027db0b5b1cdfcfb1ae69536d2"
deviations:
  assumptions:
    - "L02 product verify tests passed; full gate G11 failed on unrelated broken-anchor cycle."
  differences:
    - "PR #164 closed without merge; branch task/TK-0047-R1 kept."
    - "Local DONE draft at L02 verify head is superseded by this BLOCKED record per DEC-0056."
    - "Gate L02 sha256:04f9c047f1b0adf63e0e97b3670f85ae9af64eafa9f1d48a66adf157eef32a36"
    - "L02 head patch sha256:327911e82d000a3153691cdab2b2fe58d1c213ad700425fd99a41f053a19b876 for git:aa3c128fb7f940027db0b5b1cdfcfb1ae69536d2"
  unverified:
    - "R2 not started; awaiting OWNER dispatch on task/TK-0047-R2 after this dossier merges."
escalate: "yes"
escalation:
  spec: "DEC-0056"
  problem: "R1 used max_loops=2. L02 gate FAIL G11 because test_drift_check.py::test_validate_drift_and_readme failed when a base cycle with broken anchors unrelated to any task produced a C9 finding; card lacked valid-anchor, related-cycle, and establishment-date rules."
  proposal: "Keep R1 blocked. Implement R2 on task/TK-0047-R2 from main after DEC-0056 using clarified rules; do not edit tools/tests/test_drift_check.py; reference pack TUVAN_TK0047_C9 MANIFEST sha256:94a5127d461e5b9590237902857cf3c2877d61dcb8b35ba34b318d1ef3ba59d3."
touched_protected: "no"
keywords: [tk-0047, c9, blocked, dec-0056, g11]
usage: []
---

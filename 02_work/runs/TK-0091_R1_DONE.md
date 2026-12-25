---
schema: 1
task: TK-0091
run: 1
outcome: DONE
model: "claude-opus-5-6"
branch: task/TK-0091-R1
outputs:
  - tools/batch_check.py
  - tools/validate.py
  - tools/tests/test_batch_check.py
evidence:
  - 03_output/CYC-09/checks/TK-0091_R1_L01_verify.txt
done_check:
  - "1 → 03_output/CYC-09/checks/TK-0091_R1_L01_verify.txt"
  - "2 → 03_output/CYC-09/checks/TK-0091_R1_L01_verify.txt"
loops:
  - "L01 | PASS | loai=MA sha=3863d92"
deviations:
  assumptions:
    - "validate chỉ liệt kê WAIT_EXTRA; các vi phạm batch_check khác không được đưa vào issues."
  differences:
    - "validate đọc PLAN, thẻ và cổng từ HEAD qua git archive, giữ quy ước bỏ qua thay đổi chưa commit."
    - "Thẻ có YAML hỏng nay thành vi phạm của batch_check thay vì traceback."
    - "Gate chạy với /cmd ở đầu PATH để test_hooks_secret tìm được sh."
  unverified: []
escalate: "no"
escalation: {spec: "", problem: "", proposal: ""}
touched_protected: "no"
keywords: []
usage: []
---

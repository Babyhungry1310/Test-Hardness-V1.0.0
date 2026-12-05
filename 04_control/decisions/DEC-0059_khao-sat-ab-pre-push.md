---
schema: 1
id: DEC-0059
date: "2026-12-05"
title: "Cho phép khảo sát A/B hook pre-push song song TK-0048"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0058#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0058, "04_control/STATE.md"]
keywords: [khao-sat-ab, pre-push, canary, pham-vi]
---
## Status (newest first)
- 2026-12-05 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | DEC-0058 B4 xếp tối ưu hook (khảo sát A/B) vào đợt sau. | DEC-0058 |
| A2 | TK-0047 R2 merge ở #168; DEC-0058 B1 ghi DONE. #166 đóng không merge; hồ sơ TK-0047 R1 BLOCKED merge qua #167. | `gh pr view` |
| A3 | Hook tại `git:50323727de94caf552e4183543b48aa36c22e5cf` và tại `git:95ce01f8f16fe59b9628d7c38086f0cc0074849f` cùng `sha256:e5e2daf81230e5ac5a5c1f62bb05afb7a2f44defddf035cbe4f90f8efdb7d996`; `git diff --quiet` mã 0. | Lệnh trên main |
| A4 | Hook đã nghiệm thu ở TK-0070 R1 (#149), hồ sơ `02_work/runs/TK-0070_R1_DONE.md`. | main |
| A5 | Head của #171, `git:96f1fc1b6479e3c4581823c1debc461c986ad724`, cùng tree với ref ở A3; `verify` (Windows), CodeQL và Analyze đều pass. | https://github.com/Babyhungry1310/Test-Hardness-V1.0.0/actions/runs/47509510421 |
| A6 | Bản sinh lệnh probe dùng khi khảo sát là `tao_lenh.py` bản 2 của gói tư vấn DỪNG 3 (probe chạy nền), `sha256:4f39b9105e1677d9e45015e771d74cf4c943bd1849296d82158dc18811712aca`. | Gói tư vấn, ngoài repo |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): cho phép riêng khảo sát ngay; triển khai vẫn để đợt sau.
- B: giữ nguyên DEC-0058 B4, hoãn cả khảo sát.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Sửa phạm vi DEC-0058 B4: khảo sát A/B hook `pre-push` theo kế hoạch bản 2.2 (`PHAT_HANH.sha256` = `sha256:99a02c395844d35bbb874432d481b552a285782d52837652f01c0053945fcec9`) được làm trong đợt này, gồm kiểm định tĩnh `ab/build_fixture.py`, probe, đo và đối chiếu. Triển khai tối ưu vẫn để đợt sau. Probe C5-A chạy trên máy Windows của phiên, do WORKER thực hiện theo `tro_giup` của gói tư vấn DỪNG 2 (digest ghi trong `TIEN_DO.md`). `PROBE_ALLOW.md` chỉ ghi quyết định của A; dữ liệu thô có số giây được xóa sau khi lập. Hai lượt W1, W2 chạy nối tiếp trên cùng một máy, trên hai clone riêng; phiếu đối chiếu ghi rõ 'một máy'. | OWNER chốt 2026-12-05 |
| B2 | Khảo sát chạy song song, không chặn và không chiếm ưu tiên của TK-0048. | OWNER chốt 2026-12-05 |
| B3 | DEC này không giao thẻ triển khai, không chọn cycle cho thẻ đó, không cho sửa hook, profile quét, allowlist hay `harness/`, không bật O3.4. Kết quả khảo sát để ngoài repo; không đưa `build_fixture.py` vào repo. | OWNER chốt 2026-12-05 |
| B4 | Với điều kiện G-A2: ghi nhận #167 thay #166 trong bảng PR của pha. | OWNER chốt 2026-12-05 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Kiểm định G-A1 và P3 chỉ bắt đầu sau khi DEC này merge và các cổng liên quan đã chốt.
- Ref đo giữ `git:50323727de94caf552e4183543b48aa36c22e5cf` sau khi DEC này merge, miễn là `tools/hooks/pre-push` và dòng `detect-secrets` trong `tools/requirements.txt` trên main không đổi so với ref; nếu đổi, dừng khảo sát và chốt lại G-A2, G-A3.
- Nếu có ứng viên đạt, OWNER quyết cycle và DEC triển khai riêng; DEC đó ghi việc chấp nhận bằng chứng thời gian từ một máy.
<!-- END: CONSEQUENCES -->

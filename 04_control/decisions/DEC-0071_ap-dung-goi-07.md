---
schema: 1
id: DEC-0071
date: "2026-12-08"
title: "Nhập ap_dung_goi 0.7 vào tools/ (TK-0083) và chấp nhận kết quả Phiếu 2/3"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: DEC-0070
supersedes: ""
cancels: []
waives: []
affects:
  - TK-0083
  - tools/ap_dung_goi.py
  - 04_control/STATE.md
  - 03_output/CYC-08/checks/THU_AP_DUNG_GOI_07.txt
keywords: [ap-dung-goi, 0.7, tools, nhap, phieu-2, phieu-3]
---
## Status (newest first)
- 2026-12-08 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | `GOI_AP_DUNG_GOI_0_7` 0.7: `ap_dung_goi.py` sha256 `2ee054b511d5475c708078087b58c2d592bbf0163cb6dcf5f10a748cd162c4e4`; gói `GOI_AP_DUNG_GOI_0_7.zip` `8d72d6a7524d45a292518a3083282c87587b5e52bd2ea10a0a682d97a7176bd3`; `MANIFEST.sha256` 2137 bytes. | gói 0.7 |
| A2 | Phiếu 2: `sua_ky_vong_0_7.py` `2a5813f6454bd695...`; `chay_ca.py` `c5b6c786e52aac9ff4...`; `kiem_ro_ri.py` `01eac1243d367660...`; diff 2 tệp, 4 hunks; manifest 14 dòng; `SUA_KY_VONG_0_7 DAT`. | `SUA_KY_VONG_0_7.diff`, `BAO_CAO_T_AP_WIN_0_7.md` |
| A3 | Phiếu 3: 26/26 KHOP; `TONG_HOP ca=26/26 khop=26 lech=0 H1=DAT H4=DAT`; WARN G3 `K2`; `KIEM_RO_RI DAT tep=8 hit=0`; `git status` rỗng. | `run_0_7/out/BAO_CAO_D2_D3.md`, `BAO_CAO_T_AP_WIN_0_7.md` |
| A4 | Lệch: worktree có nhiều worktree cũ + `gate_t_*`/`integrate-check` trong Temp (không phải leak; `kiem_ro_ri hit=0`); `T_AP_chay.md` dòng 40 ghi hash 0.6 vs 0.7 (lỗi phiếu); `sua_ky_vong_0_7.py` không có trong `GOI_0_7` (packaging). | `BAO_CAO_T_AP_WIN_0_7.md` |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- E1 (chọn): nhập `tools/ap_dung_goi.py` 0.7, tạo TK-0083 + DEC-0071 + cập nhật STATE, mở PR ready; OWNER merge.
- E2: giữ 0.7 trong package, chưa vào repo; chờ review dài hơn.
- E3: nhập 0.6; không phù hợp 0.7 (CONG_CU/các ca G3/DC).
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Nhập `tools/ap_dung_goi.py` 0.7 (hash `2ee054b5...`); không sửa logic; không nâng `VERSION`. | OWNER chốt 2026-12-08 |
| B2 | Phiếu 2/3 DAT: 26/26 KHOP, `lech=0`, H1/H4 DAT, WARN G3 K2, `KIEM_RO_RI hit=0`; các lệch A4 không phải blocker. | OWNER chốt 2026-12-08 |
| B3 | Mở PR `lead/thu-ap-dung-goi-07` (base `main` `d0e9955`), ready; OWNER merge. | LEAD |
| B4 | Worktree cũ/`gate_t_*` và `T_AP_chay.md` line 40: ghi nhận, không chặn; nếu OWNER muốn dọn, lệnh riêng. | LEAD |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- `tools/ap_dung_goi.py` 0.7 có trong `tools/`; `CONG_CU` 0.7 `2ee054b5...` dùng cho `chay_ca.py`.
- Phiếu 2/3 đã sẵn sàng; PR ready; OWNER merge. Sau merge: cập nhật `02_work/cycles/CYC-08.md`, `04_control/STATE.md` (nếu chưa), đóng PR.
<!-- END: CONSEQUENCES -->
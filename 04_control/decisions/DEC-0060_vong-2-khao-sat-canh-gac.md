---
schema: 1
id: DEC-0060
date: "2026-12-06"
title: "Mở vòng 2 khảo sát A/B hook pre-push bằng gói 2.3 có canh gác"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0059#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0059, RSK-0007, "04_control/STATE.md"]
keywords: [khao-sat-ab, pre-push, canh-gac, vong-2]
---
## Status (newest first)
- 2026-12-06 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | DEC-0059 B1 ghim khảo sát vào kế hoạch bản 2.2. | DEC-0059 |
| A2 | Vòng 1 có hai lượt W1 (`w1`, `w1_r2`), đều dừng ở bước 5/7 (ca an toàn lượt 2/2): lượt đầu treo, lượt chạy lại bị ngắt. Không lượt nào tạo `bench.jsonl`, nên chưa có số đo thời gian của W1. W2 chưa chạy. | Phiếu R-E, ngoài repo |
| A3 | Chẩn đoán trên máy Windows của phiên: lời gọi có timeout 3 giây qua `sh -c "exec python ..."` chỉ trả về sau 20,1 giây (biến thể V2). V1, V3 không hợp lệ vì bản Git này không có `sleep.exe`. 600 lần gọi thử không có lần kẹt. Vì sao `sh` kẹt lúc đầu vẫn là giả thuyết. | Phiếu R-E `sha256:b3d3dcd8f3519f7412f059ffc368d6a32c2f34d17727b562b31483ae4a937ea0`, ngoài repo |
| A4 | Gói chạy 2.3 `sha256:1333c05cdb4c40b76d08462acc7754f7e276fe915ed260b650faba50f3d32bdb`; `ab/MANIFEST.sha256` `sha256:0140641c2166c8876fe0a48854f5c5e92b2d8ec321a3170c3b3c7b0b50e07df2`. So với 2.2: thêm `canh_gac.py`, đổi `ab_scan.py`, `run_cases.py`, `run_all.py`, `report.py`; `build_fixture.py` giữ nguyên `sha256:26b74a5df1b352d549556ea7a984628941054b4fc5dc46252cf92afe08f00682`. Kết quả chạy thử Linux do bên tư vấn báo, phiên này không kiểm lại. | Gói tư vấn DỪNG 6, `MANIFEST.sha256` = `sha256:cb4373d88f4792844e67fba0bb6362f4cd85a6e9f5f892d2ad11e1adf0dcf953`; phụ lục `PHU_LUC_2_3.md` `sha256:e08e12f02ca8f64930e2ae574a1729c18cdafdf3a88cd1f0cb90013e141a01b2`; ngoài repo |
| A5 | Mã dùng trong DEC này. Canh gác: giới hạn thời gian cho tiến trình con của khung khảo sát, hết hạn thì ngắt cây tiến trình, ghi `treo.jsonl`. R-V23: phiếu REVIEWER đối chiếu diff 2.2 sang 2.3. T23: phép thử canh gác trên Windows. `v23_w1`, `v23_w2`: lượt đo của vòng 2. G-A1, G-A5, G-A6, G8: cổng của kế hoạch và các gói tư vấn. `TIEN_DO.md`: nhật ký phiên, bản chốt `sha256:6bc28be9e55d8bb7e2a0da78292db45307c2a94492848550e2fb7855fe8f265b`. | Ngoài repo |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): mở vòng 2 bằng gói 2.3 có canh gác, giữ thiết kế đo.
- B: chạy lại bằng gói 2.2; vượt giới hạn một lần chạy lại và lỗi treo có thể lặp lại.
- C: đóng khảo sát ở CHƯA KẾT LUẬN.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Sửa DEC-0059 B1: vòng 2 dùng gói chạy 2.3 ở A4, theo kế hoạch bản 2.2 cùng phụ lục 2.3. `ab/MANIFEST.sha256` mới được chấp nhận; `build_fixture.py` không đổi byte nên G-A1 giữ. Vòng 1 (`w1`, `w1_r2`) là CHƯA KẾT LUẬN: giữ nguyên đầu ra ngoài repo, không dùng số liệu. Quy định giữ đầu ra và ghi digest `SHA256SUMS.txt` của DEC-0059 B1 áp cho các lượt vòng 2. | OWNER chốt 2026-12-06 |
| B2 | Giữ nguyên ref, hook, baseline A, tập quyết định `push_p90`, `--runs 10 --workers 4`, ngưỡng, bốn phương án A, B, B′, D, quy tắc lượt hợp lệ và probe C5-A. | OWNER chốt 2026-12-06 |
| B3 | Canh gác: mỗi ca an toàn và ca kiểm shim 600 giây; mỗi lượt bench `300 + 15 × số blob × số phương án` giây; thử lại đúng một lần. `treo.jsonl` có dòng `ngat` là ghi nhận. Có dòng `bo` thì dừng, chờ OWNER: ca bị bỏ là THIEU và lượt không đạt G-A6; lượt bench bị bỏ làm còn dưới 9 lượt ấm thì lượt không đạt. | OWNER chốt 2026-12-06 |
| B4 | OWNER tự khởi động mỗi lượt từ cửa sổ cmd riêng; trần 180 phút mỗi lượt, quá trần thì dừng và báo, không ngắt. Mỗi vai (W1, W2) được chạy lại tối đa một lần, chỉ khi OWNER nêu tên tag. | OWNER chốt 2026-12-06 |
| B5 | Trước `v23_w1`: DEC này đã merge, R-V23 PASS, T23 đúng kỳ vọng trên Windows, G-A5, G-A6 và G8 được làm lại. | OWNER chốt 2026-12-06 |
| B6 | Rủi ro hook thật có thể không trả về trên Windows ghi ở RSK-0007, xử lý bằng việc riêng. Khảo sát không sửa hook, profile quét, allowlist hay `harness/`, không bật O3.4. | OWNER chốt 2026-12-06 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Các điều khoản khác của DEC-0059, gồm điều kiện giữ ref đo và việc chưa giao thẻ triển khai, vẫn áp.
- Vòng 2 bắt đầu lại từ lượt W1; không ghép số liệu của vòng 1.
- Bản sửa hook cho RSK-0007 cần thẻ đã merge và lệnh của OWNER.
<!-- END: CONSEQUENCES -->

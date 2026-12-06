---
schema: 1
id: DEC-0062
date: "2026-12-06"
title: "TK-0075: hook pre-push trả về trong hạn tổng khi lệnh con quá hạn (RSK-0007)"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0061#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [TK-0075, RSK-0007, DEC-0051, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md"]
keywords: [pre-push, timeout, windows, job-object, rsk-0007]
---
## Status (newest first)
- 2026-12-06 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Mã dùng trong DEC này. RSK-0007: rủi ro hook không trả về trên Windows. TK-0075: thẻ sửa hook. Phương án A: đường quét của hook hiện tại trong gói khảo sát. `v23_w1_r2`: lượt đo vai W1 chạy lại của vòng 2. Fixture: repo và các tập blob giả dùng cho 16 ca an toàn. `DAT`, `GIOI_HAN_A`: kết luận từng ca của gói. CI A′: bước kiểm secret chạy hook lấy từ base. R-E, E2: phiếu chẩn đoán và phép thử cơ chế chờ. O3.4: việc bật hook trên máy, mở từ DEC-0051. | Gói khảo sát, ngoài repo |
| A2 | RSK-0007 OPEN; DEC-0061 B5 đặt điều kiện đóng, hạn tổng do thẻ định. | RSK-0007, DEC-0061 |
| A3 | E2: `subprocess.run` có timeout qua `sh -c "exec ..."` trên máy Windows của phiên chỉ trả về khi tiến trình cháu kết thúc. | Phiếu R-E `sha256:b3d3dcd8f3519f7412f059ffc368d6a32c2f34d17727b562b31483ae4a937ea0`, ngoài repo |
| A4 | Hook trên main `sha256:e5e2daf81230e5ac5a5c1f62bb05afb7a2f44defddf035cbe4f90f8efdb7d996`; năm lời gọi lệnh con đặt hạn 120 giây riêng lẻ. | `tools/hooks/pre-push` |
| A5 | CI A′ chạy hook lấy từ base, nên hook mới chỉ áp cho PR sau khi TK-0075 merge. | `tools/ci/run_checks.py` |
| A6 | Gói khảo sát 2.3 `sha256:1333c05cdb4c40b76d08462acc7754f7e276fe915ed260b650faba50f3d32bdb`. Kết quả 16 ca đã lưu của lượt `v23_w1_r2`, `cases_r1.jsonl` `sha256:72a5785572a5441e192ab20e8b5a588efc74addbd47fc98afff4b1e22778d086`; danh sách OID của fixture `sha256:f490070ab9d0a4da5b03e8964914a70cd59e164fb42b7d9cb5f8294f510a02b5`. | Ngoài repo |
| A7 | Tư vấn xem trước thẻ `sha256:2f9c88b0bc989eb7671349b36b00e2547d5c7fbdc14a5d2848884ddcaafa74a7`; bản thẻ được OWNER chốt `sha256:8dbff989659e9b497317f3face11bca2493890c6abcc522d6eacf10496b9c4a0`; nhật ký phiên bản chốt `sha256:2020110f482dc27e8705ebcae1801269258a1eaba34d99046dea56e11c1bf26e`. Phần hành vi trên Windows của bản sửa chưa chạy thử. | Ngoài repo |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): sửa cách chạy và ngắt lệnh con trong hook, hạn tổng 150 giây, test có tiến trình cháu tách rời.
- B: bỏ `sh -c exec`, gọi scanner trực tiếp. Không chọn: đổi đường gọi scanner, trái phạm vi giữ nguyên dòng lệnh scanner.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Mở TK-0075 theo thẻ trong SRC-0003. Hạn tổng 150 giây (120 + 30), tính từ lúc lệnh con quá hạn bắt đầu đến lúc hook thoát. | OWNER chốt 2026-12-06 |
| B2 | Đối chứng: REVIEWER chạy 3 test mới trên một worktree head có `tools/hooks/pre-push` thay bằng blob base; test 1 phải FAIL vì quá thời gian, test 2 phải FAIL vì còn tiến trình không giữ pipe; ghi lý do FAIL. | OWNER chốt 2026-12-06 |
| B3 | Tiêu chí (3) của RSK-0007 hiểu là: 16 ca của gói 2.3 (sha256 ghi trong phiếu), chỉ phương án A, trên hook head, không chạy hook base, không dùng số đo thời gian. Fixture là bản sao mới trong thư mục tạm, chép từ thư mục `fx` của lượt `v23_w1_r2`; không chạy trên thư mục gốc; trước khi chạy ghi digest từng file `set_*.txt` và đối chiếu danh sách OID `sha256:f490070ab9d0a4da5b03e8964914a70cd59e164fb42b7d9cb5f8294f510a02b5`. Mỗi ca: `decision` khớp `expect` (ca `truncate` chấp nhận `GIOI_HAN_A`); và `decision`, `failures` (oid, phase, group), `findings_key` khớp cột A cùng số ca trong `cases_r1.jsonl` của lượt `v23_w1_r2`, `sha256:72a5785572a5441e192ab20e8b5a588efc74addbd47fc98afff4b1e22778d086`, đủ 16 ca. So bằng script ngoài gói; lệch ở bất kỳ trường nào là chưa đạt và ghi lại; không suy ra đạt từ riêng cột mong đợi; phiếu chỉ ghi trùng hay lệch theo ca, không in giá trị finding. Ca treo hoặc lần chạy dừng giữa chừng: chưa đạt; chạy lại toàn bộ tối đa 1 lần trên một bản sao fixture mới, ghi cả hai. Được phép chạy gói này ngoài repo cho riêng mục đích này; không sửa script gói (DEC-0061 B7 vẫn áp); không sửa hay xóa đầu ra cũ. | OWNER chốt 2026-12-06 |
| B4 | Đóng RSK-0007 sau khi TK-0075 merge, B2, B3 đạt và job Verify xanh, bằng một dòng Status mới trong RSK-0007 qua PR `lead/`. | OWNER chốt 2026-12-06 |
| B5 | O3.4 (DEC-0051) thêm điều kiện: chỉ bật sau khi RSK-0007 đóng. O3.4 vẫn tắt. | OWNER chốt 2026-12-06 |
| B6 | Bản sửa không chữa nguyên nhân khởi phát của treo (chưa chứng minh); lần treo vẫn chặn push, nhưng chặn trong hạn. | Ghi nhận |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Sau merge, CI A′ của mọi PR chạy hook mới; gán job lỗi không được làm đỏ CI.
- `max_loops: 3`. Nâng thêm phải qua PR `lead/`.
<!-- END: CONSEQUENCES -->

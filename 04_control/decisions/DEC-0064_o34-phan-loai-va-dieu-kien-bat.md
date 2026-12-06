---
schema: 1
id: DEC-0064
date: "2026-12-06"
title: "Ghi nhận phân loại finding O3.4 chạy lại trên Windows và điều kiện bật; O3.4 vẫn tắt"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0055#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0051, DEC-0053, DEC-0054, DEC-0055, DEC-0062, "04_control/STATE.md"]
keywords: [o3.4, pre-push, classification, windows, group-p, evidence-files]
---
## Status (newest first)
- 2026-12-06 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Mã dùng trong DEC này. O3.4: việc bật `core.hooksPath tools/hooks` trên máy (DEC-0051). Finding: kết quả `Hex High Entropy String` của detect-secrets cho blob BLOCK. Lớp X: mọi finding của blob đối chiếu được (OID repo, SHA-256 blob LF/CRLF, tiền tố đã biết). TX: X, là dữ liệu test cố định. P: blob còn ít nhất một finding `cho_xac_minh`. B9: phiếu kiểm máy của DEC-0058. | DEC-0051, DEC-0054, DEC-0055, DEC-0058 |
| A2 | Điều kiện bật O3.4 (DEC-0055 mục 5, DEC-0062 B5): phân loại xong các finding còn lại; giải quyết finding chưa rõ hoặc có rủi ro; scanner qua Git `sh` trên từng máy (B9); lệnh bật riêng của OWNER; RSK-0007 đóng (đạt, #177). | DEC-0055, DEC-0062 |
| A3 | Chạy lại phân loại trên Windows (Windows 11 Pro build 26300, Git 2.55.0.windows.5, Python 3.12.10, detect-secrets 1.5.0) tại rev `git:234eaae37ae4c5fd3233eace96ae3024553b6aab`, hook `git:f278c17722ffd81cd4ad071d6655f5355719e49c` `sha256:53631ba7d81a06559ff2af9d4386fc09f2b1d8b26e961033ba37ed1fde0bf2ca`: 708 đường dẫn, 674 blob; ALLOW 641, BLOCK 33, `other` 0; 164 finding Hex. Tập BLOCK `sha256:658cb0c3d0116192fe84e810252490c767410e7e5444a642ddc1ba8b5b89184f`, bằng đúng tập của bản v2 chạy trên Linux ở rev `git:91eb7736a9b9d44c603812d7a0c84c3088f498e4` (vào 0, rời 0, lệch từng blob 0). Chỉ đổi số luồng 8 xuống 4. | `phan_loai_o34_win.json` `sha256:04434dad7e6e6cf4038f1dc434bd952779c55bc522a626197a60ec5b11af0a90`, báo cáo `sha256:77abaa564c9293f9d1a46d34d06bc5108d7bffd619b2d0b74e75c075ebf7b67b`, ngoài repo |
| A4 | Lớp theo blob: X 19, TX 1, P 13. Nhóm P có 23 finding cần xác minh nguồn. | Bảng A7 |
| A5 | Xác minh nhóm P (chỉ đọc, không mạng): chỉ mục 7060 digest từ 9 gốc cục bộ và 1220 blob của clone (mọi ref); 4 tệp lớn hơn 200 MB bỏ qua. Kết quả: 4 finding có nguồn cục bộ (SHA-256 khớp tệp ngoài repo); 12 digest có nhãn kiểu `sha256` mà tệp nguồn không còn; 7 OID 40 hex (trong đầu ra pytest của TK-0025 và JSON cổng của TK-0040, không có trong clone). Không mục nào có nhãn gợi ý token, key, secret hay password. LEAD đã đọc ngữ cảnh công khai của hai mục không nhãn: một phần tử của mảng `merged` và một giá trị trong dòng `At index 1 diff` của pytest, đều là OID của repo tạm của test. | `xac_minh_P.json` `sha256:dffeba08ea06d0a52e883be707cacd41c5437f4b0e07ca5702543e5721ae4e02`, `XAC_MINH_P.md` `sha256:174a3d204e8f3160f23ab9a0f9f943f0b2eaa710516fda7cbe1e2e77862ceedc`, script `sha256:1df748b490e064d655b067d939c655d6b84809e2ca8bda6fc739c0818024a762`, ngoài repo |
| A6 | Phiếu máy B9 mới có một máy (Windows, nêu ở A3), kèm `pytest tools/tests/test_hooks_secret.py` 10 passed trong worktree sạch. Chưa có máy tác tử khác; chưa chạy Linux ở rev hiện tại. | Báo cáo A3 |
| A7 | Danh sách 33 blob BLOCK (lớp, blob, đường dẫn, số finding) ở bảng A7 ngay dưới bảng này. | `phan_loai_o34_win.json` |
| A8 | CI A′ (`tools/ci/run_checks.py`, hook lấy từ base) đã chặn trên PR trường hợp sửa một trong 33 tệp (blob mới vẫn chứa chuỗi hex). Bật O3.4 chỉ đưa việc chặn đó xuống máy cục bộ, không thêm trường hợp chặn mới. | `tools/ci/run_checks.py`; chưa thử trên PR thật |
| A9 | Khuyến nghị chốt C1 (DEC-0036) trước khi bật O3.4: LEAD đề xuất như điều kiện bổ sung, chưa nằm trong DEC-0055 mục 5 hay DEC-0062 B5; OWNER quyết. | LEAD đề xuất |

Bảng A7:

| Lớp | Blob | Đường dẫn | Finding |
| --- | --- | --- | --- |
| X | `git:f3def415c752148216f9d13211d877bbf9494267` | 03_output/CYC-01/checks/CYC-01_lead_validation.json | 1 |
| X | `git:68411def0712e25c2d0485b51440f6f13ccebeef` | 03_output/CYC-01/checks/CYC-01_test_collection_evidence.json | 1 |
| X | `git:1a62c49daba8fa0de81b428d2715bcb9a5d8cd69` | 03_output/CYC-01/checks/TK-0001_R2_execution.json | 3 |
| X | `git:068d398bb7908af3e7269160cba49693517631de` | 03_output/CYC-01/checks/TK-0002_R1_execution.json | 4 |
| X | `git:bceb609c68f3bc216e95be1797279385263fe450` | 03_output/CYC-01/checks/TK-0004_R1_execution.json | 5 |
| X | `git:efe6a5605dc4ab9b94ae45883ef57a80241f0121` | 03_output/CYC-07/checks/TK-0026_R1_commands.txt | 2 |
| X | `git:474316dc3ed0008ca86d183f14d7ef3daa9cc2d0` | 03_output/CYC-07/checks/TK-0036_R1_L01_scan_resanitize.json | 5 |
| X | `git:770055cdd77dc9c766074d3ec69c2ebb656c055b` | 03_output/CYC-08/checks/TK-0036_R1_L02_scan.json | 5 |
| X | `git:ac16a22d5b87d42fc024dd3e7437ef99db4af526` | 03_output/CYC-08/checks/TK-0039_R1_L02_verify_scan.txt | 5 |
| X | `git:886b6832cc4472282451767b55d115d3238791e0` | 03_output/CYC-08/checks/TK-0040_R1_L02_gate.json | 2 |
| X | `git:a9c4c59b1791930547eba5353641c5bb5aa93f05` | 03_output/CYC-08/checks/TK-0041_R1_L02_gate.json | 1 |
| X | `git:53430d83a6084165b0f04e9454dc738bb58120b6` | 03_output/CYC-08/checks/TK-0041_R2_L03_gate.json | 2 |
| X | `git:915665205d42f14645feb87175943f97bf353b2e` | 03_output/CYC-08/checks/TK-0041_R3_G5_occurrence_inventory.json | 6 |
| X | `git:bc1d46fdb8fc371d3481cba97d897d05958339d0` | 03_output/CYC-08/checks/TK-0041_R4_G5_delta.json | 8 |
| X | `git:7bbdab4dee77fc587a28acf3a419e7692aa3202c` | 03_output/CYC-08/checks/TK-0044_R1_L03_main.txt | 1 |
| X | `git:271150b2b65f5995e3601a688407c6b8458353d5` | 03_output/CYC-08/checks/TK-0064_R1_scan.json | 4 |
| X | `git:4015ac409fb2a496100b2b557fdb8549feb81182` | 03_output/CYC-08/checks/TK-0065_R1_L01_verify.txt | 1 |
| X | `git:ca70f8429e38a418ad69366ed3d91c3f76057881` | 03_output/CYC-08/checks/TK-0066_R1_gate_v5.json | 2 |
| X | `git:d4f85267a2db6f7d26c063bee43e24d06f11f64f` | 03_output/CYC-08/checks/TK-0071_R1_scan.txt | 2 |
| TX | `git:298556652e514c77fd91ab77c899484d9117ffda` | tools/tests/data/freeze_manifest.json | 50 |
| P | `git:e99c399cbbf1a6475917863912498531ee464e94` | 03_output/CYC-01/checks/TK-0001_R1_gemini.json | 3 |
| P | `git:d4db9d5afc269d61f44b1d1add56a02f66362f50` | 03_output/CYC-03/checks/TK-0018_R1_L02_summary.json | 3 |
| P | `git:0e9fc17c51319f48c26850e558be8684daf1722b` | 03_output/CYC-03/checks/TK-0018_R1_summary.json | 6 |
| P | `git:8e953421241ffa7a58b7cdd1ba6345957848ab54` | 03_output/CYC-03/checks/TK-0027_R1_review.json | 8 |
| P | `git:c3012cd9017373b568b6a4d6f2dced317337babc` | 03_output/CYC-07/checks/TK-0025_R1_L01_verify.txt | 4 |
| P | `git:f12d94d427470537e64012fb3e7320a39f1d075e` | 03_output/CYC-07/checks/TK-0025_R1_L02_verify.txt | 2 |
| P | `git:dd38f1d5385df40dc4d08707ca33ab6d8046ed67` | 03_output/CYC-07/checks/TK-0036_R1_L01_scan.json | 5 |
| P | `git:87d7d55eb37819acf7a4bb3ec8b3ff495a377ff3` | 03_output/CYC-08/checks/TK-0040_R1_L01_gate.json | 2 |
| P | `git:f06c6432548d5777079fb4600371c3a3f953c812` | 03_output/CYC-08/checks/TK-0040_R1_preflight.json | 3 |
| P | `git:d283b9b408ffbf0396e3445db02274b227108d32` | 03_output/CYC-08/checks/TK-0041_R1_G5_base_head.json | 10 |
| P | `git:5f88cbff9d9874cb95552959e820856396424b00` | 03_output/CYC-08/checks/TK-0041_R1_scan.json | 1 |
| P | `git:2b7f0d68adabbdce0d7e45bbbfef0028da6dfd3b` | 03_output/CYC-08/checks/TK-0069_R1_gate_086a818.txt | 1 |
| P | `git:f380bd795662d6198f046a0226f94866f8abe65f` | 03_output/CYC-08/checks/TK-0070_R1_audit_summary.txt | 6 |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): ghi nhận kết quả phân loại, đề xuất cách xử lý nhóm P và quy tắc sửa 33 tệp, nêu rõ các điều kiện còn lại; O3.4 vẫn tắt.
- B: bật O3.4 ngay trong DEC này. Không chọn: B9 mới có một máy, chưa có lệnh bật của OWNER.
- C: buộc xác minh nguồn của từng mục nhóm P (kể cả tra GitHub) trước khi ghi nhận. Không chọn: tra GitHub là gửi chuỗi ra dịch vụ ngoài; nhãn của các mục đều rõ ràng và không gợi ý khóa.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Ghi nhận kết quả A3 và A4: tập BLOCK trên Windows với hook TK-0075 bằng tập đã phân loại ở bản v2; không blob nào vào hoặc rời tập. | Ghi nhận |
| B2 | Lớp X (19 blob) và TX (1 blob): dương tính giả đã xác minh, giữ nguyên theo DEC-0054 mục 3. | LEAD đề xuất; OWNER chốt khi merge PR này |
| B3 | Nhóm P (13 blob, 23 finding) chấp nhận theo từng mục ở bảng B7 với đánh giá: 4 digest có nguồn truy được ngoài repo; 12 digest có nhãn kiểu `sha256` không truy được nguồn (tệp nguồn không còn); 7 OID repo tạm hoặc head cũ, đánh giá theo ngữ cảnh. Không tra GitHub. Mỗi mục có OID blob, đường dẫn, dòng, nhãn và đánh giá ở B7. Mục mới có nhãn gợi ý token, key, secret hay không khớp khuôn digest hex 64 hoặc OID hex 40 thì không được chấp nhận theo lô mà phải xác minh riêng. | LEAD đề xuất; OWNER chốt khi merge PR này |
| B4 | Quy tắc sửa 33 tệp ở A7: 33 tệp ở A7 không được sửa. Nếu buộc phải sửa bất kỳ tệp nào trong 33 (kể cả `tools/tests/data/freeze_manifest.json`, lớp TX) thì chỉ theo DEC-0053 và cần DEC hoặc lệnh OWNER (thay giá trị bằng giá trị entropy thấp), không dùng allowlist, không dùng `--no-verify`. Tệp bằng chứng mới theo DEC-0054 (`sha256:` và `git:`, quét `--file` không có finding). | LEAD đề xuất; OWNER chốt khi merge PR này |
| B5 | O3.4 vẫn tắt. DEC này không là lệnh bật. Điều kiện còn lại: (a) phiếu B9 của từng máy tác tử còn lại và, nếu OWNER yêu cầu, chạy Linux ở rev hiện tại; (b) lệnh bật riêng của OWNER; (c) khuyến nghị chốt C1 (DEC-0036) trước khi bật (xem A9). Điều kiện giải quyết finding chưa rõ ở A2 được coi là đạt qua B3 khi PR này merge. | OWNER quyết |
| B6 | Ngoại lệ luật một PR mở: PR này mở khi PR Run TK-0067 (nhánh `task/`) còn mở, theo yêu cầu của OWNER trong phiên 2026-12-06; chỉ áp cho hai PR này; merge sau PR Run TK-0067. PR `lead/` khác (đưa thẻ TK-0048 và TK-0077) chờ; PR đó dùng DEC-0065 và phải lấy lại STATE mục 3 sau khi PR này merge. | OWNER chốt 2026-12-06 |
| B7 | Bảng 23 mục nhóm P (STT, blob, đường dẫn, dòng, nhãn đứng trước đã che, đánh giá) ở bảng B7 ngay dưới bảng này. B7 chỉ liệt kê finding `cho_xac_minh`; các finding còn lại của cùng blob đã đối chiếu được. | Ghi nhận; đánh giá theo B3 |

Bảng B7:

| STT | Blob | Đường dẫn | Dòng | Nhãn | Đánh giá |
| --- | --- | --- | --- | --- | --- |
| 1 | `git:0e9fc17c51319f48c26850e558be8684daf1722b` | 03_output/CYC-03/checks/TK-0018_R1_summary.json | 23 | sha256 | digest_nguon_khong_truy_duoc |
| 2 | `git:0e9fc17c51319f48c26850e558be8684daf1722b` | 03_output/CYC-03/checks/TK-0018_R1_summary.json | 111 | prior_run_sha256 | digest_nguon_khong_truy_duoc |
| 3 | `git:0e9fc17c51319f48c26850e558be8684daf1722b` | 03_output/CYC-03/checks/TK-0018_R1_summary.json | 112 | prior_summary_sha256 | digest_nguon_khong_truy_duoc |
| 4 | `git:2b7f0d68adabbdce0d7e45bbbfef0028da6dfd3b` | 03_output/CYC-08/checks/TK-0069_R1_gate_086a818.txt | 6 | Nguon JSON SHA256 | digest_nguon_khong_truy_duoc |
| 5 | `git:5f88cbff9d9874cb95552959e820856396424b00` | 03_output/CYC-08/checks/TK-0041_R1_scan.json | 4 | sha256 | digest_nguon_khong_truy_duoc |
| 6 | `git:87d7d55eb37819acf7a4bb3ec8b3ff495a377ff3` | 03_output/CYC-08/checks/TK-0040_R1_L01_gate.json | 4 | head | oid_repo_tam_hoac_head_cu |
| 7 | `git:8e953421241ffa7a58b7cdd1ba6345957848ab54` | 03_output/CYC-03/checks/TK-0027_R1_review.json | 73 | run_sha256_before | digest_nguon_khong_truy_duoc |
| 8 | `git:8e953421241ffa7a58b7cdd1ba6345957848ab54` | 03_output/CYC-03/checks/TK-0027_R1_review.json | 75 | review_sha256_before | digest_nguon_khong_truy_duoc |
| 9 | `git:c3012cd9017373b568b6a4d6f2dced317337babc` | 03_output/CYC-07/checks/TK-0025_R1_L01_verify.txt | 51 | one more item (văn bản pytest) | oid_repo_tam_hoac_head_cu |
| 10 | `git:c3012cd9017373b568b6a4d6f2dced317337babc` | 03_output/CYC-07/checks/TK-0025_R1_L01_verify.txt | 95 | base | oid_repo_tam_hoac_head_cu |
| 11 | `git:c3012cd9017373b568b6a4d6f2dced317337babc` | 03_output/CYC-07/checks/TK-0025_R1_L01_verify.txt | 99 | (khong_co_nhan) | oid_repo_tam_hoac_head_cu (ngữ cảnh: phần tử của mảng `merged` trong JSON in ra từ repo tạm của test) |
| 12 | `git:c3012cd9017373b568b6a4d6f2dced317337babc` | 03_output/CYC-07/checks/TK-0025_R1_L01_verify.txt | 103 | tree | oid_repo_tam_hoac_head_cu |
| 13 | `git:d283b9b408ffbf0396e3445db02274b227108d32` | 03_output/CYC-08/checks/TK-0041_R1_G5_base_head.json | 34 | sha256 | digest_nguon_khong_truy_duoc |
| 14 | `git:d4db9d5afc269d61f44b1d1add56a02f66362f50` | 03_output/CYC-03/checks/TK-0018_R1_L02_summary.json | 42 | prior_sha256 | digest_nguon_khong_truy_duoc |
| 15 | `git:dd38f1d5385df40dc4d08707ca33ab6d8046ed67` | 03_output/CYC-07/checks/TK-0036_R1_L01_scan.json | 11 | ruleset scan-core-1 sha256 | digest_nguon_truy_duoc |
| 16 | `git:e99c399cbbf1a6475917863912498531ee464e94` | 03_output/CYC-01/checks/TK-0001_R1_gemini.json | 10 | request_sha256 | digest_nguon_khong_truy_duoc |
| 17 | `git:f06c6432548d5777079fb4600371c3a3f953c812` | 03_output/CYC-08/checks/TK-0040_R1_preflight.json | 7 | f43_usage_gemini.csv | digest_nguon_truy_duoc |
| 18 | `git:f06c6432548d5777079fb4600371c3a3f953c812` | 03_output/CYC-08/checks/TK-0040_R1_preflight.json | 8 | l11_rerun_1A.csv | digest_nguon_truy_duoc |
| 19 | `git:f06c6432548d5777079fb4600371c3a3f953c812` | 03_output/CYC-08/checks/TK-0040_R1_preflight.json | 9 | l11_rerun_1B.csv | digest_nguon_truy_duoc |
| 20 | `git:f12d94d427470537e64012fb3e7320a39f1d075e` | 03_output/CYC-07/checks/TK-0025_R1_L02_verify.txt | 9 | At index diff (văn bản pytest) | oid_repo_tam_hoac_head_cu |
| 21 | `git:f12d94d427470537e64012fb3e7320a39f1d075e` | 03_output/CYC-07/checks/TK-0025_R1_L02_verify.txt | 9 | (khong_co_nhan) | oid_repo_tam_hoac_head_cu (ngữ cảnh: giá trị thứ hai trong dòng so sánh `At index 1 diff` của pytest, repo tạm của test) |
| 22 | `git:f380bd795662d6198f046a0226f94866f8abe65f` | 03_output/CYC-08/checks/TK-0070_R1_audit_summary.txt | 2 | csv_sha256 | digest_nguon_khong_truy_duoc |
| 23 | `git:f380bd795662d6198f046a0226f94866f8abe65f` | 03_output/CYC-08/checks/TK-0070_R1_audit_summary.txt | 3 | csv_sha256 | digest_nguon_khong_truy_duoc |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Không đổi hook, profile, allowlist hay `core.hooksPath`. Không sửa 33 tệp ở A7 ngoài lối DEC-0053 (B4).
- Sau khi merge: điều kiện còn lại của O3.4 là B5 (a), (b), (c). STATE giữ O3.4 là việc đang mở.
- Nếu một blob BLOCK mới xuất hiện hoặc một mục nhóm P đổi nhãn khi chạy lại, mở DEC mới.
<!-- END: CONSEQUENCES -->

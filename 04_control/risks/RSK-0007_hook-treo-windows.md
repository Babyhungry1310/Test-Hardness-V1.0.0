---
schema: 1
id: RSK-0007
opened: 2026-12-06
title: "Hook pre-push trên Windows có thể không trả về khi lệnh con hết hạn"
related: [DEC-0059, DEC-0060]
keywords: [pre-push, windows, timeout, msys, availability]
---
## Status (newest first)
- 2026-12-06 | CLOSED | level: LOW | due: 2026-12-31 | owner: OWNER
- 2026-12-06 | OPEN | level: MEDIUM | due: 2026-12-31 | owner: OWNER | bổ sung hiện tượng và điều kiện đóng theo DEC-0061 B4, B5
- 2026-12-06 | OPEN | level: MEDIUM | due: 2026-12-31 | owner: OWNER
<!-- ANCHOR: IMPACT -->
## Impact
Hook gọi lệnh con có `timeout=120`, trong đó scanner được gọi qua `sh -c "exec ..."`. Trên Windows, khi hết hạn, Python ngắt tiến trình trực tiếp rồi chờ đọc pipe không giới hạn; tiến trình cháu của MSYS còn giữ pipe thì lời gọi chưa trả về. Thao tác đẩy mã khi đó có thể đứng yên. Đây là lỗi tính sẵn sàng, hướng đóng: hook không trả ALLOW. Cơ chế đã tái hiện bằng phép thử riêng ngoài hook; chưa tái hiện trong hook.

Bổ sung theo DEC-0061: hook có thể chờ quá hạn 120 giây không giới hạn khi tiến trình cháu còn giữ pipe. Trong khảo sát của DEC-0059 đến DEC-0061, khung đo gọi hàm quét của hook và gặp treo hoặc quá hạn `detect-secrets` nhiều lần; hai lần cuối quá hạn 120 giây rồi trả về. Chưa quan sát toàn bộ hook đứng vô hạn. Nguyên nhân khởi phát chưa chứng minh.
<!-- END: IMPACT -->
<!-- ANCHOR: RESPONSE -->
## Response
Xử lý bằng việc riêng, ngoài khảo sát của DEC-0059 và DEC-0060; sửa hook cần thẻ đã merge và lệnh của OWNER. Tiêu chí kiểm cho bản sửa: (1) trên Windows, lệnh con giả ngủ quá timeout qua `sh -c exec` thì hook trả BLOCK trong khoảng timeout cộng 30 giây; (2) sau đó không còn tiến trình mồ côi có `detect-secrets` trong dòng lệnh; (3) đường bình thường: 16 ca an toàn cho kết quả giống trước khi sửa; (4) CI có job `windows-latest` chạy ba tiêu chí trên.

Bổ sung theo DEC-0061 B5, điều kiện đóng rủi ro áp cho thẻ sửa hook sau này: sau một lần quá hạn có chủ ý bằng lệnh giả tạo tiến trình cháu giữ pipe, hook trả về trong một hạn tổng, in BLOCKED mã 1, không còn tiến trình mồ côi, thư mục tạm được dọn, lần đẩy mã sau không bị ảnh hưởng. Hạn tổng do thẻ đó định và ghi trong thẻ; điều này thay mức "timeout cộng 30 giây" ở tiêu chí (1) phía trên. Tiêu chí (3) và (4) phía trên vẫn áp. PR ghi nhận DEC-0061 không thêm test vào repo hay CI. Rủi ro giữ trạng thái OPEN.
Đóng theo DEC-0062 B4 (2026-12-06). TK-0075 R1 đã merge ở PR #176 (`git:92bf45b1ac38c2f14d1e3bebbcd62d4649fed898`); hook trên main `git:f278c17722ffd81cd4ad071d6655f5355719e49c`, `sha256:53631ba7d81a06559ff2af9d4386fc09f2b1d8b26e961033ba37ed1fde0bf2ca`. Điều kiện B4: (a) TK-0075 merge: đạt. (b) B2: trên hook base `git:0856733cec2e31610a2f9ce105cc694b695c57c3`, test 1 FAIL vì quá thời gian (61,2 giây so với ngưỡng 20 giây), test 2 FAIL vì còn tiến trình không giữ pipe; bản đối chứng sửa một dòng assert của `short_hook` vì hook base không có `HOOK_TIMEOUT`; chưa xác nhận tiến trình còn sót chính là tiến trình thứ ba. (c) B3: 16 ca, phương án A, hook head, bản sao fixture mới; 16/16 trùng cột A của `cases_r1.jsonl` `sha256:72a5785572a5441e192ab20e8b5a588efc74addbd47fc98afff4b1e22778d086`; kết quả `sha256:93502cccc972ac55b39f4f63dd341806b6b5c11bcc4b552e282d7f86464df5c4` nằm ngoài repo. (d) Verify xanh ở head PR #176 `git:f148a67a98e08e474dc33c155a5950ba7d3675b9`, có hook giống main (cùng blob); workflow Verify chỉ chạy trên pull_request nên main không có lần chạy riêng; cổng v5 đạt. Tiêu chí (1), (2), (4) của rủi ro này được kiểm bằng ba test mới trong `tools/tests/test_hooks_secret.py`; hạn tổng 150 giây của thẻ thay mức timeout cộng 30 giây. Hạn chế: REVIEWER cùng phiên với LEAD; hạn tổng 150 giây chưa kiểm bằng số thật (test dùng 3 giây cộng 5 giây); đường dự phòng và đường ngoài Windows chưa có test; nguyên nhân khởi phát treo chưa chứng minh nên treo vẫn có thể xảy ra, nhưng bị chặn trong hạn (DEC-0062 B6). Rủi ro còn lại đã biết: khe gán job giữa `Popen` và `AssignProcessToJobObject`; `taskkill` dự phòng không với tới tiến trình đã tách, có thể báo WinError 32 thay cho `command timed out`, hook vẫn BLOCK; `KILL_ON_JOB_CLOSE` giết tiến trình nền git để lại; phụ thuộc `process._handle` của CPython; hạn tổng có thể vượt khoảng 0,3 giây. Ghi nhận E20: `validate.py --strict` báo sai dương E20 trên PR #176 vì dòng ràng buộc của thẻ TK-0075 đặt mệnh đề cho phép sửa test cũ chung câu với mệnh đề cấm; OWNER chấp nhận là cảnh báo sai. Quy tắc cho thẻ sau: tách mệnh đề cho phép sửa test cũ và mệnh đề cấm bằng dấu chấm phẩy. O3.4 vẫn tắt; theo DEC-0062 B5 chỉ bật được sau khi rủi ro này đóng, và còn các điều kiện của DEC-0055.
<!-- END: RESPONSE -->

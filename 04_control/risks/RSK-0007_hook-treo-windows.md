---
schema: 1
id: RSK-0007
opened: 2026-12-06
title: "Hook pre-push trên Windows có thể không trả về khi lệnh con hết hạn"
related: [DEC-0059, DEC-0060]
keywords: [pre-push, windows, timeout, msys, availability]
---
## Status (newest first)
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
<!-- END: RESPONSE -->

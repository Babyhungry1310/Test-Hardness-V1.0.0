---
schema: 1
id: RSK-0007
opened: 2026-12-06
title: "Hook pre-push trên Windows có thể không trả về khi lệnh con hết hạn"
related: [DEC-0059, DEC-0060, DEC-0061]
keywords: [pre-push, windows, timeout, msys, availability]
---
## Status (newest first)
- 2026-12-06 | OPEN | level: MEDIUM | due: 2026-12-31 | owner: OWNER
<!-- ANCHOR: IMPACT -->
## Impact
Hook gọi lệnh con có `timeout=120`, trong đó scanner được gọi qua `sh -c "exec ..."`. Trên Windows, khi hết hạn, Python chỉ ngắt tiến trình con trực tiếp rồi chờ đọc pipe không giới hạn; khi tiến trình cháu của MSYS còn giữ pipe, hook có thể chờ quá hạn 120 giây không giới hạn. Thao tác đẩy mã khi đó đứng yên. Đây là lỗi tính sẵn sàng, hướng đóng: hook không trả ALLOW.

Quan sát: cơ chế chờ đã tái hiện bằng phép thử riêng ngoài hook. Trong khảo sát của DEC-0059 đến DEC-0061, khung đo gọi hàm quét của hook và gặp treo hoặc quá hạn `detect-secrets` nhiều lần; hai lần cuối quá hạn 120 giây rồi trả về. Chưa quan sát toàn bộ hook đứng vô hạn. Nguyên nhân khởi phát chưa chứng minh.
<!-- END: IMPACT -->
<!-- ANCHOR: RESPONSE -->
## Response
Xử lý bằng thẻ sửa hook sau này; sửa hook cần thẻ đã merge và lệnh của OWNER. Điều kiện đóng rủi ro, áp cho thẻ đó (DEC-0061 B5): (1) sau một lần quá hạn có chủ ý, dùng lệnh giả tạo tiến trình cháu giữ pipe, trên Windows, hook trả về trong một hạn tổng do thẻ định và ghi trong thẻ, in BLOCKED, mã 1; (2) không còn tiến trình mồ côi; (3) thư mục tạm được dọn; (4) lần đẩy mã sau không bị ảnh hưởng; (5) đường bình thường: 16 ca an toàn cho kết quả giống trước khi sửa; (6) CI có job `windows-latest` chạy các tiêu chí trên. PR ghi nhận DEC-0061 không thêm test vào repo hay CI. Rủi ro giữ trạng thái OPEN.
<!-- END: RESPONSE -->

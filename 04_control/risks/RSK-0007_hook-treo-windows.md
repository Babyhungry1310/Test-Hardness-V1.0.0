---
schema: 1
id: RSK-0007
opened: 2026-12-06
title: "Hook pre-push trên Windows có thể không trả về khi lệnh con hết hạn"
related: [DEC-0059, DEC-0060]
keywords: [pre-push, windows, timeout, msys, availability]
---
## Status (newest first)
- 2026-12-06 | OPEN | level: MEDIUM | due: 2026-12-31 | owner: OWNER
<!-- ANCHOR: IMPACT -->
## Impact
Hook gọi lệnh con có `timeout=120`, trong đó scanner được gọi qua `sh -c "exec ..."`. Trên Windows, khi hết hạn, Python ngắt tiến trình trực tiếp rồi chờ đọc pipe không giới hạn; tiến trình cháu của MSYS còn giữ pipe thì lời gọi chưa trả về. Thao tác đẩy mã khi đó có thể đứng yên. Đây là lỗi tính sẵn sàng, hướng đóng: hook không trả ALLOW. Cơ chế đã tái hiện bằng phép thử riêng ngoài hook; chưa tái hiện trong hook.
<!-- END: IMPACT -->
<!-- ANCHOR: RESPONSE -->
## Response
Xử lý bằng việc riêng, ngoài khảo sát của DEC-0059 và DEC-0060; sửa hook cần thẻ đã merge và lệnh của OWNER. Tiêu chí kiểm cho bản sửa: (1) trên Windows, lệnh con giả ngủ quá timeout qua `sh -c exec` thì hook trả BLOCK trong khoảng timeout cộng 30 giây; (2) sau đó không còn tiến trình mồ côi có `detect-secrets` trong dòng lệnh; (3) đường bình thường: 16 ca an toàn cho kết quả giống trước khi sửa; (4) CI có job `windows-latest` chạy ba tiêu chí trên.
<!-- END: RESPONSE -->

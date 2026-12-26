# RSK-0008: bằng chứng đóng

Ngày 2026-12-26. Đường đóng: bản xuất cấu hình của OWNER, có `bypass_actors`. OWNER tự xuất JSON ba ruleset; một phiên Audit đọc chỉ đọc, LEAD đọc lại cùng ba tệp. Tệp thô không đưa vào repo.

| Ruleset | Mã | Phạm vi, trạng thái | Luật | `bypass_actors` | SHA-256 tệp xuất |
| --- | --- | --- | --- | --- | --- |
| Protect-Main | 30433985 | `refs/heads/main`, active | deletion, non_fast_forward, pull_request, required_status_checks | rỗng | `7370065E8F975633B26C76797E0B88A48CC10C9D29E817B5EA7CC91DE32C3850` |
| Main-Update-Owner-Only | 27876813 | `refs/heads/main`, active | update | một: OWNER, `pull_request` | `002407E96901B084B7FE298698288B26DC40DBEBE59C19C6E8721632ABC15FCC` |
| protect-tags-cycle | 27876910 | mọi thẻ (`~ALL`), active | deletion, non_fast_forward, creation, update | một: OWNER, `always` | `5F935FEBE4A728FF86809F7CFC2E279BDF67DC980C982381C71C96223C38483B` |

Hai ruleset của `main` khớp DEC-0093: chỉ OWNER cập nhật được `main`, qua PR. Không GitHub App nào nằm trong `bypass_actors`.

## Giới hạn

- Bản xuất là cấu hình tại lúc xuất. Nó không chứng minh ai đã merge PR #241, #246, #251, #265, #266; câu 7 của cổng CYC-09 giữ CONDITIONAL.
- Nguồn gốc tệp dựa trên lời OWNER.
- Ruleset thẻ phủ mọi thẻ, rộng hơn `cycle/*`; OWNER chưa xác nhận là chủ ý.
- Chưa làm, không thuộc lần đóng này: xem lại năm PR; kiểm kê hai GitHub App; đọc lịch sử ruleset Main-Update-Owner-Only.

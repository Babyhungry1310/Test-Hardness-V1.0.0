# TK-0090 · K4 bước 1 — kết quả OWNER (bản đã che)

Nguồn: tệp `K4_B4_checks.md` do OWNER điền ngày 2026-12-13. Bản này rút gọn digest và OID, che danh tính git cá nhân, sửa hai chỗ lệch đã biết. Không chứa token, email hay đường dẫn cá nhân.

## Bối cảnh
- `fetched_at` (UTC, theo `manifest.json`): `2026-12-13T08:22:46Z`
- `repo_head` lúc lấy: `git:8915eec`
- Máy: Windows `10.0.26300.0 (build 26300)`; Python `3.14.9`; gh `2.102.0`; Git `2.55.0.windows.5` (theo `manifest.json` và báo cáo audit)
- `k4_tool.py`: `sha256:23af4925…`
- Từ lúc lấy tới khi gửi, có đổi cài đặt GitHub không: `không`

## Digest
| Tệp | Bản gốc OWNER gửi | Bản trong repo |
| --- | --- | --- |
| `TK-0090_K4_github_audit.txt` (gốc `K4_github_audit.txt`) | `sha256:24da0f27…` | giống byte bản gốc |
| `TK-0090_K4_input.json` (gốc `K4_input.json`) | `sha256:d3dfda90…` | `sha256:f24c45a5…` |
| `K4_raw_SHA256.txt` | `sha256:bd9e5b61…` | không đưa vào repo |
| `K4_B4_agent.txt` | `sha256:81020523…` | không đưa vào repo |

Khác biệt duy nhất của `TK-0090_K4_input.json` so với bản gốc: trường `repo_head` đổi từ SHA đủ 40 ký tự sang `git:8915eec`, để qua hook pre-push. Công cụ audit không đọc trường này; `verify` vẫn tái lập 9/9.

## HTTP khi xuất
repo=HTTP 200; branch_main=HTTP 200; protection=HTTP 404; rulesets=HTTP 200 (2 rulesets); user=[ĐỊNH DANH ĐÃ CHE]; collaborators_snapshot=2 phần tử (2 login duy nhất; số hiện tại/live UNKNOWN)

## Audit 9 dòng (nguyên văn phần `results:`)
```text
1 PASS ruleset bắt buộc qua PR
2 PASS ruleset cấm ép đẩy và cấm xóa main
3 FAIL ruleset cho phép bỏ qua luật, kể cả bypass_mode pull_request
4 UNKNOWN cần GET repos/{owner}/{repo}/branches/main/protection, quyền đọc luật nhánh, có thể cần quản trị trường require_code_owner_reviews; cảnh báo: tự duyệt PR cùng tài khoản không khả thi
5 PASS ruleset cycle/* chỉ OWNER được tạo, sửa, xóa; actor_type User trùng owner.id; bypass_mode cho phép tạo, sửa, xóa
6 PASS chỉ squash; merge commit tắt; rebase tắt
7 PASS auto-merge tắt
8 PASS giá trị quan sát tắt; OWNER quyết; không đổi cài đặt
9 PASS đang dùng tài khoản OWNER; trùng CODEOWNERS hữu hiệu; không phân biệt được OWNER với tác tử
```
- Mã thoát `github_audit.py`: `1`
- Audit 4: công cụ báo UNKNOWN; tham số OWNER quan sát: `require_code_owner_review=false`, số duyệt bắt buộc `0`.

## DEC-0081 B4
| # | Điểm kiểm | Kết quả |
| --- | --- | --- |
[REVIEW MASK: WHOLE LINE MASKED: the identity occurs in the command/API target; masking only the token could leave the target identifiable.]
| B4-1b | Biến môi trường token, lần (a) và (b) | `GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN` đều không đặt |
[REVIEW MASK: WHOLE LINE MASKED: the identity occurs in the command/API target; masking only the token could leave the target identifiable.]
| B4-2 | Danh tính git mặc định trên máy OWNER | `user.name`: khác tài khoản tác tử (giá trị đã che); `user.email`: có đặt |
| B4-3 | Token OWNER trong keyring tác tử đọc được, lần (b) | `gh`: không có tài khoản OWNER; GCM: rỗng; `cmdkey` mục github: 2, đều của tác tử. Kết luận: tác tử không thấy token OWNER |

## V3 (đọc ở `repo.json`, công cụ không chấm)
- secret scanning: `enabled`
- push protection: `enabled`

## Collaborators
- `[IDENTITY REDACTED]: admin`, `[IDENTITY REDACTED]: write`

## Lựa chọn công khai
- A: commit cả gói đã che.

## Ghi chú OWNER (tóm tắt)
- `Protect-Main` và `protect-tags-cycle` active; `bypass_actors` = User trùng `owner.id`, `bypass_mode always`.
[REVIEW MASK: WHOLE LINE MASKED: identity-bearing free text and code context may remain identifying after token-only masking.]

## Lỗi bằng chứng đã biết
1. Tệp B4 lần (a) gốc đã mất: tệp gửi lên giống byte với lần (b), tức trạng thái sau đăng xuất. Lần (a) chỉ còn trong Ghi chú OWNER. Không chạy lại.
2. Tệp B4 lần (a) đã bị gửi cho Advisor, trái quy tắc Zone 2 (nội dung không có bí mật). Tệp này không vào repo và không gửi cho AI.
3. Chưa tìm thấy biên bản phản hồi của Solar; chưa xác minh Solar đã chạy B1/B3. Chưa tìm thấy biên bản OWNER tự kiểm phần này.
4. Phiên bản Git: bản OWNER điền ghi `2.56.1.windows.1`, báo cáo audit ghi `2.55.0.windows.5`. Bản này lấy theo `manifest.json`.
5. HTTP 200 là mã trạng thái, không phải số cộng tác viên. Snapshot collaborators.json có 2 phần tử với 2 login duy nhất; số hiện tại/live UNKNOWN.

## Giới hạn
- Chỉ đọc cấu hình; không chứng minh máy chủ từ chối một lượt đẩy thật.
- Kết quả là ảnh chụp ngày 2026-12-13; cài đặt GitHub có thể đã khác. DEC sau K4 cần đối chiếu lại trước khi đổi cài đặt (DEC-0082 B9).

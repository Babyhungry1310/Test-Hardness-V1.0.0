# O-1: bằng chứng quyền merge (DEC-0093, SRC-0010 §7.2)

Ngày 2026-12-24. Kết luận: cấu hình, danh tính và bảng quyền đã đủ; **còn phép kiểm OWNER merge được** (mục 5). Người lập: LEAD (phiên Claude Code trên máy OWNER).

## 1. Bản xuất của OWNER (có `bypass_actors`)

LEAD chép từ ba tệp OWNER xuất và gửi trong phiên; `Protect-Main` là bản sau khi thêm check `verify`.

### Protect-Main
```json
{"id":30433985,"enforcement":"active","conditions":{"ref_name":{"exclude":[],"include":["refs/heads/main"]}},"rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"pull_request","parameters":{"required_approving_review_count":0,"dismiss_stale_reviews_on_push":false,"required_reviewers":[],"require_code_owner_review":false,"require_last_push_approval":false,"required_review_thread_resolution":false,"require_extra_approval_for_unattributed_changes":true,"allowed_merge_methods":["merge","squash","rebase"]}},{"type":"required_status_checks","parameters":{"strict_required_status_checks_policy":false,"do_not_enforce_on_create":false,"required_status_checks":[{"context":"verify","integration_id":15368}]}}],"bypass_actors":[]}
```

### Main-Update-Owner-Only
```json
{"id":27876813,"enforcement":"active","conditions":{"ref_name":{"exclude":[],"include":["refs/heads/main"]}},"rules":[{"type":"update"}],"bypass_actors":[{"actor_id":101156151,"actor_type":"User","bypass_mode":"pull_request"}]}
```

### protect-tags-cycle
```json
{"id":27876910,"enforcement":"active","conditions":{"ref_name":{"exclude":[],"include":["~ALL"]}},"rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"creation"},{"type":"update"}],"bypass_actors":[{"actor_id":101156151,"actor_type":"User","bypass_mode":"always"}]}
```

## 2. GET bằng token tác tử (sau khi thêm `verify`)

- `user`: `conchonomoconmeo-AIAIAI`; quyền: push, triage, pull; `owner.id`: 101156151, `owner.type`: User.
- `Main-Update-Owner-Only`: active; luật update; check —; `current_user_can_bypass`: `never`; `updated_at` 2026-12-24T22:31:54.991+07:00.
- `Protect-Main`: active; luật deletion, non_fast_forward, pull_request, required_status_checks; check verify (app 15368); `current_user_can_bypass`: `never`; `updated_at` 2026-12-24T22:38:54.521+07:00.
- `protect-tags-cycle`: active; luật deletion, non_fast_forward, creation, update; check —; `current_user_can_bypass`: `never`; `updated_at` 2026-11-23T13:35:11.178+07:00.

## 3. Máy chạy tác tử (máy 1, Windows; chỉ đọc tên mục, không đọc token)

- `gh auth status`: chỉ tài khoản tác tử.
- Windows Credential Manager: lần kiểm đầu còn mục `gh:github.com:Babyhungry1310` của OWNER. OWNER đã xóa; LEAD kiểm lại ngày 2026-12-24 không còn mục này. Đạt.
- OWNER báo đã thu hồi ủy quyền GitHub CLI của tài khoản OWNER (LEAD không kiểm được từ máy này).
- Biến môi trường `GH_*`, `GITHUB_*`, `GIT_ASKPASS`: không có. Thư mục SSH: không có.
- OWNER báo đã đăng xuất tài khoản OWNER khỏi trình duyệt trên máy này, 2026-12-24 (LEAD không kiểm).
- Máy khác chạy tác tử: OWNER kê khai không có, 2026-12-24.

## 4. Bảng quyền trên `main` (OWNER xác nhận 2026-12-24)

| Vai | Mở PR | Duyệt bắt buộc | Merge | Bypass |
| --- | --- | --- | --- | --- |
| OWNER | Được | Không yêu cầu | Được, qua PR | Chỉ ruleset `update`, qua PR |
| Tác tử | Được | Không yêu cầu | Không | Không |

## 5. Còn thiếu

OWNER merge PR chứa tệp này bằng cấu hình mới. Merge được thì phép kiểm đạt; kết quả ghi ở PR `lead/` sau. Nếu bị chặn: ghi nguyên văn thông báo, không nới quyền khi chưa có quyết định.

## 6. Kết quả phép thử và đóng RSK-0004 (ghi thêm sau PR #267)

- PR #267 (head `git:3b191387faf7e172fbcc6ece038df885e01260c5`) do `Babyhungry1310` merge lúc 2026-12-24T15:52:50Z, `main` = `git:bc1fabe5f8d1eafe79934d0a8b9f5114d7bf29bf` (GET `pulls/267`). Phép kiểm ở mục 5 **đạt**; kết luận ở đầu tệp và mục 5 được thay bằng mục này.
- Trước khi merge, GET bằng tài khoản tác tử báo `mergeStateStatus: BLOCKED` dù 4/4 kiểm đạt. Tác tử không thử merge.
- OWNER quyết đóng RSK-0004 ngày 2026-12-24.
- Rủi ro quay lại nếu thông tin đăng nhập hoặc phiên trình duyệt của OWNER xuất hiện lại trên máy chạy tác tử, có thêm máy chạy tác tử chưa kiểm, hoặc ruleset bị nới. Khi đó mở RSK mới.

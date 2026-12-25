# TOOLS — CÔNG CỤ VÀ HOOK KIỂM SOÁT
Tài liệu kỹ thuật cho các công cụ và hook trong thư mục `tools/`.

## Cài đặt hook
OWNER chạy một lần cho mỗi bản clone: `git config core.hooksPath tools/hooks`. Tác tử không tự chạy lệnh này.

## Giới hạn bảo vệ và quét
- **Hook cục bộ:** Ngăn commit/merge/push nhầm vào main/thẻ. Vượt được bằng `--no-verify`, đổi `core.hooksPath`, hoặc clone chưa cài; không chặn merge web/API; không là bảo vệ tuyệt đối.
- **Pre-flight gate:** Kiểm tra trước phiên, commit, push. Chỉ có tác dụng khi tác tử gọi; không chặn lệnh ngoài phiên.
- **Phía GitHub:** Đọc cấu hình quy tắc; không chứng minh máy chủ từ chối lượt đẩy thật; dùng chung tài khoản với OWNER thì không phân biệt được hai bên.
- **Scanner:** Phân loại đúng các ca kiểm thử theo bộ luật; vượt ngưỡng luôn là `QUARANTINE`. Không chặn được mọi prompt injection; `ALLOW` không đồng nghĩa tuyệt đối an toàn.

## Đối chiếu nhóm chức năng (SPEC_TOOLS.md#CLASSIFICATION)
| Nhóm | Đường dẫn trong repo | Trạng thái / Phần chưa làm |
|---|---|---|
| 1. Bảo vệ `main` | `tools/hooks/*`, `tools/preflight_main.py`, `tools/github_audit.py` | Lớp phía GitHub: chưa thử nghiệm đẩy thật, cấu hình do OWNER làm |
| 2. Chọn model | `tools/model_select.py`, `tools/assign_audit.py` | Hoàn thành |
| 3. Catalog model | `tools/model_check.py` | Hoàn thành |
| 4. Trace log | `tools/tests/test_trace_open.py` | Chưa làm: chọn phương án trace A/B/C (RFC-0001 OPEN) |
| 5. Chat | `tools/chat_blocks.py` | Hoàn thành |
| 6. Storage | `tools/tests/test_storage_freeze.py` | Hoàn thành |
| 7. Git và cleanup | `tools/branch_names.py`, `tools/clean_list.py` | Chế độ xóa của clean: chưa làm (`--delete` bị chặn) |
| 8. Scanner | `tools/scan.py`, `tools/scan_rules.json`, `tools/scan_wrap.py`, `tools/scan_quarantine.py` | Dòng log SCAN_HIT: chưa làm |
| 9. Chia batch | `tools/batch_check.py`, `tools/integrate_check.py` | Hoàn thành |
| 10. Mẫu `pytest.ini` | `tools/pytest_ini_check.py` | Hoàn thành |

## Danh mục công cụ và hook
### `tools/drift_check.py`
- Kiểm drift PR `lead/`, số DEC, VERSION, STATE/C6 và sổ append-only; STATE chỉ đọc, không đồng bộ ghi.
- `python tools/drift_check.py --base origin/main --branch main --open-lead 0 --json --strict`; có thể dùng `--open-prs <file.json>`. Thiếu số PR trả WARN; strict trả 0 chỉ khi JSON PASS không có finding, 1 cho WARN/finding/JSON lỗi, 2 cho lỗi đầu vào/môi trường.
- `python tools/validate.py --base origin/main --drift --open-lead 0 --json` tích hợp các finding drift. Công cụ không gọi mạng.
### `tools/validate.py`
- Kiểm C1–C3, C5, C7, C9, C12, C13 (qua `tools/c_checks.py`), SAME_MODEL, CLAIM_MISMATCH và E20 trên diff giữa base và HEAD đã commit; đọc bằng chứng từ HEAD.
- `python tools/validate.py --base origin/main --json`; mặc định mã 0 kèm WARN nếu có phát hiện, `--strict` trả mã 1 khi có phát hiện; mã 2 là lỗi dùng hoặc môi trường. `MODEL_UNKNOWN` và `SAME_MODEL` chỉ để ghi nhận: vẫn in ra, không đổi trạng thái và mã thoát (DEC-0100).
- Theo DEC-0039 B3, actual model không được chấm trong Đợt 1. E40 báo khi chứng cứ PASS vắng, hoặc claim FAIL cho tiêu chí đúng dạng `file exists: <path>` và file tồn tại. Nội dung hay hành vi chưa có phép kiểm gắn rõ giữ UNKNOWN.
- Công cụ chỉ đọc, không gọi mạng; thay đổi chưa commit không ảnh hưởng kết quả.
- C9 (DEC-0036 B5, DEC-0056): neo `TASKS`/`CONTEXT` hợp lệ khi mỗi marker đứng một dòng, đúng một lần, `ANCHOR` trước `END` (cycle, DEC, PLAN). Task mở (không `DONE`/`CANCELLED` trong neo hợp lệ trên base) cần `origin` `DEC` `ACTIVE` hoặc `01_plan/PLAN.md#CYC_nn`, và mọi `DEC` trong `constraints` `ACTIVE`; thiếu `DEC` ở `decisions/` và `superseded/` là FAIL. Task đã đóng mà PR không đụng thì không chấm.
- Cycle base hỏng neo liên quan (chứa path task trên base hoặc dòng `CLOSED` của mã) hoặc thiếu file cycle của task: R5. Mã chỉ trong ghi chú: không finding. Ngày lập = `%cs` commit thêm tổ tiên duy nhất (`git log --full-history --diff-filter=A`, không `--follow`); xóa rồi thêm lại không đặt lại ngày; không suy ra được hoặc nhiều nhánh thêm độc lập: R5. Task đóng chỉ đổi tên nguyên byte: chấm `DEC` tại ngày lập; không `ACTIVE` hoặc `DEC` thêm sau ngày lập: FAIL. Đổi nội dung / Status cùng ngày / thiếu Status / clone nông: `CAN_KIEM_TRA`. Clone nông không ảnh hưởng task mở và `PLAN.md`.
- `01_plan/PLAN.md` `based_on`: mọi `DEC` phải `ACTIVE` (LEAD luật 21); PLAN có front matter mà thiếu hoặc rỗng `based_on` là FAIL.
- Phạm vi: `C9 PASS` nghĩa là đạt R1–R6 (`origin`, `DEC` trong `constraints`, `based_on`); C9 không tra `read_also`, `inputs`, `depends_on`, `fixes`.
- JSON có thêm khóa `c9` (`PASS`/`FAIL`/`CAN_KIEM_TRA`); dòng tổng kết là `FAIL` hoặc `CAN_KIEM_TRA` khi C9 có mục, và mã thoát là 1 kể cả không có `--strict`. `CAN_KIEM_TRA` không bao giờ tính là PASS.
### `tools/c_checks.py`
- Mục đích: Kiểm C5, C7, C12, C13 (`harness/DATA_CONTRACT.md` mục 8.3) trên diff; `tools/validate.py` gọi và gộp kết quả (DEC-0074).
- C5: sổ `DEC`, `RSK`, `REQ`, `DSC` chỉ được thêm dòng; dòng trạng thái mới phải ngay dưới `## Status`; chuyển kho lạnh cần trạng thái đóng. C7: tệp thêm hoặc sửa trong diff không vượt bảng `LIMITS` (dòng; `LEAD.md` thêm 1300 từ, đếm bằng `split()`); sổ đã vượt ở base chỉ thêm dòng trạng thái thì không tính. C12: khi đổi `harness/VERSION` hoặc `harness/HARNESS.md`, hai số phải khớp. C13 (Đợt 1): bản ghi task, run, DEC, RSK, REQ, DSC, RVW không có khóa ngoài schema, không có chú thích YAML.
- Không làm: Không kiểm code, JSON, CSV (Đợt 2, DEC-0074); không kiểm lùi tệp ngoài diff; không gọi mạng.
### `tools/ap_dung_goi.py`
- Mục đích: Áp gói zip của Worker lên cây tạm dựng từ base, nghiệm thu A1–A6 và K1–K6, rồi đối chiếu báo cáo với commit thật (DEC-0071).
- Lệnh mẫu: `python -X utf8 tools/ap_dung_goi.py ap --nghiem-thu --repo . --goi <zip> --zip-sha256 sha256:<hex> --base <SHA base> --scope <path> --profile-scanner <quet_profile_hook.py> --out <tệp ngoài repo>`. Mã thoát của `ap`: 0 `DAT`, 3 `DAT_MOT_PHAN`, 1 `KHONG_DAT`, 2 lỗi dùng.
- Đầu vào / Đầu ra: Lệnh con `moi-truong`, `ap`, `doi-chieu`, `so-sanh`; `--json` cho JSON. Ra dòng tóm tắt `AP_DUNG_GOI ...` và báo cáo có vân tay; `doi-chieu` ra `DOI_CHIEU KHOP` hoặc `LECH`.
- Không làm: Không commit, không ghi object vào repo thật, không chạy validate hay gate (báo cáo ghi `validate=CHUA_CHAY`), không dùng scanner đi kèm trong gói.
### `tools/assign_audit.py`
- Mục đích: Đối chiếu phân công model giữa `MODEL_MATRIX.md`, `MODEL_CATALOG.md`, run và RVW; kiểm tra tính độc lập REVIEWER.
- Lệnh mẫu: `python tools/assign_audit.py --root . --cycle CYC-01` (mã thoát: 0). Mã thoát: 0 đạt, 1 sai lệch, 2 lỗi đối số/file.
- Đầu vào / Đầu ra: Vào `--root <dir>`, `--cycle <CYC-nn>`, `--json`. Ra văn bản/JSON danh sách sai lệch và ghi chú.
- Không làm: Không chọn hay xếp hạng model thay LEAD, không sửa file bản ghi, không gọi mạng.
### `tools/batch_check.py`
- Mục đích: Kiểm tra batch song song trong `PLAN.md` và task: zero-overlap write_scope, không phụ thuộc nội batch, không trùng lock.
- Lệnh mẫu: `python tools/batch_check.py --plan 01_plan/PLAN.md --tasks 02_work/tasks --cycle CYC-07` (mã thoát: 0). Mã thoát: 0 đạt, 1 vi phạm, 2 lỗi đối số/file.
- Đầu vào / Đầu ra: Vào `--plan <file>`, `--tasks <dir>`, `--cycle <CYC>`, `--json`. Ra vi phạm quy tắc hoặc JSON.
- Không làm: Không tự sửa PLAN/task, không chia lại batch, không khởi chạy task.
### `tools/branch_names.py`
- Mục đích: Phân loại tên nhánh Git theo quy ước khung (`main`, `task`, `lead`, `review`, `upgrade`, `legacy-review`, `unknown`).
- Lệnh mẫu: `python tools/branch_names.py main task/TK-0026-R1` (mã thoát: 0). Mã thoát: 0 hợp lệ, 1 có unknown, 2 thiếu đối số.
- Đầu vào / Đầu ra: Vào danh sách tên nhánh qua đối số vị trí, tùy chọn `--json`. Ra dòng <nhánh>: <loại> hoặc JSON.
- Không làm: Không kiểm tra nhánh tồn tại trong Git, không tạo hay đổi tên nhánh.
### `tools/chat_blocks.py`
- Mục đích: Kiểm tra định dạng thông điệp cuối phiên: khối kết thúc duy nhất, SUMMARY đầu tiên, thứ tự khóa, không có bảng markdown ngoài code block.
- Lệnh mẫu: `python tools/chat_blocks.py --help` (mã thoát: 2). Mã thoát: 0 hợp lệ, 1 sai định dạng thông điệp, 2 lỗi đọc file/đối số.
- Đầu vào / Đầu ra: Vào đường dẫn file văn bản, tùy chọn `--json`. Ra mã lỗi kèm PASS hoặc JSON (`ok`, `issues`).
- Không làm: Không sửa định dạng văn bản, không phân tích hội thoại nhiều lượt.
### `tools/clean_list.py`
- Mục đích: Liệt kê và phân loại nhánh Git thành SAFE, KEEP, ASK dựa trên PR, trạng thái merge vào main và độ sạch worktree.
- Lệnh mẫu: `python tools/clean_list.py --help` (mã thoát: 0). Mã thoát: 0 thành công, 2 lỗi đối số/repo hoặc yêu cầu `--delete`.
- Đầu vào / Đầu ra: Vào `--repo <dir>`, `--prs <json>`, `--out <file>` (ngoài repo), `--json`. Ra báo cáo phân loại kèm mã hash hoặc JSON.
- Không làm: Không xóa nhánh/worktree (chế độ xóa chưa làm / trả mã 2), không sửa ref Git.
### `tools/free_circuit.py`
- Mục đích: Từ các thời điểm lỗi hạ tầng do LEAD khai, báo mạch của một tuyến là `CLOSED` hoặc `OPEN`.
- Lệnh mẫu: `python -X utf8 tools/free_circuit.py <input.json> --max-errors 3 --window-min 30 --cooldown-min 60`. Mã thoát: 0 `CLOSED`, 1 `OPEN`, 2 `INPUT_ERROR`. Cả ba tùy chọn bắt buộc, là số nguyên dương.
- Đầu vào: `{"now": "2026-12-25T10:00:00+07:00", "errors": []}`; mọi thời điểm theo ISO 8601 có độ lệch UTC, `errors` không được muộn hơn `now`.
- Đầu ra: Một dòng JSON gồm `circuit`, `reopen_at`, `reason`; `reopen_at` là giờ UTC khi `OPEN`, còn lại là `null`.
- Không làm: Không đọc đồng hồ máy, không gọi mạng, không ghi tệp, không có ngưỡng mặc định.
### `tools/github_audit.py`
- Mục đích: Đối chiếu cấu hình bảo vệ nhánh/thẻ phía GitHub từ dữ liệu dump JSON với `MAIN_PROTECTION.md#GITHUB_RULES`.
- Lệnh mẫu: `python tools/github_audit.py --help` (mã thoát: 0). Mã thoát: 0 tất cả 9 quy tắc PASS, 1 có FAIL/UNKNOWN, 2 lỗi thư mục/dữ liệu.
- Đầu vào / Đầu ra: Vào thư mục chứa JSON từ GitHub API, `--json`, `--report <file>`. Ra dòng kết quả 1-9 hoặc JSON/file báo cáo.
- Dòng 3 chấp nhận thiết kế hai ruleset của DEC-0093: ruleset `main` chỉ có đúng một luật `update` được có đúng một bypass là OWNER (`User`, `actor_id` trùng `owner.id`, `pull_request`), khi có ruleset khác áp cho `main` với `bypass_actors` rỗng.
- Bypass khác trên `main` là FAIL; thiếu trường để xác định OWNER hoặc chế độ bypass là UNKNOWN.
- Không làm: Không gọi mạng tới GitHub API, không thay đổi thiết lập repo trên GitHub.
### `tools/integrate_check.py`
- Mục đích: Thử nghiệm merge nhiều nhánh trên worktree tạm detached; phát hiện xung đột và file ngoài phạm vi.
- Lệnh mẫu: `python tools/integrate_check.py --help` (mã thoát: 0). Mã thoát: 0 tích hợp sạch, 1 xung đột/out-of-scope, 2 lỗi đối số/repo.
- Đầu vào / Đầu ra: Vào `--repo <dir>`, `--base <ref>`, `--heads <ref>...`, `--scopes <json>`, `--json`. Ra kết quả tích hợp hoặc JSON.
- Không làm: Không commit/push vào main, không đổi trạng thái nhánh làm việc.
### `tools/luu_output.py`
- Mục đích: Bọc một lệnh, lưu nguyên byte đầu ra gộp (stdout + stderr) vào log ngoài repo, chỉ in dòng tóm tắt và phần trích ngắn (H3-7, DEC-0075).
- Lệnh mẫu: `python -X utf8 tools/luu_output.py --task TK-nnnn --run R1 --ten gate --thu-muc <project>.local/logs [--timeout <giây>] -- <lệnh>`. Mã thoát: mã của lệnh con khi lệnh chạy xong và log ghi đủ; 124 hết thời gian (dừng cả cây tiến trình; không dừng được thì ghi lý do); 125 lỗi wrapper, lỗi tạo, ghi, đóng hoặc đọc lại log, hoặc tiến trình nền còn giữ đầu ra quá 10 giây sau khi lệnh con thoát (wrapper không dừng tiến trình nền đó, nên chuyển hướng đầu ra của nó); 127 không khởi chạy được lệnh, gồm cả không tìm thấy lệnh. `--timeout` phải là số giây hữu hạn > 0.
- Đầu vào / Đầu ra: Log `<task>_<run>_<ten>_NN.log`, không bao giờ ghi đè (lần sau tăng `NN`). Dòng đầu `LUU_OUTPUT PASS|FAIL|LOI_WRAPPER | exit | dòng | byte | giây | sha256:<64 hex> | <đường dẫn>`; lỗi wrapper thêm `LOG_CHUA_DAY_DU | <lý do>`; lệnh con tự thoát 124, 125 hoặc 127 là `FAIL`, không có dòng này. Đầu ra của wrapper luôn là UTF-8. Phần trích: PASS 1 dòng cuối; FAIL 10 dòng đầu và 30 dòng cuối (không lặp dòng); trần 8 KiB, vượt thì ghi `[trich da rut gon: ...]`.
- Không làm: Không đọc log nội bộ của G7 trong `tools/gate.py`; không thay phép đo `Measure-Command` của DEC-0072 B4; không lọc dữ liệu riêng tư trong phần trích (người dùng tự quét trước khi đưa vào Git hoặc chat).
### `tools/model_check.py`
- Mục đích: Kiểm tra schema và quy tắc của `MODEL_CATALOG.md` (route checks, aliases) hoặc `MODEL_MATRIX.md` (assignments match).
- Lệnh mẫu: `python tools/model_check.py catalog 04_control/MODEL_CATALOG.md` (mã thoát: 0). Mã thoát: 0 đạt, 1 lỗi schema/quy tắc, 2 lỗi file/đối số.
- Đầu vào / Đầu ra: Vào loại file (`catalog`/`matrix`), đường dẫn file, `--json`. Ra danh sách lỗi kèm PASS/FAIL hoặc JSON.
- Không làm: Không sửa file catalog/matrix, không truy vấn mạng.
### `tools/model_select.py`
- Mục đích: Lọc model đủ điều kiện (`eligible`), so hai model (`same`), hoặc kiểm tra tính độc lập REVIEWER (`reviewer`).
- Lệnh mẫu: `python -m tools.model_select --catalog 04_control/MODEL_CATALOG.md eligible` (mã thoát: 0). Mã thoát: 0 hợp lệ, 1 không đạt/UNKNOWN, 2 lỗi cú pháp.
- Đầu vào / Đầu ra: Vào `--catalog <file>`, lệnh con (`eligible`, `same`, `reviewer`), bằng chứng, `--json`. Ra mã model/kết quả hoặc JSON.
- Không làm: Không chọn model thay LEAD; không tự nạp repo root (cần gọi qua `-m` hoặc đặt PYTHONPATH).
### `tools/preflight_main.py`
- Mục đích: Kiểm tra điều kiện tiên quyết trước phiên, trước commit, trước push (ngăn thao tác trên main, kiểm tra hook, worktree).
- Lệnh mẫu: `python tools/preflight_main.py --role worker --stage session` (mã thoát: 0). Mã thoát: 0 đạt preflight, 1 không đạt, 2 lỗi ngoài git/đối số.
- Đầu vào / Đầu ra: Vào `--role {worker,lead,reviewer}`, `--stage {session,commit,push}`, `--ref <ref>`, `--json`. Ra chi tiết kiểm tra hoặc JSON.
- Không làm: Không tự cài hook, không sửa tên nhánh, không chặn lệnh Git ngoài phiên.

#### Kiểm tra môi trường với `--env`

Chạy `python -X utf8 tools/preflight_main.py --role worker --stage session --env --json` để kiểm tra môi trường đầu phiên. Một kiểm tra môi trường thất bại trả mã 2 cùng cách sửa trong `reason`.

- `env_git_identity` kiểm tra Git đã cấu hình `user.name` và `user.email`. Kết quả chỉ ghi trạng thái `set` hoặc `missing`.
- `env_pythonpath` yêu cầu `PYTHONPATH` rỗng hoặc chưa đặt. Kết quả chỉ ghi trạng thái `set` hoặc `missing`.
- `env_sh` yêu cầu Windows tìm được `sh` trên `PATH`. Hệ điều hành khác bỏ qua kiểm tra này.
- `env_fresh` kiểm tra `HEAD` chứa ref theo dõi từ xa `refs/remotes/origin/main` đã lưu cục bộ. Lệnh chỉ đọc dữ liệu Git cục bộ.

### `tools/pytest_ini_check.py`
- Mục đích: Đối chiếu cấu hình pytest của dự án với mẫu khung `harness/templates/pytest.ini`; phát hiện khác biệt hoặc bị che bóng.
- Lệnh mẫu: `python tools/pytest_ini_check.py . --template harness/templates/pytest.ini` (mã thoát: 0). Mã thoát: 0 `absent`/`same`, 1 `differs`/`shadowed`, 2 lỗi đọc/cú pháp.
- Đầu vào / Đầu ra: Vào thư mục dự án, `--template <path>`, `--json`. Ra trạng thái (`status`), tùy chọn cấu hình, khác biệt hoặc JSON.
- Không làm: Không ghi đè hay sửa file cấu hình pytest của dự án.
### `tools/route_preflight.py`
- Mục đích: Từ tuyến chính và tuyến dự phòng do LEAD khai, trả dùng tuyến chính, dùng dự phòng hoặc dừng.
- Lệnh mẫu: `python -X utf8 tools/route_preflight.py <input.json>`. Mã thoát: 0 `USE_PRIMARY`/`USE_BACKUP`, 1 `BLOCKED`, 2 `INPUT_ERROR`, 3 `UNKNOWN`.
- Đầu vào: `{"primary": {"route": "a", "quota": "OK", "circuit": "CLOSED"}, "backup": null}`; `quota` là `OK`, `LOW`, `EXHAUSTED` hoặc `UNKNOWN`; `circuit` là `CLOSED` hoặc `OPEN`; `backup` cùng dạng với `primary` hoặc `null`.
- Đầu ra: Một dòng JSON gồm `status`, `route`, `reason`; `route` là `null` khi mã thoát khác 0.
- Không làm: Không suy model từ tên tuyến, không đọc catalog, không gọi mạng, không ghi tệp.
### `tools/scan.py`
- Mục đích: Quét văn bản phát hiện dấu hiệu prompt injection, ký tự ẩn, đồng hình, che giấu HTML và base64 lồng nhau theo bộ luật.
- Lệnh mẫu: `python tools/scan.py tools/scan_rules.json` (mã thoát: 0). Mã thoát: 0 cho ALLOW/WARN, 1 cho QUARANTINE/BLOCK, 2 lỗi đối số/luật/file.
- Đầu vào / Đầu ra: Vào đường dẫn file cần quét, `--rules <json>`, `--json`. Ra một dòng JSON chứa level, ruleset, sha256, reasons, decoded_skipped.
- Không làm: Không sửa đổi hay chuyển file, không xuất nội dung độc hại ra log, không bảo đảm chặn 100% injection.
### `tools/scan_quarantine.py`
- Mục đích: Di chuyển file vào thư mục cách ly khi kết quả scan là QUARANTINE, đối chiếu SHA-256 trước và sau khi chuyển.
- Lệnh mẫu: `python tools/scan_quarantine.py --help` (mã thoát: 2). Mã thoát: 0 hoàn thành (cách ly hoặc bỏ qua), 2 lỗi file/hash/đích đến.
- Đầu vào / Đầu ra: Vào file gốc, file JSON scan, thư mục cách ly, `--json`. Ra dòng trạng thái hoặc JSON.
- Không làm: Không tự quét file, không xóa file gốc khi mức BLOCK/ALLOW, không sửa nội dung file.
### `tools/scan_wrap.py`
- Mục đích: Bọc dữ liệu ngoại vi vào thẻ EXTERNAL_DATA kèm thuộc tính nguồn, hash SHA-256, mức scan và số thẻ đóng xuất hiện.
- Lệnh mẫu: `python tools/scan_wrap.py tools/scan_rules.json --scan ALLOW --json` (mã thoát: 0). Mã thoát: 0 thành công, 2 lỗi đọc/ghi.
- Đầu vào / Đầu ra: Vào file hoặc stdin, `--source`, `--scan`, `--ruleset`, `--scan-json`, `--out`, `--json`. Ra dữ liệu đã bọc hoặc JSON.
- Không làm: Không thanh lọc payload độc hại; chỉ bao bọc dữ liệu và gắn metadata.
### `tools/hooks/pre-commit`
- Mục đích: Chặn thao tác commit trực tiếp khi nhánh hiện tại (HEAD) là `main`.
- Lệnh mẫu: `sh tools/hooks/pre-commit` (mã thoát: 0). Mã thoát: 0 cho phép commit (HEAD khác `main`), 1 từ chối commit trên `main`.
- Đầu vào / Đầu ra: Vào trạng thái nhánh HEAD từ Git. Ra thông báo từ chối commit nếu ở `main`.
- Không làm: Không kiểm tra nội dung staged file/commit message; vượt được bằng `--no-verify`.
### `tools/hooks/pre-merge-commit`
- Mục đích: Chặn thao tác merge commit (`git merge --no-ff`) trực tiếp trên nhánh `main`.
- Lệnh mẫu: `sh tools/hooks/pre-merge-commit` (mã thoát: 0). Mã thoát: 0 cho phép merge (HEAD khác `main`), 1 từ chối merge trên `main`.
- Đầu vào / Đầu ra: Vào trạng thái nhánh HEAD từ Git. Ra thông báo từ chối merge commit nếu ở `main`.
- Không làm: Không chặn fast-forward merge không tạo commit; vượt được bằng `--no-verify`.
### `tools/hooks/pre-push`
- Mục đích: Chặn thao tác push ref đích vào `refs/heads/main` hoặc `refs/tags/*`.
- Lệnh mẫu: `sh tools/hooks/pre-push` (mã thoát: 0 khi không có dòng ref từ chối). Mã thoát: 0 cho phép push ref hợp lệ, 1 từ chối khi đích là `main`/thẻ.
- Đầu vào / Đầu ra: Vào các dòng ref từ stdin của git push. Ra thông báo từ chối nếu ref đích bị cấm.
- Không làm: Không xác thực quyền hạn trên máy chủ GitHub; vượt được bằng `--no-verify`.

## O3.4 — bật hook sau TK-0056
Sau khi TK-0056 merge, trên từng máy chạy `pip install -r tools/requirements.txt`, kiểm tra `detect-secrets --version` chạy được với phiên bản đã ghim, rồi mới bật hook bằng `git config core.hooksPath tools/hooks`. Pre-push chặn đẩy main/thẻ, đối chiếu ref remote và object cục bộ trước khi quét blob mới; thiếu baseline, scan không hoàn chỉnh, secret hoặc scanner lỗi đều bị chặn. Với binary, chỉ các chuỗi ASCII và UTF-16LE in được dài từ 8 ký tự được trích để quét; kết quả không chứng minh toàn bộ binary sạch. Binary không có chuỗi quét được hoặc vượt 8 MiB bị chặn.

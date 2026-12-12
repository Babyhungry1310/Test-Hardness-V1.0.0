---
schema: 1
id: SRC-0003
date: 2026-11-23
title: "Kế hoạch chi tiết Đợt Kaizen 1 — P6d (delta trên P5)"
decided_by: OWNER
related: [SRC-0002, SRC-0005, SRC-0006, DEC-0031, DEC-0032]
keywords: [kaizen, plan, dot-1, p6d]
---
<!-- ANCHOR: CONTEXT -->
## Context
Nguồn: OWNER chốt HANDOFF_P6D + QUYET_DINH_OWNER_HANDOFF_P6D (2026-11-23); LEAD Planning áp delta lên P5 @ 7ad7aa6. Không dùng P6/P6b/P6c làm nguồn (trừ bảng E27–E43 để tra Bước đích).

# KẾ HOẠCH CHI TIẾT — ĐỢT KAIZEN 1 (P6d)

- Phiên bản: **P6d** · origin: DEC-0031 + DEC-0032 · base P5 @ `7ad7aa6`
- P5 giữ làm nền; P6d chỉ thêm/đổi/hoãn theo **Bảng delta** và HANDOFF_P6D
- LEAD Planning · model phiên: `grok-4.5` · 2026-11-23
- Nhánh nháp: `lead/TK-0053-src0003-p6d` · **CHƯA mở PR** (chờ L1.1)

### Thay đổi so với P5 (tóm tắt)

1. Thêm B1b/B1b2/B1b3 (TK-0053/0057/0058), B3a1/B3a2/B3d2 (TK-0059/0055/0056), O3.4, O3.5.
2. Đổi thứ tự: B2a after B1b3; TK-0039 depends_on TK-0058; B3b after B3a2; B3e after B3d2 (`supersedes` → DEC-0032).
3. Verify thẻ đầy đủ B1b–B2 dùng `verify_doc_artifact.py` (Q-F).
4. HOÃN TK-0054 (ruleset JSON+REST) Đợt 2.
5. Thẻ YAML Bước 3–5 không viết trong P6d (Q-E cuốn chiếu).

## 0. Quy ước P4/P5 (áp toàn file)

1. **ID task** chỉ `TK-NNNN` (`^TK-\d{4}$`). Không còn `TK-0036b`.
2. **`depends_on`** chỉ chứa ID task. Điều kiện OWNER/E/cổng ghi ở `inputs` / `constraints` / bảng OWNER–LEAD.
3. **`write_scope`** ≤5 path cố định, không placeholder, không “nếu…”.
4. **Assignee khi sinh file task:** `W1`/`W2`/… Đúng schema. Trong kế hoạch, cột người nhận ghi **vai + `(đề xuất: <route/model>)`** theo mục 5; tỉ lệ theo dõi trên `SO_GIAO_VIEC.md`, không gắn cứng.
5. **Model đề xuất ≠ model đủ điều kiện.** Dùng duy nhất POOL hình thành ở L0.1 theo `MODEL_LINH_HOAT.md`; kiểm đúng catalog và ROUTE_CHECKS agent-tools cho toàn chuỗi. Actual lấy từ nhật ký phiên riêng; không suy từ tên tuyến.
6. **Thao tác chạy phiên chuẩn, GitHub UI, ảnh môi trường, probe tuyến:** bảng OWNER/LEAD — không cấp TK.
7. **REVIEWER:** preflight so model yêu cầu; lúc phiên/PR đọc actual; trùng hoặc `UNKNOWN` → dừng, không kết luận độc lập theo tên tuyến.

### Sai lệch chủ đích so với `KE_HOACH_KAIZEN.md`

| Sai lệch | Lý do P4 | Hỏi OWNER |
|---|---|---|
| Thêm task **C9** ở **cuối Bước 3** (TK-0047), trước Đ4-A | Nguồn Bước 4 đòi C9 trên main trước khi tách file; P2 đặt C9 trong Đ4-C sau tách → không đạt | Q13 |
| Bước 2: **2 PR lead/** tuần tự + 1 upgrade/ (3 merge) thay vì 2 merge | Retire 5 DEC + STATE/catalog/H0 vượt 5 path một task | Q14 |
| Bước 3: **6 merge** (thêm TK-0047 C9) thay vì 5 | Hệ quả của việc đưa C9 về cuối B3 | Q13 |

---

---

## Bảng không đổi

Mọi mã P5 dưới đây giữ nguyên nghĩa. Định nghĩa chép từ `06_sources/SRC-0003_kaizen-chi-tiet-dot1.md` @ 7ad7aa6 (bảng tổng task / batch / bảng OWNER-LEAD / câu hỏi).

| Mã | Loại (TK/O/Q/batch) | Định nghĩa P5 (nguyên văn) |
| --- | --- | --- |
| TK-0036 | TK | Copy H0-H4 tu SHARED vao 05_memory/upstream o trang thai DU THAO de co SHA — Đ0 · lead/ · T1 · depends_on [] · batch B0a |
| TK-0037 | TK | Tao DSC E1-E26, DEC-0031 Kaizen, cap nhat STATE va RSK-0004 theo E14=tach tai khoan sau khi OWNER chot E15 va 5 quyet dinh chan — Đ0 · lead/ · T1 · depends_on [TK-0036] · batch B0b |
| TK-0038 | TK | Ghi neo diem do token va bo 3 phien chuan co dinh vao file checks CYC-08 — Đ1 · lead/ · T1 · depends_on [TK-0037] · batch B1a |
| TK-0043 | TK | Implement tools/validate.py cot loi C1-C3 va SAME_MODEL; che do canh bao mac dinh — Đ3 · task/ · T2 · depends_on [TK-0042] · batch B3b |
| TK-0044 | TK | Bon kiem troi: <=1 lead/ mo; DEC lien tuc; VERSION; STATE/C6 — Đ3 · task/ · T2 · depends_on [TK-0043] · batch B3c |
| TK-0045 | TK | CI verify windows-latest tren PR; pre-push detect-secrets; chan exit 3; permissions contents read — Đ3 · task/ · T2 · depends_on [TK-0044] · batch B3d |
| TK-0046 | TK | Template diem dung E4; cach ly verify E6; LF/raw E9/E22; binary allowlist E24; VERSION — Đ3b · upgrade/ · T2 · depends_on [TK-0045] · batch B3e |
| TK-0047 | TK | Implement va bat kiem C9 (con tro/origin DEC ACTIVE) trong validate; merge truoc moi tach file Buoc 4 — Đ3-C9 · task/ · T2 · depends_on [TK-0046] · batch B3f |
| TK-0048 | TK | Tach phu luc A-D sang RATIONALE.md; neo chuyen huong; POINTER_GRAMMAR; VERSION — Đ4-A · task/ · T2 · depends_on [TK-0047] · batch B4a · HUY (DEC-0067) |
| TK-0079 | TK | Thay TK-0048: tach phu luc A-D sang RATIONALE.md; neo chuyen huong; VERSION; khong sua POINTER_GRAMMAR (tep dong bang) — Đ4-A · task/ · T2 · depends_on [TK-0047] · batch B4a |
| TK-0077 | TK | Tach muc 8 sang DATA_CONTRACT.md; tieu de chuyen huong; VERSION — Đ4-A · task/ · T2 · depends_on [TK-0079] · batch B4a2 |
| TK-0080 | TK | Them luat 15-18 vao WORKER.md (-X utf8, validate --strict --drift, quet ke thua, mui ten done_check) — Đ4-A · task/ · T2 · depends_on [TK-0077] · batch B4a3 |
| TK-0081 | TK | Con tro muc 8.x trong 5 tep harness/ tro sang DATA_CONTRACT.md — Đ4-A · task/ · T2 · depends_on [TK-0080] · batch B4a4 |
| TK-0082 | TK | Con tro muc 8.x trong schemas/EVOLUTION, STATUS_GRAMMAR, SPEC_ORCA_PROMPT, SPEC_TOOLS — Đ4-A · task/ · T2 · depends_on [TK-0081] · batch B4a5 |
| TK-0049 | TK | Viet lai LEAD.md <=1300 tu; co dinh thu tu prefix H3-2; con tro muc 8.x trong LEAD.md va HARNESS.md; luat tu kiem the; VERSION gom TK-0080..TK-0082 — Đ4-B · upgrade/ · T1 · depends_on [TK-0079, TK-0077, TK-0080, TK-0081, TK-0082] · batch B4b |
| TK-0050 | TK | Them C5 C7 C12 C13 vao validate (DEC-0074) — Đ4-C · task/ · T2 · depends_on [TK-0049] · batch B4c |
| TK-0086 | TK | Noi validate vao CI — Đ4-C · lead/ 🔒 · T2 · depends_on [TK-0050] · batch B4c1 |
| TK-0087 | TK | Nen output H3-7 (tools/luu_output.py, DEC-0075) — Đ4-C · task/ · T2 · depends_on [TK-0050] · batch B4c2 |
| TK-0051 | TK | Ghi bang doi chung L5.1 da che (16 dong, khung cu va khung moi; DEC-0077) — Đ5-A · lead/ · T1 · depends_on [TK-0050, TK-0086] · batch B5a |
| TK-0052 | TK | Cap nhat trang thai E tren H0 theo DEC va bang chung Dot1; soan nhap goi Kaizen 2 theo SRC-0009, thu cong (DEC-0078) — Đ5-B · lead/ · T1 · depends_on [TK-0051] · batch B5b |
| O0.1 | O | OWNER: Xác nhận PR #37 CLOSED — đầu ra: Ghi nhận trong STATE sau TK-0037 — cổng: — |
| O0.2 | O | OWNER: Chốt E15 — đầu ra: Trạng thái E15 trên H0 qua TK-0037 — cổng: Trước ACCEPTED E15 |
| O0.3 | O | OWNER: Chốt E14: tách tài khoản tác tử và OWNER — đầu ra: E14=tách; cập nhật RSK-0004 qua TK-0037 — cổng: Trước O1.* |
| O0.4 | O | OWNER: Chốt 5 quyết định chặn — đầu ra: YES/NO từng ý — cổng: Trước TK-0037 DEC |
| O0.5 | O | OWNER: Merge PR lead TK-0036 — đầu ra: main có H0–H4 — cổng: — |
| O0.6 | O | OWNER: Merge PR lead TK-0037 — đầu ra: DSC+DEC+STATE+RSK-0004 trên main — cổng: Sau O0.2–O0.4 |
| L0.1 | L | LEAD: Probe agent-tools toàn bộ chuỗi ở mục 2 của `MODEL_LINH_HOAT.md`; ghi kết quả/actual và hình thành POOL theo mục 3 — đầu ra: Probe đủ chuỗi; POOL có thể dùng cho lượt giao đầu — cổng: Trước TK-0036; đủ ít nhất một WORKER và một REVIEWER khác họ trong POOL |
| O1.1 | O | OWNER: Bật ruleset nhánh; bypass chỉ OWNER — đầu ra: Bảo vệ nhánh bật, tác tử không bypass — cổng: E14 đã chốt |
| O1.2 | O | OWNER: Bật luật thẻ; chỉ OWNER bypass — đầu ra: Luật thẻ bật, bypass chỉ OWNER — cổng: E14 đã chốt |
| O1.3 | O | OWNER: Kiểm quyền collaborator/token của tài khoản tác tử riêng; không tạo tài khoản mới — đầu ra: Quyền tối thiểu cần thiết đã xác nhận — cổng: E14=tách |
| O1.4 | O | OWNER: Bật secret scanning và push protection — đầu ra: Cả hai bật — cổng: Trước L1.1 |
| L1.1 | L | LEAD: Chạy 3 phiên chuẩn × 2; thu usage theo vai; chụp môi trường **local only** — đầu ra: Artifact local (không commit path máy/secret) — cổng: TK-0038 merged; O1.1–O1.4 hoàn tất |
| O1.5 | O | OWNER: Xác nhận baseline + điểm đo — đầu ra: Đồng ý dùng cho Đ5 — cổng: Trước Bước 2 kết luận nền |
| O2.1 | O | OWNER: Chốt nhóm E B3 + cột Thay — đầu ra: Trạng thái E — cổng: Trước TK-0042 |
| O2.2 | O | OWNER: Chốt đúng 5 DEC retire (mặc định đề xuất dưới) + đích ACTIVE — đầu ra: Danh sách khóa — cổng: Trước TK-0039 |
| O2.3 | O | OWNER: Merge TK-0039, TK-0040, TK-0041 tuần tự (3 merge) — đầu ra: Bước 2 xong — cổng: — |
| O3.1 | O | OWNER: Lệnh trực tiếp cho PR chạm `.github/` — đầu ra: Lệnh văn bản — cổng: **Trước mở PR TK-0045** |
| O3.2 | O | OWNER: Chốt mẫu warn&gt;20% (Q7); chấp nhận C9 cuối B3 (Q13) — đầu ra: Số PR mẫu; YES C9 — cổng: Trước đóng B3 |
| O3.3 | O | OWNER: 6 merge B3: TK-0042…TK-0047 — đầu ra: C9 trên main — cổng: Trước B4 |
| L4.0 | L | LEAD: Xác nhận C9 PASS trên main sau TK-0047 — đầu ra: Ghi nhận — cổng: Trước giao TK-0079 |
| O4.1 | O | OWNER: 4 merge TK-0079, TK-0077, TK-0049, TK-0050 — đầu ra: B4 xong — cổng: — |
| L5.1 | L | LEAD: Chạy lại 3×2 phiên chuẩn; artifact local — đầu ra: Artifact local remasure — cổng: TK-0050 merged |
| O5.1 | O | OWNER: Xác nhận bảng đối chứng so được — đầu ra: YES/NO — cổng: — |
| O5.2–O5.3 | O | OWNER: Đ5-C: duyệt Kaizen 2; nhóm E về mẹ; CI required; điểm dừng &lt;15% token LEAD — đầu ra: Đóng Đợt 1 — cổng: — |
| Q1 | Q | Path H0–H4 = `05_memory/upstream/`? — ĐÃ TRẢ LỜI — ĐỒNG Ý |
| Q2 | Q | E14 giữ chung hay tách tài khoản máy? — ĐÃ TRẢ LỜI — TÁCH; tài khoản tác tử riêng đã có; kiểm quyền ở O1.3, không tạo mới |
| Q3 | Q | E15 chuyển repo mẹ theo nhóm PROPOSAL? — ĐÃ TRẢ LỜI — ĐỒNG Ý |
| Q4 | Q | 5 quyết định chặn Bước 0: YES/NO từng ý? — ĐÃ TRẢ LỜI — ĐỒNG Ý cả 5 |
| Q5 | Q | Khóa 5 DEC retire = 0007,0012,0014,0028,0029? Đích ACTIVE 15 vs 16? — CHỜ OWNER |
| Q6 | Q | `ag/` free hay trả phí? Model nào trong POOL được dùng cho task T2 theo giới hạn Đợt 1? — CHỜ OWNER |
| Q7 | Q | Số PR mẫu tối thiểu cho warn&gt;20%? — CHỜ OWNER |
| Q8 | Q | `CYC-08` cho Kaizen Đợt 1? — CHỜ OWNER |
| Q9 | Q | VERSION sau B2 bắt đầu `1.0.2`? E25 REJECTED Đợt 1? — CHỜ OWNER |
| Q10 | Q | Chuẩn đếm từ LEAD = `Measure-Object -Word` UTF-8? — CHỜ OWNER |
| Q11 | Q | Tên script dựng gói hay giữ thủ công? — CHỜ OWNER |
| Q12 | Q | Xác nhận điểm đo/baseline trước kết luận Đ5? — CHỜ OWNER |
| Q13 | Q | Chấp nhận **C9 ở cuối Bước 3** (TK-0047) dù KE_HOACH_KAIZEN ghi C9 ở Bước 4? — CHỜ OWNER |
| Q14 | Q | Chấp nhận Bước 2 **3 merge** (2 lead/ + 1 upgrade/) vì giới hạn 5 path? — CHỜ OWNER |
| Q15 | Q | Cho phép cập nhật catalog/probe toàn chuỗi model linh hoạt trước giao WORKER theo `MODEL_LINH_HOAT.md`? — ĐÃ ĐƯỢC THAY THẾ — áp dụng `MODEL_LINH_HOAT.md`; L0.1 probe toàn chuỗi, TK-0040 ghi nhận model đạt |
| Q-GEMINI-TIER | Q | Nhãn trên task đề xuất Gemini: chờ Q6 (tuyến `ag/` free hay trả phí) |
| B0a | batch | `B0a \| tasks: TK-0036 \| after: none` |
| B0b | batch | `B0b \| tasks: TK-0037 \| after: B0a` |
| B1a | batch | `B1a \| tasks: TK-0038 \| after: B0b` |
| B2b | batch | `B2b \| tasks: TK-0040 \| after: B2a` |
| B2c | batch | `B2c \| tasks: TK-0041 \| after: B2b` |
| B3a | batch | `B3a \| tasks: TK-0042 \| after: B2c` |
| B3c | batch | `B3c \| tasks: TK-0044 \| after: B3b` |
| B3f | batch | `B3f \| tasks: TK-0047 \| after: B3e` |
| B4a | batch | `B4a \| tasks: TK-0079 \| after: B3f` |
| B4a2 | batch | `B4a2 \| tasks: TK-0077 \| after: B4a` |
| B4a3 | batch | `B4a3 \| tasks: TK-0080 \| after: B4a2` |
| B4a4 | batch | `B4a4 \| tasks: TK-0081 \| after: B4a3` |
| B4a5 | batch | `B4a5 \| tasks: TK-0082 \| after: B4a4` |
| B4b | batch | `B4b \| tasks: TK-0049 \| after: B4a5` |
| B4c | batch | `B4c \| tasks: TK-0050 \| after: B4b` |
| B4c1 | batch | `B4c1 \| tasks: TK-0086 \| after: B4c` |
| B4c2 | batch | `B4c2 \| tasks: TK-0087 \| after: B4c` |
| B5a | batch | `B5a \| tasks: TK-0051 \| after: B4c1` |
| B5b | batch | `B5b \| tasks: TK-0052 \| after: B5a` |


## Bảng delta

| Mã | Thay đổi (THÊM / ĐỔI / HOÃN) | P5 | P6d | E/M | Quyết định OWNER | Bước |
| --- | --- | --- | --- | --- | --- | --- |
| TK-0042 | ĐỔI (thẻ giữ nguyên P5) | Schema run MINOR E7/E21; CONVENTIONS mã 0/1/2/3, bảng lỗi E5/E16/E18; write_scope 5/5 path | Việc Q-B (sửa `$defs/path` + test) **chuyển sang TK-0055** vì write_scope P5 đã đủ 5 path. Không đổi nghĩa TK-0042; không cần `supersedes` | E7, E21 | Q-B | Đ3 |
| TK-0039 | ĐỔI · `supersedes: TK-0039.depends_on (P5)` | `depends_on: [TK-0038]`; verify `python -m pytest -q --tb=line tools/tests` | `depends_on: [TK-0058]`; verify `verify_doc_artifact.py` theo 5.5; goal, scope, done_when giữ P5 | — | SAI LỆCH 1 (QUYET_DINH_OWNER); Q-E, Q-F | Đ2 |
| B2a | ĐỔI · `supersedes: B2a (P5)` | `after: B1a` | `after: B1b3` | — | SAI LỆCH 1 | Đ2 |
| B3b | ĐỔI · `supersedes: B3b (P5)` | `after: B3a` | `after: B3a2` | — | QUYET_DINH_OWNER_HANDOFF_P6D — Đồ thị Bước 3 (Q-OWNER-B3) | Đ3 |
| B3e | ĐỔI · `supersedes: B3e (P5)` | `after: B3d` | `after: B3d2` | — | QUYET_DINH_OWNER_HANDOFF_P6D — Đồ thị Bước 3 (Q-OWNER-B3) | Đ3 |
| TK-0040 | ĐỔI (chỉ verify) | như TK-0039 | như TK-0039 | — | Q-E, Q-F | Đ2 |
| TK-0041 | ĐỔI (chỉ verify) | như TK-0039 | như TK-0039 | — | Q-E, Q-F | Đ2 |
| B3d | ĐỔI | `B3d \| tasks: TK-0045 \| after: B3c` | `B3d \| tasks: TK-0045 \| after: B3c, O3.1` (O3.1 đã là cổng chữ trong constraint P5; nay ghi vào đồ thị). Không đổi nghĩa | — | Q-D | Đ3 |
| TK-0053 | THÊM | — | Nạp SRC-0003 bản P6d + DSC + DEC-0032 + STATE (thẻ đầy đủ bên dưới) | E27–E43 (truy vết) | Q-E, Q-H | Đ1 (B1b) |
| TK-0057 | THÊM | — | Đồng bộ `KE_HOACH_KAIZEN_DOT_1.md` + upstream 00/01/03/04 đã sanitize (thẻ đầy đủ) | — | Q-E | Đ1 (B1b2) |
| TK-0058 | THÊM | — | Đồng bộ upstream 02 + SRC GSD/PHUONG_AN/README đã sanitize (thẻ đầy đủ) | — | Q-E | Đ1 (B1b3) |
| TK-0059 | THÊM | — | Task bộ kiểm ngữ nghĩa, `upgrade/`, ngay sau TK-0042: đưa `validate_task_schema.py`, `verify_doc_artifact.py` + test vào repo; 3 kiểm: `--base-ref origin/main`, mã O có trong bảng O và đồ thị batch+O không vòng, path trong goal ∈ write_scope. Scope dự kiến: `tools/validate_task_schema.py`, `tools/verify_doc_artifact.py`, `tools/tests/test_validate_task_schema.py`, `tools/tests/test_verify_doc_artifact.py`, `harness/VERSION` (5). Mã TK-0059 chưa có trên main (chỉ từng xuất hiện trong nháp P6c V2 đã bỏ, với nghĩa khác) | E33, E43 | Q-I | Đ3 (B3a1) |
| TK-0055 | THÊM | — | Nhận phần schema task chuyển từ TK-0042: sửa `$defs/path` thành `^(?:\.github/)?[A-Za-z0-9_][A-Za-z0-9_./-]*$` + test 4 ca (`.github/workflows/verify.yml` hợp lệ; `.secrets.baseline`, `.git/config`, `../x` không hợp lệ); kèm sổ mã thoát (mã 66) và quy ước `ON_CRASH` theo nội dung P6. Scope dự kiến: `harness/schemas/task.schema.json`, `tools/tests/test_task_schema_path.py`, `harness/exit_codes.json`, `01_plan/SPEC_TOOLS.md`, `harness/VERSION` (5) | E36, E37 | Q-B | Đ3 (B3a2) |
| TK-0056 | THÊM → **THAY (DEC-0055: TK-0073 + TK-0074, bỏ baseline)** | — | Quét injection + base64 Python mức cảnh báo, NOTICE MIT; **+ baseline detect-secrets** `tools/ci/secrets_baseline.json`. Scope dự kiến: `tools/injection_scan.py`, `tools/NOTICE_injection_scan.md`, `tools/tests/test_injection_scan.py`, `tools/ci/run_checks.py`, `tools/ci/secrets_baseline.json` (5) | E39 | Q-C | Đ3 (B3d2) |
| O3.4 | THÊM (sửa mốc) | — | OWNER chạy `git config core.hooksPath tools/hooks` trên máy chạy tác tử; **sau khi TK-0056 merge** → **DEC-0055: không phụ thuộc TK-0073/TK-0074; điều kiện mới ghi ở DEC-0055**. Mã O3.3 đã dùng trên main (6 merge B3) nên mã O3.x chưa dùng tiếp theo là **O3.4** | — | Q-C, Q-A; Đồ thị B3 | Đ3 |
| O3.5 | THÊM (sửa mốc) | — | OWNER merge các task B3 mới: TK-0059, TK-0055, TK-0056 (DEC-0055: TK-0073, TK-0074); **trước B3f** (O3.3 giữ đúng nghĩa P5 "6 merge B3: TK-0042…TK-0047") | — | Q-A; Đồ thị B3 | Đ3 |
| TK-0054 | HOÃN | — | Đợt 2; không cấp mã task trong P6d | — | SAI LỆCH 2 | Đợt 2 |
| B1b | THÊM | — | `B1b \| tasks: TK-0053 \| after: B1a, L1.1` | — | Q-E, Q-H | Đ1 |
| B1b2 | THÊM | — | `B1b2 \| tasks: TK-0057 \| after: B1b` | — | Q-E | Đ1 |
| B1b3 | THÊM | — | `B1b3 \| tasks: TK-0058 \| after: B1b2` | — | Q-E | Đ1 |
| B3a1 | THÊM | — | `B3a1 \| tasks: TK-0059 \| after: B3a` (giữ) | — | Q-I; Đồ thị B3 | Đ3 |
| B3a2 | THÊM | — | `B3a2 \| tasks: TK-0055 \| after: B3a1` (giữ) | — | Q-B; Đồ thị B3 | Đ3 |
| B3d2 | THÊM | — | `B3d2 \| tasks: TK-0056 \| after: B3d` (DEC-0055: B3d2 = TK-0073; thêm B3d3 = TK-0074 after B3d2; B3e after B3d3) | — | Q-C | Đ3 |
| Script ghép log model | HOÃN | — | Đợt 2: ghép log phiên Codex + log 9Router, ghi sha256 bản xuất gốc | — | Q-G | Đợt 2 |
| Relay ghi `model` | HOÃN | — | Đợt 2: sửa relay ghi trường `model` của response vào log usage | — | Q-G | Đợt 2 |
| TK-0060 | THÊM | — | Cửa sổ thay đổi trước Bước 2: DEC-0033, STATE ghi đè, DSC E44 ACCEPTED, delta SRC-0003, DEC-0018 vào `superseded/` (thẻ đầy đủ) | E44 | DEC-0033 | Đ1 (B1b3a) |
| TK-0059 | ĐỔI (thu hẹp, đổi Bước) | B3a1 sau TK-0042; 3 kiểm ngữ nghĩa | B1b4 trước B2a: đưa nguyên trạng `verify_doc_artifact.py`, `validate_task_schema.py`, `usage_9router.py` + 2 test vào `tools/` (thẻ đầy đủ) | E33, E43 | DEC-0033 (F47) | Đ1 (B1b4) |
| TK-0061 | THÊM | — | Phần cũ của TK-0059: 3 kiểm ngữ nghĩa (`--base-ref origin/main`, mã O có trong bảng O và đồ thị không vòng, path trong goal ∈ write_scope); thẻ viết ở đầu Bước 3 | E33, E43 | DEC-0033 | Đ3 (B3a1) |
| TK-0039 | ĐỔI · `depends_on` | `depends_on: [TK-0058]` (P6d) | `depends_on: [TK-0059]` | — | DEC-0033 (F47) | Đ2 |
| B1b3a | THÊM | — | `B1b3a \| tasks: TK-0060 \| after: B1b3` | — | DEC-0033 | Đ1 |
| B1b4 | THÊM | — | `B1b4 \| tasks: TK-0059 \| after: B1b3a` | — | DEC-0033 | Đ1 |
| B2a | ĐỔI | `after: B1b3` (P6d) | `after: B1b4` | — | DEC-0033 | Đ2 |
| B3a1 | ĐỔI | `tasks: TK-0059` | `tasks: TK-0061` | — | DEC-0033 | Đ3 |
| L5.1 | ĐỔI | Chạy lại 3×2, so trực tiếp với L1.1 | Đo theo cặp: khung @ `7ad7aa6` và khung sau TK-0050, cùng cặp model; 12 lượt | — | DEC-0033 mục B | Đ5 |
| TK-0062 | THÊM | — | Chuyển 5 DEC RETIRED (0007, 0012, 0014, 0028, 0029) vào `04_control/decisions/superseded/`; mỗi đổi tên = 1 path (thẻ đầy đủ) | — | DEC-0034; L3 | Đ3 (B3p1) |
| TK-0063 | THÊM | — | DEC-0008 thêm Status RETIRED và chuyển vào `superseded/` (thẻ đầy đủ) | — | DEC-0034; L4 | Đ3 (B3p2) |
| TK-0064 | THÊM | — | Đưa `preflight_phieu.py`, `gate.py` + 2 test vào `tools/` (thẻ đầy đủ) | E33, E43 | DEC-0034; D6 | Đ3 (B3p3) |
| TK-0065 | THÊM | — | Sửa mẫu quét `zone3_openai_token` để không bắt mã `RSK-nnnn_…` (F48) (thẻ đầy đủ) | E23 | DEC-0034; D6 | Đ3 (B3p4) |
| O3.6 | THÊM | — | PR Planning P3b: thẻ YAML Bước 3 (TK-0061, TK-0042…0047, TK-0055, TK-0056); sau B3p4, trước B3a0 | — | DEC-0034; D8; L5 | Đ3 |
| TK-0061 | ĐỔI · batch | B3a1 sau TK-0042 | B3a0 sau O3.6, trước TK-0042; thêm sửa CRLF trước regex (F53) | E33, E43 | DEC-0034; D9 | Đ3 (B3a0) |
| B3a | ĐỔI | `after: B2c` | `after: B3a0` | — | DEC-0034; D9 | Đ3 |
| B3a2 | ĐỔI | `after: B3a1` | `after: B3a` | — | DEC-0034; D9 | Đ3 |
| O2.1 | ĐỔI · cổng | Trước TK-0042 | Đã chốt 2026-11-24 (QUYET_DINH_OWNER_CUA_SO_B3, nội dung ở DEC-0034); TK-0040 giữ nguyên H0, P3a ghi trạng thái | — | DEC-0034 | Đ3 |
| O2.4 | THÊM | — | OWNER chốt dòng REVIEW_SECTION_9 gộp vào HARNESS mục 9 và VERSION mới cho TK-0041 (đã chốt: dòng 1–3, VERSION 1.0.2) | — | DEC-0034 | Đ2 |
| TK-0066 | THÊM | — | Thay `tools/gate.py` và `tools/tests/test_gate.py` bằng bản v5 (G5 chênh lệch base–head; `--accept-scan` nhiều quy tắc; G4 cảnh báo ANSI; G11 `tools/tests` chênh lệch) (thẻ đầy đủ) | — | DEC-0036 A7 | Đ3 (B3p5) |
| B3p5 | THÊM | — | `B3p5 \| tasks: TK-0066 \| after: B3p4` | — | DEC-0036 A7 | Đ3 |
| B3a0 | ĐỔI · `supersedes: B3a0 (DEC-0034)` | `after: B3p4, O3.6` | `after: B3p5, O3.6` | — | DEC-0036 A7 | Đ3 |
| TK-0061 | ĐỔI · nhánh | `upgrade/` (bảng 1) | `task/`, không tăng VERSION: chỉ sửa `tools/`; C12 đòi VERSION khớp `harness/HARNESS.md` | — | DEC-0037 B8 | Đ3 |

Các dòng B2a, TK-0039, B3b, B3e đổi thứ tự so với P5, có `supersedes`, ghi vào DEC-0032. Các dòng TK-0060, TK-0059, TK-0061, B1b3a, B1b4, B2a, B3a1, L5.1 thêm ở cửa sổ trước Bước 2, ghi vào DEC-0033. Các dòng TK-0062…TK-0065, O3.6, TK-0061 (batch), B3a, B3a2, O2.1 (cổng), O2.4 thêm ở cửa sổ trước Bước 3, ghi vào DEC-0034. Các dòng TK-0066, B3p5, B3a0 (ĐỔI) ghi vào DEC-0036.


## Bảng truy vết E27–E43

Đối chiếu nháp P6 (E→task) và SAI LỆCH 3 / DEC-0032 mục 1. Cột **Bước đích** theo OWNER: E29/E38/E40 → Bước 3; E27/E28/E30/E31 → Bước 4. Các mã ACCEPTED gán task ngay: theo bảng delta.

| Mã | Nghĩa rút gọn | Trạng thái P6d | Task / ghi chú | Bước đích |
| --- | --- | --- | --- | --- |
| E27 | Vai con ghi file + 1 dòng | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0049 (khi viết thẻ B4) | Bước 4 |
| E28 | Độ sâu đọc frontmatter | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0049 (DEC-0065 B6) | Bước 4 |
| E29 | Vùng AUTO + state validate (không sync ghi) | ACCEPTED — gán khi viết thẻ đầu Bước | Thẻ Bước 3 (cùng state validate); marker AUTO không kiểm ở TK-0040 | Bước 3 |
| E30 | Template checkpoint + đo CS4 (không script 50/70) | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0038 (CS4), TK-0049 | Bước 4 |
| E31 | Ba lý do tách việc (không ngưỡng free) | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0049 | Bước 4 |
| E32 | Ước lượng token hiệu chỉnh | DEFERRED Đợt 2 | — | Đợt 2 |
| E33 | Phủ DoD bằng test | ACCEPTED | TK-0059 (bộ kiểm); phần checker PLAN_GO → Đợt 2 | Bước 3 |
| E34 | Thang tier / max_escalations | DEFERRED Đợt 2 | — | Đợt 2 |
| E35 | Enum lớp lỗi + HTTP | Một phần Đợt 1 / DEFERRED | Enum Đợt 1 qua TK-0055; HTTP → Đợt 2 | Bước 3 / Đợt 2 |
| E36 | exit_codes.json + mã 66 | ACCEPTED | TK-0055 | Bước 3 |
| E37 | ON_CRASH bắt buộc trên hook | ACCEPTED | TK-0055 (quy ước), TK-0045 (hook) | Bước 3 |
| E38 | Casefold secret names + sổ append-only | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0046, TK-0044 | Bước 3 |
| E39 | Injection/base64 warn trên `.md` PR | ACCEPTED | TK-0056 | Bước 3 |
| E40 | self_check schema + CLAIM_MISMATCH | ACCEPTED — gán khi viết thẻ đầu Bước | TK-0042, TK-0043 | Bước 3 |
| E41 | Verifier ngược REVIEWER | DEFERRED Đợt 2 | — | Đợt 2 |
| E42 | Node Repair / gap YAML | DEFERRED Đợt 2/4 | — | Đợt 2 |
| E43 | Ruleset JSON+script; runner guard; cắt list; ratchet | ACCEPTED một phần | TK-0059 (bộ kiểm); TK-0054 ruleset HOÃN Đợt 2 | Bước 3 / Đợt 2 |

---

## 1. Bảng tổng task (chỉ WORKER/LEAD-repo)

| TK | Bước | Nhánh | Hạng | Người nhận (đề xuất) | REVIEWER (đề xuất) | W-ID file | depends_on | Batch | Token |
|---|---|---|---|---|---|---|---|---|---|
| TK-0036 | Đ0 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [] | B0a | nhẹ |
| TK-0037 | Đ0 | lead/ | T1 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0036] | B0b | nhẹ |
| TK-0038 | Đ1 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: xai/grok-4.5) | W1 | [TK-0037] | B1a | nhẹ |
| TK-0053 | Đ1 | lead/ | T1 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0038] | B1b | nhẹ–vừa |
| TK-0057 | Đ1 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0053] | B1b2 | nhẹ |
| TK-0058 | Đ1 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: xai/grok-4.5) | W1 | [TK-0057] | B1b3 | nhẹ |
| TK-0060 | Đ1 | lead/ | T1 | LEAD soạn; WORKER thực thi git (chọn theo DEC-0033) | REVIEWER khác họ người soạn và người thực thi | W1 | [TK-0058] | B1b3a | nhẹ–vừa |
| TK-0059 | Đ1 | task/ | T1 | WORKER (chọn theo DEC-0033) | Cổng máy (không chạm 🔒) | W1 | [TK-0060] | B1b4 | nhẹ |
| TK-0039 | Đ2 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0059] | B2a | nhẹ |
| TK-0040 | Đ2 | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: xai/grok-4.5) | W2 | [TK-0039] | B2b | nhẹ |
| TK-0041 | Đ2 | upgrade/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0040] | B2c | nhẹ–vừa |
| TK-0062 | Đ3 | task/ | T1 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0034) | W1 | [TK-0041] | B3p1 | nhẹ |
| TK-0063 | Đ3 | task/ | T1 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0034) | W1 | [TK-0062] | B3p2 | nhẹ |
| TK-0064 | Đ3 | task/ | T1 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0034) | W1 | [TK-0063] | B3p3 | nhẹ |
| TK-0065 | Đ3 | task/ | T2 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0034) | W1 | [TK-0064] | B3p4 | nhẹ–vừa |
| TK-0066 | Đ3 | task/ | T1 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0036) | W1 | [TK-0065] | B3p5 | nhẹ |
| TK-0061 | Đ3 | task/ | T2 | WORKER (chọn theo DEC-0033) | REVIEWER (chọn theo DEC-0034) | W1 | [TK-0065] | B3a0 | vừa |
| TK-0042 | Đ3a | upgrade/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0061] | B3a | vừa |
| TK-0055 | Đ3 | upgrade/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0042] | B3a2 | vừa |
| TK-0043 | Đ3 | task/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0055] | B3b | nặng |
| TK-0044 | Đ3 | task/ | T2 | WORKER (đề xuất: cx/gpt-6.1-terra) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W2 | [TK-0043] | B3c | vừa–nặng |
| TK-0045 | Đ3 | task/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0044] | B3d | nặng |
| TK-0073 | Đ3 | task/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0045] | B3d2 | vừa |
| TK-0074 | Đ3 | task/ 🔒 | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0073] | B3d3 | vừa |
| TK-0046 | Đ3b | upgrade/ | T2 | WORKER (đề xuất: cx/gpt-6.1-terra) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W2 | [TK-0074] | B3e | vừa |
| TK-0047 | Đ3-C9 | task/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0046] | B3f | vừa–nặng |
| TK-0048 | Đ4-A | task/ | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0047] | B4a | vừa (hủy, DEC-0067) |
| TK-0079 | Đ4-A | task/ | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0047] | B4a | vừa |
| TK-0077 | Đ4-A | task/ | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0079] | B4a2 | vừa |
| TK-0080 | Đ4-A | task/ 🔒 | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0077] | B4a3 | nhẹ |
| TK-0081 | Đ4-A | task/ 🔒 | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0080] | B4a4 | nhẹ |
| TK-0082 | Đ4-A | task/ 🔒 | T2 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W1 | [TK-0081] | B4a5 | nhẹ |
| TK-0049 | Đ4-B | upgrade/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: xai/grok-4.5) | W2 | [TK-0079, TK-0077, TK-0080, TK-0081, TK-0082] | B4b | vừa |
| TK-0050 | Đ4-C | task/ | T2 | WORKER (đề xuất: xai/grok-4.5) | REVIEWER (đề xuất: ag/gemini-3.8-flash) | W1 | [TK-0049] | B4c | nặng |
| TK-0051 | Đ5-A | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: cx/gpt-6.1-terra) | W2 | [TK-0050, TK-0086] | B5a | nhẹ |
| TK-0052 | Đ5-B | lead/ | T1 | WORKER (đề xuất: ag/gemini-3.8-flash) `Q-GEMINI-TIER` | REVIEWER (đề xuất: xai/grok-4.5) | W1 | [TK-0051] | B5b | nhẹ–vừa |

Đ5-C: cổng OWNER — không cấp TK. **TK-0054 HOÃN Đợt 2** (không cấp mã trong P6d).

**Tỉ lệ Gemini:** không gắn cứng. Mỗi lượt giao ghi `SO_GIAO_VIEC.md`; cột “thực nhận” là nguồn tính ~50% WORKER Gemini và LEAD 2:1.

Thẻ YAML đầy đủ trong mục 4 cho B1b–Bước 2 (Q-E) và TK-0062…TK-0065 của cửa sổ trước Bước 3 (DEC-0034). Thẻ Bước 3 còn lại viết ở PR Planning P3b (O3.6).

---

## 2. Đồ thị batch


<!-- code:text -->
    ## CYC-08 batches (P6d)
    - B1a | tasks: TK-0038 | after: B0b
    - B1b | tasks: TK-0053 | after: B1a, L1.1
    - B1b2 | tasks: TK-0057 | after: B1b
    - B1b3 | tasks: TK-0058 | after: B1b2
    - B1b3a | tasks: TK-0060 | after: B1b3
    - B1b4 | tasks: TK-0059 | after: B1b3a
    - B2a | tasks: TK-0039 | after: B1b4
    - B2b | tasks: TK-0040 | after: B2a
    - B2c | tasks: TK-0041 | after: B2b
    - B3p1 | tasks: TK-0062 | after: B2c
    - B3p2 | tasks: TK-0063 | after: B3p1
    - B3p3 | tasks: TK-0064 | after: B3p2
    - B3p4 | tasks: TK-0065 | after: B3p3
    - B3p5 | tasks: TK-0066 | after: B3p4
    - B3a0 | tasks: TK-0061 | after: B3p5, O3.6
    - B3a | tasks: TK-0042 | after: B3a0
    - B3a2 | tasks: TK-0055 | after: B3a
    - B3b | tasks: TK-0043 | after: B3a2
    - B3c | tasks: TK-0044 | after: B3b
    - B3d | tasks: TK-0045 | after: B3c, O3.1
    - B3d2 | tasks: TK-0073 | after: B3d
    - B3d3 | tasks: TK-0074 | after: B3d2
    - B3e | tasks: TK-0046 | after: B3d3
    - B3f | tasks: TK-0047 | after: B3e
    - B4a | tasks: TK-0079 | after: B3f
    - B4a2 | tasks: TK-0077 | after: B4a
    - B4a3 | tasks: TK-0080 | after: B4a2
    - B4a4 | tasks: TK-0081 | after: B4a3
    - B4a5 | tasks: TK-0082 | after: B4a4
    - B4b | tasks: TK-0049 | after: B4a5
    - B4c | tasks: TK-0050 | after: B4b
    - B4c1 | tasks: TK-0086 | after: B4c
    - B4c2 | tasks: TK-0087 | after: B4c
    - B5a | tasks: TK-0051 | after: B4c1
    - B5b | tasks: TK-0052 | after: B5a
<!-- /code:text -->

Một chuỗi thẳng từ B1b tới B5b; O-task chen ở B1b (L1.1), B3a0 (O3.6, PR thẻ Bước 3) và B3d (O3.1).


<!-- code:mermaid -->
    flowchart TB
      B1a[B1a TK-0038] --> B1b[B1b TK-0053]
      L11((L1.1)) --> B1b
      B1b --> B1b2[B1b2 TK-0057] --> B1b3[B1b3 TK-0058]
      B1b3 --> B1b3a[B1b3a TK-0060] --> B1b4[B1b4 TK-0059] --> B2a[B2a TK-0039] --> B2b[B2b TK-0040] --> B2c[B2c TK-0041]
      B2c --> B3p1[B3p1 TK-0062] --> B3p2[B3p2 TK-0063] --> B3p3[B3p3 TK-0064] --> B3p4[B3p4 TK-0065]
      B3p4 --> B3p5[B3p5 TK-0066] --> O36((O3.6)) --> B3a0[B3a0 TK-0061]
      B3a0 --> B3a[B3a TK-0042] --> B3a2[B3a2 TK-0055]
      B3a2 --> B3b[B3b TK-0043] --> B3c[B3c TK-0044] --> B3d[B3d TK-0045]
      O31((O3.1)) --> B3d
      B3d --> B3d2[B3d2 TK-0073] --> B3d3[B3d3 TK-0074] --> B3e[B3e TK-0046] --> B3f[B3f TK-0047]
      B3f --> B4a[B4a TK-0079] --> B4a2[B4a2 TK-0077] --> B4a3[B4a3 TK-0080] --> B4a4[B4a4 TK-0081]
      B4a4 --> B4a5[B4a5 TK-0082] --> B4b[B4b TK-0049] --> B4c[B4c TK-0050]
      B4c --> B4c1[B4c1 TK-0086] --> B5a[B5a TK-0051] --> B5b[B5b TK-0052]
      B4c --> B4c2[B4c2 TK-0087]
<!-- /code:mermaid -->

---

## 3. Bảng OWNER / LEAD (không cấp TK)

| Mã | Ai | Việc | Đầu vào (path) | Đầu ra | Cổng trước |
|---|---|---|---|---|---|
| O0.1 | OWNER | Xác nhận PR #37 CLOSED | GitHub PR 37 | Ghi nhận trong STATE sau TK-0037 | — |
| O0.2 | OWNER | Chốt E15 | `05_memory/upstream/00_tong_quan_upstream.md` (sau TK-0036) | Trạng thái E15 trên H0 qua TK-0037 | Trước ACCEPTED E15 |
| O0.3 | OWNER | Chốt E14: tách tài khoản tác tử và OWNER | `OWNER_TRA_LOI.md`; H0; `04_control/risks/RSK-0004_agent-tag-and-merge-bypass.md` | E14=tách; cập nhật RSK-0004 qua TK-0037 | Trước O1.* |
| O0.4 | OWNER | Chốt 5 quyết định chặn | `KE_HOACH_KAIZEN.md` Bước 0 | YES/NO từng ý | Trước TK-0037 DEC |
| O0.5 | OWNER | Merge PR lead TK-0036 | PR | main có H0–H4 | — |
| O0.6 | OWNER | Merge PR lead TK-0037 | PR | DSC+DEC+STATE+RSK-0004 trên main | Sau O0.2–O0.4 |
| L0.1 | LEAD | Probe agent-tools toàn bộ chuỗi ở mục 2 của `MODEL_LINH_HOAT.md`; ghi kết quả/actual và hình thành POOL theo mục 3 | 9Router; `04_control/MODEL_CATALOG.md` | Probe đủ chuỗi; POOL có thể dùng cho lượt giao đầu | Trước TK-0036; đủ ít nhất một WORKER và một REVIEWER khác họ trong POOL |
| O1.1 | OWNER | Bật ruleset nhánh; bypass chỉ OWNER | GitHub rulesets; E14=tách | Bảo vệ nhánh bật, tác tử không bypass | E14 đã chốt |
| O1.2 | OWNER | Bật luật thẻ; chỉ OWNER bypass | GitHub rulesets; E14=tách | Luật thẻ bật, bypass chỉ OWNER | E14 đã chốt |
| O1.3 | OWNER | Kiểm quyền collaborator/token của tài khoản tác tử riêng; không tạo tài khoản mới | GitHub collaborator/access settings | Quyền tối thiểu cần thiết đã xác nhận | E14=tách |
| O1.4 | OWNER | Bật secret scanning và push protection | GitHub settings | Cả hai bật | Trước L1.1 |
| L1.1 | LEAD | Chạy 3 phiên chuẩn × 2; thu usage theo vai; chụp môi trường **local only** | `03_output/CYC-08/checks/baseline_session_spec.md` (sau TK-0038) | Artifact local (không commit path máy/secret) | TK-0038 merged; O1.1–O1.4 hoàn tất |
| O1.5 | OWNER | Xác nhận baseline + điểm đo | Bảng local L1.1 | Đồng ý dùng cho Đ5 | Trước Bước 2 kết luận nền |
| O2.1 | OWNER | Chốt nhóm E B3 + cột Thay | H0 | Trạng thái E | Đã chốt 2026-11-24 (trước TK-0040); nội dung DEC-0034 |
| O2.4 | OWNER | Chốt dòng REVIEW_SECTION_9 gộp vào HARNESS mục 9 + VERSION mới | QUYET_DINH_OWNER_CUA_SO_B3 | Dòng 1–3; VERSION 1.0.2 | Trước TK-0041 (đã chốt) |
| O2.2 | OWNER | Chốt đúng 5 DEC retire (mặc định đề xuất dưới) + đích ACTIVE | Q5 | Danh sách khóa | Trước TK-0039 |
| O2.3 | OWNER | Merge TK-0039, TK-0040, TK-0041 tuần tự (3 merge) | PR | Bước 2 xong | — |
| O3.1 | OWNER | Lệnh trực tiếp cho PR chạm `.github/` | PREFLIGHT / chat | Lệnh văn bản | **Trước mở PR TK-0045** |
| O3.2 | OWNER | Chốt mẫu warn&gt;20% (Q7); chấp nhận C9 cuối B3 (Q13) | — | Số PR mẫu; YES C9 | Trước đóng B3 |
| O3.3 | OWNER | 6 merge B3: TK-0042…TK-0047 | PR | C9 trên main | Trước B4 |
| L4.0 | LEAD | Xác nhận C9 PASS trên main sau TK-0047 | CI/validate | Ghi nhận | Trước giao TK-0079 |
| O4.1 | OWNER | 4 merge TK-0048, TK-0077, TK-0049, TK-0050 | PR | B4 xong | — |
| L5.1 | LEAD | Đo theo cặp (DEC-0033 mục B): 3×2 trên khung @ `7ad7aa6` và 3×2 trên khung sau TK-0050, cùng cặp model; artifact local | `baseline_session_spec.md`; điểm đo B1 | Artifact local remasure | TK-0050 merged |
| O5.1 | OWNER | Xác nhận bảng đối chứng so được | Sau TK-0051 | YES/NO | — |
| O5.2–O5.3 | OWNER | Đ5-C: duyệt Kaizen 2; nhóm E về mẹ; CI required; điểm dừng &lt;15% token LEAD | TK-0052 outputs | Đóng Đợt 1 | — |
| O3.4 | OWNER | chạy `git config core.hooksPath tools/hooks` trên máy chạy tác tử | Sau khi TK-0056 merge | Hook pre-push chạy được trên máy tác tử | Sau TK-0056 merge |
| O3.5 | OWNER | merge TK-0059, TK-0055, TK-0056 | Trước B3f | Ba task trên main | Trước B3f |
| O3.6 | OWNER | merge PR Planning P3b (thẻ YAML Bước 3) | PR `lead/` | Thẻ TK-0061, TK-0042…0047, TK-0055, TK-0056 trên main | Sau B3p4, trước B3a0 |


---

## 4. Task đủ trường `task.schema.json`

Chu kỳ: `CYC-08`. `origin` sau TK-0037: `DEC-0031`.

### TK-0036 — H0–H4 DỰ THẢO

```yaml
schema: 1
id: TK-0036
cycle: CYC-08
origin: "01_plan/PLAN.md#CYC_08"
assignee: W1
goal: "Copy H0-H4 tu SHARED vao 05_memory/upstream o trang thai DU THAO de co SHA"
write_scope:
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 05_memory/upstream/01_brainstorm_va_tra_cuu_ngoai.md
  - 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  - 05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md
  - 05_memory/upstream/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md
constraints:
  - "Chi van ban DU THAO; khong ghi ACCEPTED/REJECTED cho E"
  - "Khong secret, token, duong dan may ca nhan"
  - "Q1: path 05_memory/upstream/ da duoc OWNER chap nhan truoc khi giao"
inputs:
  - "<SHARED>/00_tong_quan_upstream.md"
  - "<SHARED>/01_brainstorm_va_tra_cuu_ngoai.md"
  - "<SHARED>/02_quyen_worker_va_phong_thu_injection.md"
  - "<SHARED>/03_ha_tang_context_va_dieu_phoi_loop.md"
  - "<SHARED>/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md"
read_also:
  - "KE_HOACH_KAIZEN.md"
  - "harness/MAIN_PROTECTION.md"
line_budget: 400
verify: "python -m pytest -q --tb=line tools/tests"
done_when:
  - "Nam file write_scope ton tai tren nhanh lead/"
  - "Moi file mang nhan DU THAO; khong co credential"
size: "1 session · 5 files · copy+label"
depends_on: []
fixes: ""
```
- Nhánh: `lead/kaizen-h0-h4` · Outputs = write_scope · Token: nhẹ · Điểm dừng: Q1 chưa YES

### TK-0037 — DSC + DEC Kaizen + STATE

```yaml
schema: 1
id: TK-0037
cycle: CYC-08
origin: "01_plan/PLAN.md#CYC_08"
assignee: W1
goal: "Tao DSC E1-E26, DEC-0031 Kaizen, cap nhat STATE va RSK-0004 theo E14=tach tai khoan sau khi OWNER chot E15 va 5 quyet dinh chan"
write_scope:
  - 05_memory/discussions/2026/DSC-20261121-kzn1.md
  - 04_control/decisions/DEC-0031_kaizen-dot1.md
  - 04_control/STATE.md
  - 04_control/risks/RSK-0004_agent-tag-and-merge-bypass.md
constraints:
  - "Khong mo PR truoc O0.2 O0.3 O0.4 DONE"
  - "DSC path co dinh DSC-20261121-kzn1.md; khong placeholder"
  - "Mot PR lead/; khong chinh H0-H4 (da o TK-0036)"
inputs:
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 05_memory/upstream/01_brainstorm_va_tra_cuu_ngoai.md
  - 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  - 05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md
  - 05_memory/upstream/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md
  - 04_control/STATE.md
  - 04_control/risks/RSK-0004_agent-tag-and-merge-bypass.md
read_also:
  - "harness/templates/discussion.md"
  - "harness/templates/decision.md"
  - "harness/rules/LEAD.md"
line_budget: 200
verify: "python -m pytest -q --tb=line tools/tests"
done_when:
  - "DSC-20261121-kzn1.md co du su kien E1-E26"
  - "DEC-0031 ACTIVE; DSC co dong ACCEPTED tuong ung cho E14 E15 neu OWNER chap"
  - "STATE muc 3-4 phan anh Kaizen Dot1; PR37 CLOSED duoc ghi nhan"
  - "RSK-0004 ghi nhan E14=tach; giu OPEN toi khi OWNER xac nhan ruleset va quyen thuc te"
size: "1 session · 4 files"
depends_on: [TK-0036]
fixes: ""
```
- Outputs: 4 path write_scope · Merge: O0.6 · Điểm dừng: thiếu chốt OWNER

### TK-0038 — Đóng băng đặc tả 3 phiên chuẩn

```yaml
schema: 1
id: TK-0038
cycle: CYC-08
origin: "DEC-0031"
assignee: W1
goal: "Ghi neo diem do token va bo 3 phien chuan co dinh vao file checks CYC-08"
write_scope:
  - 03_output/CYC-08/checks/baseline_session_spec.md
constraints:
  - "Khong chay phien trong task nay; L1.1 chay sau"
  - "Khong ghi secret; khong duong dan thu muc user"
  - "Khong doi diem do/model/tuyen chuan tu day toi het Buoc 5"
inputs:
  - 04_control/STATE.md
  - 04_control/MODEL_CATALOG.md
read_also:
  - "KE_HOACH_KAIZEN.md"
line_budget: 120
verify: "python -m pytest -q --tb=line tools/tests"
done_when:
  - "baseline_session_spec.md mo ta relay/9Router/diem usage va 3 phien (input, route, model ky vong, provider version)"
  - "Du de L1.1 va L5.1 chay lai"
size: "1 session · 1 file"
depends_on: [TK-0037]
fixes: ""
```


Chung cho 6 thẻ: `tools/verify_doc_artifact.py` và `tools/validate_task_schema.py` chưa có trên main → constraint "verify chạy bằng bản cục bộ tới khi task Q-I (TK-0059) merge". Nhánh: TK-0053/0057/0058/0039/0040 `lead/`, TK-0041 `upgrade/` (ghi ngoài YAML vì schema không có khóa `branch`).

### TK-0053 — B1b · `lead/`

```yaml
schema: 1
id: TK-0053
cycle: CYC-08
origin: DEC-0031
assignee: W1
goal: Cap nhat 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md len P6d (delta tren P5); tao 05_memory/discussions/2026/DSC-20261123-gsd1.md va 04_control/decisions/DEC-0032_gsd-dot1.md; cap nhat 04_control/STATE.md
write_scope:
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  - 05_memory/discussions/2026/DSC-20261123-gsd1.md
  - 04_control/decisions/DEC-0032_gsd-dot1.md
  - 04_control/STATE.md
constraints:
  - "CAM mo PR truoc khi L1.1 xong (Q-H)"
  - "Giu nguyen phan P5 khong doi; chi ap bang delta cua goi HANDOFF_P6D"
  - "Khong sua DEC-0031"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  - 04_control/decisions/DEC-0031_kaizen-dot1.md
  - 04_control/STATE.md
  - 03_output/CYC-08/checks/baseline_session_spec.md
read_also:
  - harness/rules/LEAD.md
  - harness/templates/decision.md
line_budget: 300
verify: >-
  python tools/verify_doc_artifact.py 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md --contains "P6d" --heading "Bảng delta"
  && python tools/validate_task_schema.py 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md --schema harness/schemas/task.schema.json --known-ids 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  && python tools/verify_doc_artifact.py 04_control/decisions/DEC-0032_gsd-dot1.md --contains "DEC-0032" --contains "ACCEPTED"
  && python tools/verify_doc_artifact.py 05_memory/discussions/2026/DSC-20261123-gsd1.md --contains "Q-A" --contains "Q-B" --contains "Q-C" --contains "Q-D" --contains "Q-E" --contains "Q-F" --contains "Q-G" --contains "Q-H" --contains "Q-I" --contains "Q-OWNER-B3"
  && python tools/verify_doc_artifact.py 04_control/STATE.md --contains "DEC-0032"
done_when:
  - "SRC-0003 co chuoi P6d va muc Bang delta (--contains P6d, --heading)"
  - "The trong SRC-0003 qua validate_task_schema ma 0, tru loi da biet (validate_task_schema)"
  - "DEC-0032 co ma DEC-0032 va trang thai ACCEPTED (--contains x2)"
  - "DSC ghi du Q-A Q-B Q-C Q-D Q-E Q-F Q-G Q-H Q-I va Q-OWNER-B3 (--contains x10)"
  - "STATE nhac DEC-0032 (--contains)"
  - "Noi dung DEC-0032 dung muc 5.8 cua goi (kiem o cong REVIEWER)"
size: "1 session · 4 files"
depends_on:
  - TK-0038
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0057 — B1b2 · `lead/`

```yaml
schema: 1
id: TK-0057
cycle: CYC-08
origin: DEC-0031
assignee: W1
goal: Nap 06_sources/KE_HOACH_KAIZEN_DOT_1.md va cap nhat 05_memory/upstream 00 01 03 04 tu ban da sanitize, scan ALLOW
write_scope:
  - 06_sources/KE_HOACH_KAIZEN_DOT_1.md
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 05_memory/upstream/01_brainstorm_va_tra_cuu_ngoai.md
  - 05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md
  - 05_memory/upstream/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md
constraints:
  - "Chi chep file khi tools/scan.py tra ALLOW; nguon QUARANTINE thi BLOCKED kem QUESTION"
  - "LEAD dien sha256 cua 5 ban sanitize vao lenh verify truoc khi giao"
  - "Bo file khong doi so voi repo (so sha256) khoi commit"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
read_also:
  - tools/scan.py
  - harness/rules/WORKER.md
line_budget: 150
verify: >-
  python tools/verify_doc_artifact.py 06_sources/KE_HOACH_KAIZEN_DOT_1.md 05_memory/upstream/00_tong_quan_upstream.md
  05_memory/upstream/01_brainstorm_va_tra_cuu_ngoai.md 05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md
  05_memory/upstream/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md --no-links
  --sha256 06_sources/KE_HOACH_KAIZEN_DOT_1.md=SHA_KH --sha256 05_memory/upstream/00_tong_quan_upstream.md=SHA_00
  --sha256 05_memory/upstream/01_brainstorm_va_tra_cuu_ngoai.md=SHA_01 --sha256 05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md=SHA_03
  --sha256 05_memory/upstream/04_nhat_ky_kiem_toan_va_quan_tri_van_hanh.md=SHA_04
done_when:
  - "Nam file ton tai, UTF-8, khong bi mat hay duong dan may (kiem mac dinh cua verify_doc_artifact)"
  - "Moi file trung sha256 ban sanitize (--sha256 tung file)"
  - "Moi file scan ALLOW (kiem o cong REVIEWER)"
size: "1 session · 5 files"
depends_on:
  - TK-0053
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0058 — B1b3 · `lead/`

```yaml
schema: 1
id: TK-0058
cycle: CYC-08
origin: DEC-0031
assignee: W1
goal: Nap 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md va 06_sources/SRC-0007 SRC-0008 SRC-0009 tu ban da sanitize; cap nhat 06_sources/README.md
write_scope:
  - 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  - 06_sources/SRC-0007_phuong-an-tich-hop-gsd-dot1.md
  - 06_sources/SRC-0008_gsd-core-de-xuat-kaizen.md
  - 06_sources/SRC-0009_readme-goi-kaizen.md
  - 06_sources/README.md
constraints:
  - "Chi chep file khi tools/scan.py tra ALLOW; nguon QUARANTINE thi BLOCKED kem QUESTION; khong bo path im lang"
  - "LEAD dien sha256 cua 4 ban sanitize vao lenh verify truoc khi giao"
  - "Ghi NOTICE MIT neu noi dung phai sinh tu GSD Core"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  - 06_sources/README.md
read_also:
  - tools/scan.py
line_budget: 150
verify: >-
  python tools/verify_doc_artifact.py 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  06_sources/SRC-0007_phuong-an-tich-hop-gsd-dot1.md 06_sources/SRC-0008_gsd-core-de-xuat-kaizen.md
  06_sources/SRC-0009_readme-goi-kaizen.md --no-links
  --sha256 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md=SHA_02
  --sha256 06_sources/SRC-0007_phuong-an-tich-hop-gsd-dot1.md=SHA_07 --sha256 06_sources/SRC-0008_gsd-core-de-xuat-kaizen.md=SHA_08
  --sha256 06_sources/SRC-0009_readme-goi-kaizen.md=SHA_09
  && python tools/verify_doc_artifact.py 06_sources/README.md --contains "SRC-0007" --contains "SRC-0008" --contains "SRC-0009"
done_when:
  - "Bon file nap ton tai, UTF-8, khong bi mat hay duong dan may (kiem mac dinh)"
  - "Bon file nap trung sha256 ban sanitize (--sha256 tung file)"
  - "06_sources/README.md liet ke SRC-0007 SRC-0008 SRC-0009 (--contains x3)"
  - "Khong file QUARANTINE nao trong commit (kiem o cong REVIEWER)"
size: "1 session · 5 files"
depends_on:
  - TK-0057
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0060 — B1b3a · `lead/`

PREFLIGHT: 5/5 đạt (nguồn theo mục lục; 5 path; scan nguồn ALLOW; công cụ bản cục bộ, test OK; verify chạy được trên checkout sạch sau khi bản nháp vào nhánh).

```yaml
schema: 1
id: TK-0060
cycle: CYC-08
origin: DEC-0032
assignee: W1
goal: Cua so thay doi truoc Buoc 2 - tao DEC-0033, ghi de STATE, them dong E44 ACCEPTED vao DSC-20261121-kzn1, ap delta SRC-0003, chuyen DEC-0018 vao superseded
write_scope:
  - 04_control/decisions/DEC-0033_e44-cua-so-buoc2.md
  - 05_memory/discussions/2026/DSC-20261121-kzn1.md
  - 04_control/STATE.md
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  - 04_control/decisions/superseded/DEC-0018_model-selection-per-assignment.md
constraints:
  - "Lenh truc tiep OWNER 2026-11-24 cho vung khoa 04_control/decisions/ va 06_sources/; touched_protected: yes"
  - "WORKER chep nguyen van ban nhap cua LEAD; khong sua noi dung; doi ten DEC-0018 bang git mv (tinh 1 path)"
  - "Khong sua harness/; khong rut STATE muc 3"
  - "DSC va DEC-0018 chi them dong"
  - "verify chay bang ban cuc bo toi khi TK-0059 merge"
inputs:
  - 04_control/STATE.md
  - 05_memory/discussions/2026/DSC-20261121-kzn1.md
  - 04_control/decisions/DEC-0018_model-selection-per-assignment.md
read_also:
  - harness/schemas/decision.schema.json
  - harness/schemas/STATUS_GRAMMAR.md
line_budget: 200
verify: >-
  python tools/verify_doc_artifact.py 04_control/decisions/DEC-0033_e44-cua-so-buoc2.md
  05_memory/discussions/2026/DSC-20261121-kzn1.md 04_control/STATE.md
  06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  04_control/decisions/superseded/DEC-0018_model-selection-per-assignment.md --no-links
  && python tools/verify_doc_artifact.py 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md --contains "7ad7aa6" --contains "DEC-0033" --contains "TK-0060"
  && python tools/verify_doc_artifact.py 05_memory/discussions/2026/DSC-20261121-kzn1.md --contains "E44 ACCEPTED → DEC-0033" --append-only-vs origin/main
done_when:
  - "Nam file ton tai, UTF-8, khong bi mat hay duong dan may (kiem mac dinh)"
  - "Nam file trung sha256 ban nhap cua LEAD (cong may)"
  - "DEC-0033 qua jsonschema decision.schema.json; dong Status khop STATUS_GRAMMAR (kiem o cong REVIEWER)"
  - "DEC-0018 nam o superseded/ voi dong SUPERSEDED_BY DEC-0033"
  - "scan.py tra ALLOW cho ca nam file"
size: "1 session · 5 files"
depends_on:
  - TK-0058
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0059 — B1b4 · `task/` (thu hẹp theo DEC-0033)

```yaml
schema: 1
id: TK-0059
cycle: CYC-08
origin: DEC-0033
assignee: W1
goal: Dua nguyen trang verify_doc_artifact.py, validate_task_schema.py, usage_9router.py va 2 file test vao tools/ de verify Buoc 2 chay duoc tren checkout sach
write_scope:
  - tools/verify_doc_artifact.py
  - tools/validate_task_schema.py
  - tools/usage_9router.py
  - tools/tests/test_verify_doc_artifact.py
  - tools/tests/test_validate_task_schema.py
constraints:
  - "Chep nguyen van tu ban cuc bo theo muc luc; ba script khong sua mot dong nao"
  - "Moi file test chi sua dung dong sys.path: bo phan noi them thu muc tools (test nam trong tools/tests)"
  - "verify_doc_artifact bao duong dan may trong usage_9router.py thi dung, bao OWNER, khong sua script"
  - "Khong cham vung khoa; khong them phu thuoc moi"
inputs:
  - tools/scan.py
read_also:
  - tools/README.md
line_budget: 10
verify: >-
  python tools/verify_doc_artifact.py tools/verify_doc_artifact.py tools/validate_task_schema.py tools/usage_9router.py
  tools/tests/test_verify_doc_artifact.py tools/tests/test_validate_task_schema.py --no-links
  --sha256 tools/verify_doc_artifact.py=3472fb9dd453ed05fd02b40b3575803c670c436b7c8e0828bb93295cdf781129
  --sha256 tools/validate_task_schema.py=83fe4cb554de31f7a7cee4dc299c65cb749047d1da692bdc1e3f68cbf3444b61
  --sha256 tools/usage_9router.py=86818ce2b0f2d91928b5f149a9e2649d4f6cf5262366829cdaef039122deb7f5
  && python -m pytest -q tools/tests/test_verify_doc_artifact.py tools/tests/test_validate_task_schema.py
done_when:
  - "Ba script trung sha256 ban cuc bo (--sha256)"
  - "Hai file test chi khac ban cuc bo o dong sys.path; pytest 21 test dat"
  - "Khong duong dan may, khong token (kiem mac dinh)"
size: "1 session · 5 files"
depends_on:
  - TK-0060
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0039 — B2a · `lead/` (P5, chỉ đổi verify)

```yaml
schema: 1
id: TK-0039
cycle: CYC-08
origin: DEC-0031
assignee: W1
goal: Ghi RETIRED cho dung 5 DEC OWNER da chot (mac dinh 0007 0012 0014 0028 0029)
write_scope:
  - 04_control/decisions/DEC-0007_cyc-01-reviewer-claude.md
  - 04_control/decisions/DEC-0012_cyc-02-reviewer-gemini.md
  - 04_control/decisions/DEC-0014_cyc-02-pr20-not-a-review-round.md
  - 04_control/decisions/DEC-0028_tk-0018-source-handoff.md
  - 04_control/decisions/DEC-0029_split-tk-0033-session-detector.md
constraints:
  - "Chi 5 file trong write_scope; chuyen kho lanh neu can thi cung PR nhung khong them path ngoai 5 file status — neu bat buoc path superseded/, tach PR lead/ moi sau khi OWNER cap nhat Q14"
  - "O2.2 phai khoa dung 5 ma truoc khi giao; neu doi ma, cap nhat write_scope truoc Run"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - 04_control/STATE.md
  - 04_control/decisions/DEC-0007_cyc-01-reviewer-claude.md
  - 04_control/decisions/DEC-0012_cyc-02-reviewer-gemini.md
  - 04_control/decisions/DEC-0014_cyc-02-pr20-not-a-review-round.md
  - 04_control/decisions/DEC-0028_tk-0018-source-handoff.md
  - 04_control/decisions/DEC-0029_split-tk-0033-session-detector.md
read_also:
  - harness/rules/LEAD.md
line_budget: 150
verify: >-
  python tools/verify_doc_artifact.py 04_control/decisions/DEC-0007_cyc-01-reviewer-claude.md
  04_control/decisions/DEC-0012_cyc-02-reviewer-gemini.md 04_control/decisions/DEC-0014_cyc-02-pr20-not-a-review-round.md
  04_control/decisions/DEC-0028_tk-0018-source-handoff.md 04_control/decisions/DEC-0029_split-tk-0033-session-detector.md
  --regex "## Status \\(newest first\\)\\r?\\n- \\d{4}-\\d{2}-\\d{2} \\| RETIRED\\b"
  --append-only-vs origin/main
done_when:
  - "Moi DEC trong scope co dong trang thai moi nhat RETIRED (--regex Status newest first + RETIRED tren ca 5 file)"
  - "Nam file DEC chi append so voi origin/main (--append-only-vs)"
  - "Khong sua DEC ngoai danh sach (kiem o cong REVIEWER)"
size: "1 session · 5 files"
depends_on:
  - TK-0059
fixes: ""
```

### TK-0040 — B2b · `lead/` (P5, chỉ đổi verify)

```yaml
schema: 1
id: TK-0040
cycle: CYC-08
origin: DEC-0031
assignee: W2
goal: Them code catalog cho model Dot1 dang dung va DeepSeek/Nano UNQUALIFIED; rut STATE muc 3; cap nhat trang thai nhom E Buoc 3 tren H0
write_scope:
  - 04_control/MODEL_CATALOG.md
  - 04_control/STATE.md
  - 05_memory/upstream/00_tong_quan_upstream.md
constraints:
  - "Them/cap nhat code grok-4.5 (va alias xai/grok-4.5); dam bao gpt-6.1-terra va gemini-3.8-flash-n/alias con dung; them DeepSeek va Nvidia Nano o availability unconfirmed/UNQUALIFIED"
  - "Khong danh availability confirmed neu chua co ROUTE_CHECKS agent-tools OK moi; L0.1 la tien quyet ghi vao catalog khi co"
  - "Khong xoa muc catalog cu"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - 04_control/MODEL_CATALOG.md
  - 04_control/STATE.md
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 04_control/decisions/DEC-0007_cyc-01-reviewer-claude.md
read_also:
  - harness/MODEL_POLICY.md
  - harness/schemas/model_catalog.schema.json
line_budget: 250
verify: >-
  python tools/verify_doc_artifact.py 04_control/MODEL_CATALOG.md --contains "grok-4.5" --contains "gpt-6-luna" --contains "DeepSeek" --contains "Nano" --contains "UNQUALIFIED"
  --regex "code: \"grok-4\.5\"\n(?:\s+\w+: [^\n]*\n){0,3}?\s+group: grok\b"
  --regex "code: \"gpt-6-luna\"\n(?:\s+\w+: [^\n]*\n){0,3}?\s+group: gpt\b"
  && python tools/verify_doc_artifact.py 04_control/STATE.md --max-words 300
  && python tools/verify_doc_artifact.py 05_memory/upstream/00_tong_quan_upstream.md --regex "^- E2[0-6] \| "
done_when:
  - "Catalog co grok-4.5, gpt-6-luna, DeepSeek, Nvidia Nano (--contains x5)"
  - "grok-4.5 co group grok, gpt-6-luna co group gpt (--regex x2; DEC-0033 Consequences)"
  - "STATE <= 300 tu sau khi rut muc 3 (--max-words 300)"
  - "Terra/gemini alias khong gay SAME_MODEL sai (kiem o cong REVIEWER)"
  - "STATE muc 3 gon sau retire (kiem o cong REVIEWER; verify chi kiem file hop le)"
  - "H0 nhom E B3 co trang thai theo O2.1 (--regex dong E; doi chieu O2.1 o cong REVIEWER)"
size: "1 session · 3 files"
depends_on:
  - TK-0039
fixes: ""
```

### TK-0041 — B2c · `upgrade/` (P5, chỉ đổi verify)

```yaml
schema: 1
id: TK-0041
cycle: CYC-08
origin: DEC-0031
assignee: W1
goal: Gop harness muc 9 theo REVIEW_SECTION_9; tang VERSION khop HARNESS
write_scope:
  - harness/HARNESS.md
  - harness/rules/LEAD.md
  - harness/VERSION
  - harness/tools/README.md
constraints:
  - "Chi van ban khung; khong code script moi"
  - "Moi PR upgrade/ tang VERSION mot lan"
  - "verify chay bang ban cuc bo toi khi task Q-I (TK-0059) merge"
inputs:
  - harness/HARNESS.md
  - harness/rules/LEAD.md
  - harness/VERSION
  - harness/tools/README.md
read_also:
  - harness/tools/README.md#REVIEW_SECTION_9
line_budget: 300
verify: >-
  python tools/verify_doc_artifact.py harness/VERSION harness/HARNESS.md harness/rules/LEAD.md harness/tools/README.md
  && python tools/verify_doc_artifact.py harness/tools/README.md --heading "REVIEW_SECTION_9"
done_when:
  - "Bon file hop le UTF-8, khong bi mat, link khong gay (kiem mac dinh)"
  - "VERSION khop dong phien ban HARNESS (kiem o cong REVIEWER)"
  - "Muc 9 phan anh gop dong 1-3 OWNER da chon huong (kiem o cong REVIEWER)"
size: "1 session · 4 files"
depends_on:
  - TK-0040
fixes: ""
```


### TK-0062 — B3p1 · `task/`

```yaml
schema: 1
id: TK-0062
cycle: CYC-08
origin: DEC-0035
assignee: W1
goal: Chuyen 5 DEC RETIRED (0007, 0012, 0014, 0028, 0029) vao 04_control/decisions/superseded bang git mv, khong sua noi dung
write_scope:
  - 04_control/decisions/superseded/DEC-0007_cyc-01-reviewer-claude.md
  - 04_control/decisions/superseded/DEC-0012_cyc-02-reviewer-gemini.md
  - 04_control/decisions/superseded/DEC-0014_cyc-02-pr20-not-a-review-round.md
  - 04_control/decisions/superseded/DEC-0028_tk-0018-source-handoff.md
  - 04_control/decisions/superseded/DEC-0029_split-tk-0033-session-detector.md
constraints:
  - "Lenh OWNER L3 (QUYET_DINH_OWNER_CUA_SO_B3); touched_protected: yes"
  - "Chi git mv; khong sua mot dong noi dung; moi doi ten tinh 1 path (DEC-0033 E, Q7)"
  - "Temporary G1 gate exception per DEC-0035: verify gate.py SHA256 81385d9fa9b062a93b3d10e774304e64edd6a19b6b7604fa86b2f14fc07b8567; keep --base origin/main"
  - "Con tro theo ma (DEC-0007...) giu nguyen; con tro duong dan cu con trong tai lieu ACTIVE ngoai file run va the da xong thi dung, bao OWNER"
inputs:
  - 04_control/decisions/
read_also:
  - 04_control/decisions/DEC-0035_tk0062-gate-exception.md
  - harness/rules/LEAD.md
line_budget: 10
verify: >-
  python tools/verify_doc_artifact.py 04_control/decisions/superseded/DEC-0007_cyc-01-reviewer-claude.md 04_control/decisions/superseded/DEC-0012_cyc-02-reviewer-gemini.md 04_control/decisions/superseded/DEC-0014_cyc-02-pr20-not-a-review-round.md 04_control/decisions/superseded/DEC-0028_tk-0018-source-handoff.md 04_control/decisions/superseded/DEC-0029_split-tk-0033-session-detector.md --no-links --regex "## Status \(newest first\)\r?\n- \d{4}-\d{2}-\d{2} \| RETIRED\b"
  && python -c "import pathlib,sys;sys.exit(any(pathlib.Path(p).exists() for p in ['04_control/decisions/DEC-0007_cyc-01-reviewer-claude.md','04_control/decisions/DEC-0012_cyc-02-reviewer-gemini.md','04_control/decisions/DEC-0014_cyc-02-pr20-not-a-review-round.md','04_control/decisions/DEC-0028_tk-0018-source-handoff.md','04_control/decisions/DEC-0029_split-tk-0033-session-detector.md']))"
done_when:
  - "5 file nam o superseded/, Status moi nhat RETIRED (--regex)"
  - "Khong con file o duong dan cu (python -c)"
  - "gate.py G1: 5 rename, do giong >= 95%; noi dung khong doi"
size: "1 session · 5 files"
depends_on:
  - TK-0041
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0063 — B3p2 · `task/`

```yaml
schema: 1
id: TK-0063
cycle: CYC-08
origin: DEC-0035
assignee: W1
goal: DEC-0008 them dong Status RETIRED va chuyen vao 04_control/decisions/superseded
write_scope:
  - 04_control/decisions/superseded/DEC-0008_reviewer-outside-9router.md
constraints:
  - "Lenh OWNER L4; touched_protected: yes"
  - "Chi them dung 1 dong Status ngay duoi ## Status (newest first); khong sua dong khac; git mv tinh 1 path"
  - "Temporary G1 gate exception per DEC-0035: verify gate.py SHA256 81385d9fa9b062a93b3d10e774304e64edd6a19b6b7604fa86b2f14fc07b8567; keep --base origin/main"
  - "DEC-0008 dua tren DEC-0007 da RETIRED (DEC-0033 Consequences)"
inputs:
  - 04_control/decisions/DEC-0008_reviewer-outside-9router.md
read_also:
  - 04_control/decisions/DEC-0035_tk0062-gate-exception.md
  - harness/schemas/STATUS_GRAMMAR.md
line_budget: 5
verify: >-
  python tools/verify_doc_artifact.py 04_control/decisions/superseded/DEC-0008_reviewer-outside-9router.md --no-links --regex "## Status \(newest first\)\r?\n- \d{4}-\d{2}-\d{2} \| RETIRED\b"
  && python -c "import pathlib,sys;sys.exit(pathlib.Path('04_control/decisions/DEC-0008_reviewer-outside-9router.md').exists())"
done_when:
  - "DEC-0008 o superseded/, Status moi nhat RETIRED (--regex)"
  - "Chi them 1 dong so voi ban cu (gate.py G3 sau doi ten)"
size: "1 session · 1 file"
depends_on:
  - TK-0062
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0064 — B3p3 · `task/`

```yaml
schema: 1
id: TK-0064
cycle: CYC-08
origin: DEC-0035
assignee: W1
goal: Dua nguyen trang preflight_phieu.py, gate.py va 2 file test vao tools/ de cong may chay tu repo
write_scope:
  - tools/preflight_phieu.py
  - tools/gate.py
  - tools/tests/test_preflight_phieu.py
  - tools/tests/test_gate.py
constraints:
  - "Chep nguyen van ban v4 theo muc luc; hai script khong sua mot dong nao"
  - "Moi file test chi sua dung dong sys.path.insert: bo phan noi them thu muc tools (giong TK-0059)"
  - "Ghi file bang Python UTF-8, LF, khong BOM (F56)"
  - "Khong cham vung khoa; touched_protected: no"
inputs:
  - tools/scan.py
read_also:
  - tools/README.md
line_budget: 10
verify: >-
  python tools/verify_doc_artifact.py tools/preflight_phieu.py tools/gate.py tools/tests/test_preflight_phieu.py tools/tests/test_gate.py --no-links
  --sha256 tools/preflight_phieu.py=e7bda6bfb6aa865a52cf091d30783c70598ac49daae54229b4def9367287e64f
  --sha256 tools/gate.py=81385d9fa9b062a93b3d10e774304e64edd6a19b6b7604fa86b2f14fc07b8567
  && python -m pytest -q tools/tests/test_preflight_phieu.py tools/tests/test_gate.py
done_when:
  - "Hai script trung sha256 ban v4 (--sha256)"
  - "Hai file test chi khac ban v4 o dong sys.path; pytest 47 passed tren Windows"
size: "1 session · 4 files"
depends_on:
  - TK-0063
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0065 — B3p4 · `task/`

```yaml
schema: 1
id: TK-0065
cycle: CYC-08
origin: DEC-0035
assignee: W1
goal: Sua mau quet zone3_openai_token de khong bat ma ban ghi RSK-nnnn_ ma van BLOCK khoa sk- that (F48)
write_scope:
  - tools/scan_rules.json
  - tools/tests/test_scan_core.py
constraints:
  - "Mau moi (?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}; khong doi muc BLOCK, group, ten rule"
  - "Test duong: sk- cong 24 ky tu o dau dong, sau dau cach, sau dau =, sau dau _ van BLOCK; test am: chuoi RSK-0004 cong hau to dai ALLOW"
  - "Khong sua rule khac; khong sua scan.py; touched_protected: no"
inputs:
  - tools/scan_rules.json
  - tools/tests/test_scan_core.py
read_also:
  - tools/scan.py
line_budget: 60
verify: >-
  python -m pytest -q tools/tests/test_scan_core.py tools/tests/test_scan_adversarial.py tools/tests/test_scan_limits.py
  && python tools/scan.py 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
done_when:
  - "Toan bo test_scan_*.py dat; co test duong (4 vi tri) va test am RSK-0004"
  - "scan.py tren SRC-0003 ra ALLOW (het 3 hit F48)"
  - "Test duong khong bi yeu di: REVIEWER doi chieu tung vi tri (kiem o cong REVIEWER)"
size: "1 session · 2 files"
depends_on:
  - TK-0064
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0066 — B3p5 · `task/`

```yaml
schema: 1
id: TK-0066
cycle: CYC-08
origin: DEC-0035
assignee: W1
goal: Thay tools/gate.py va tools/tests/test_gate.py bang ban v5 (G5 cham chenh lech base-head, accept-scan nhieu quy tac, G4 canh bao ANSI, G11 tools/tests chenh lech)
write_scope:
  - tools/gate.py
  - tools/tests/test_gate.py
constraints:
  - "Chep nguyen van ban v5 tu goi preflight_gate_P6D_v5.zip; khong sua dong nao"
  - "Ghi file bang Python UTF-8, LF, khong BOM (F56)"
  - "Gate cua PR nay chay bang tools/gate.py v4 tu checkout origin/main; G5 chap nhan tools/tests/test_gate.py=zone2_email:3 (ke thua, khong phai hit moi)"
  - "Khong cham vung khoa; touched_protected: no"
inputs:
  - tools/gate.py
  - tools/tests/test_gate.py
read_also:
  - tools/README.md
line_budget: 10
verify: >-
  python tools/verify_doc_artifact.py tools/gate.py tools/tests/test_gate.py --no-links
  --sha256 tools/gate.py=89520378b4962a7e040db8c09c08d3cb8eae8e9f489413a6f5aa916088406f0c
  --sha256 tools/tests/test_gate.py=0a957f10d268b0c82628effa6adb7edb3db3b70ada5d94e92b72e78734fa93ed
  && python -m pytest -q tools/tests/test_gate.py
done_when:
  - "Hai file trung sha256 ban v5 (--sha256)"
  - "pytest tools/tests/test_gate.py 40 passed tren Windows"
  - "Chay thu gate.py v5 cua nhanh voi --run-tools-tests tren chinh PR nay: G5, G11 khong co hit/test hong moi (bang chung)"
size: "1 session · 2 files"
depends_on:
  - TK-0065
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0061 — B3a0 · `task/`

```yaml
schema: 1
id: TK-0061
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Them 3 kiem ngu nghia vao tools/validate_task_schema.py (--base-ref; ma O co trong bang O va do thi khong vong; path trong goal thuoc write_scope); tools/verify_doc_artifact.py doi CRLF thanh LF truoc regex (F53) va bat BOM, ky tu vo (F56)
write_scope:
  - tools/validate_task_schema.py
  - tools/tests/test_validate_task_schema.py
  - tools/verify_doc_artifact.py
  - tools/tests/test_verify_doc_artifact.py
constraints:
  - "Nhanh task/ (DEC-0037 B8: chi sua tools/, khong tang VERSION; C12); touched_protected: no"
  - "--base-ref <ref>: the co id da co tren ref ma goal, write_scope hoac done_when khac thi FAIL ID_MEANING_CHANGED (F03); the moi khong bi kiem"
  - "Ma O nhac trong constraints, inputs phai co trong bang O (muc 3) cua cung file, neu khong FAIL O_UNKNOWN; do thi batch (after:) gom ca nut O khong co vong, neu co FAIL GRAPH_CYCLE"
  - "Moi duong dan dang thu_muc/ten.duoi trong goal phai thuoc write_scope, neu khong FAIL GOAL_PATH_OUT_OF_SCOPE"
  - "verify_doc_artifact: doi CRLF thanh LF truoc --regex; BOM dau file FAIL BOM; chuoi vo UTF-8 doc nham cp1252 (vd 'â†’', 'Ã¡') FAIL MOJIBAKE; khong doi hanh vi cac co hien co"
  - "Ma thoat theo SPEC_TOOLS#CONVENTIONS hien hanh; khong sua test cu (E20)"
  - "Code theo HARNESS 8.4: khong comment, khong docstring; ghi file bang Python UTF-8 LF"
inputs:
  - tools/validate_task_schema.py
  - tools/verify_doc_artifact.py
  - 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
read_also:
  - 01_plan/SPEC_TOOLS.md#CONVENTIONS
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 350
verify: >-
  python -m pytest -q --tb=line tools/tests/test_validate_task_schema.py tools/tests/test_verify_doc_artifact.py
  && python -c "import json,subprocess,sys;r=subprocess.run([sys.executable,'tools/validate_task_schema.py','--schema','harness/schemas/task.schema.json','--base-ref','origin/main','--json','06_sources/SRC-0003_kaizen-chi-tiet-dot1.md'],capture_output=True,text=True,encoding='utf-8');d=json.loads(r.stdout);bad=[f for f in d['findings'] if not (f['task']=='TK-0045' and f['rule']=='SCHEMA' and '.github/' in f['message'])];assert not bad,bad"
done_when:
  - "Test moi cho ID_MEANING_CHANGED, O_UNKNOWN, GRAPH_CYCLE, GOAL_PATH_OUT_OF_SCOPE, CRLF, BOM, MOJIBAKE: moi ma mot ca duong mot ca am; PASS tren Windows"
  - "Toan bo test cu cua hai file PASS khong sua"
  - "validate_task_schema --base-ref origin/main tren SRC-0003: khong vi pham nao ngoai vi pham da biet F01 cua TK-0045 (.github/, het khi TK-0055 merge)"
size: "1 session · 4 files"
depends_on:
  - TK-0066
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0042 — B3a · `upgrade/`

```yaml
schema: 1
id: TK-0042
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Ghi quy uoc ma thoat va bang loi vao 01_plan/SPEC_TOOLS.md (E5, E16, E18); harness/schemas/run.schema.json MINOR them khoa tuy chon models, evidence_kind, self_check (E7 mot phan, E21, E40); chi van ban va schema
write_scope:
  - harness/schemas/run.schema.json
  - harness/schemas/EVOLUTION.md
  - 01_plan/SPEC_TOOLS.md
  - harness/VERSION
  - harness/HARNESS.md
constraints:
  - "Nhanh upgrade/; harness/VERSION 1.0.2 -> 1.0.3; dong 'Phien ban' trong harness/HARNESS.md sua cung so (C12)"
  - "Lenh OWNER 🔒 cho harness/ truoc khi mo PR; touched_protected: yes"
  - "E5 (DEC-0037 B1): ma 0 dat, 1 FAIL, 2 loi dung hoac moi truong, 3 khong ro; loi quyen, moi truong khong tinh loop, toi da 2 lan thu; ma 66 do TK-0055 them"
  - "E16 (DEC-0037 B3): hook gap ma 3 thi chan, bao BLOCKED kem chan doan"
  - "E37 (DEC-0032, DEC-0037 B8): ghi quy uoc ON_CRASH vao SPEC_TOOLS#CONVENTIONS: moi hook khai ON_CRASH; hook gac = chan, hook quan sat = cho qua; thieu khai bao la loi (hanh vi hook o TK-0045)"
  - "E18 (DEC-0037 B4): bang loi trong SPEC_TOOLS#CONVENTIONS: loai loi, ma thoat, co tinh loop, tran thu, xu ly khi cham tran; E5 la mac dinh"
  - "E7 mot phan (DEC-0037 B2): chi them khoa models (danh sach chuoi) va evidence_kind; KHONG them raw capture"
  - "E40: them khoa tuy chon self_check; ghi ma CLAIM_MISMATCH trong bang loi (validate thi hanh o TK-0043)"
  - "run.schema chi them truong tuy chon (MINOR, EVOLUTION.md); khong doi, khong xoa truong cu; ghi dong thay doi vao EVOLUTION.md; harness/HARNESS.md chi sua neu bang kiem C can ten CLAIM_MISMATCH"
  - "Khong them file run nao vao danh sach FAIL so voi schema cu (24/55 run lich su da FAIL tu truoc, DEC-0037 A4)"
  - "Khong viet tools/*.py trong task nay"
  - "SPEC_TOOLS#CONVENTIONS: them detect-secrets vao danh sach thu vien ngoai (E23, E24; DEC-0037 A6) cho TK-0045, TK-0056"
inputs:
  - harness/schemas/run.schema.json
  - harness/schemas/EVOLUTION.md
  - 01_plan/SPEC_TOOLS.md
  - harness/VERSION
read_also:
  - 01_plan/SPEC_TOOLS.md#CONVENTIONS
  - harness/MODEL_POLICY.md#SAME_MODEL
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 350
verify: >-
  python tools/verify_doc_artifact.py 01_plan/SPEC_TOOLS.md --no-links --contains "E5" --contains "E16" --contains "E18" --contains "BLOCKED" --contains "CLAIM_MISMATCH" --contains "ON_CRASH"
  && python tools/verify_doc_artifact.py harness/schemas/EVOLUTION.md --no-links --contains "evidence_kind"
  && python tools/verify_doc_artifact.py harness/VERSION --no-links --regex "^1\.0\.3\s*$"
  && python -c "import re;v=open('harness/VERSION',encoding='utf-8').read().strip();h=open('harness/HARNESS.md',encoding='utf-8').read();assert re.search(r'^\| Phi\S+ b\S+ \| '+re.escape(v)+r' ',h,re.M),v"
  && python -c "import json,glob,subprocess,jsonschema;from ruamel.yaml import YAML;y=YAML(typ='safe');n=json.load(open('harness/schemas/run.schema.json',encoding='utf-8'));o=json.loads(subprocess.run(['git','show','origin/main:harness/schemas/run.schema.json'],capture_output=True,check=True).stdout);L=lambda f:y.load(open(f,encoding='utf-8').read().split('---')[1]);B=lambda s:{f for f in glob.glob('02_work/runs/*.md') if list(jsonschema.Draft202012Validator(s).iter_errors(L(f)))};k={'models','evidence_kind','self_check'};assert not B(n)-B(o);assert k<=set(n['properties']);assert not k&set(n['required'])"
done_when:
  - "SPEC_TOOLS#CONVENTIONS co ma 0/1/2/3, quy tac E16, ON_CRASH (E37) va bang loi E18 kem CLAIM_MISMATCH (--contains)"
  - "run.schema co 3 khoa tuy chon moi, khong khoa nao bat buoc; khong them run FAIL so voi schema tren origin/main (python -c)"
  - "EVOLUTION.md ghi thay doi MINOR; harness/VERSION = 1.0.3 va khop HARNESS.md (C12)"
size: "1 session · 5 files"
depends_on:
  - TK-0061
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0055 — B3a2 · `upgrade/`

```yaml
schema: 1
id: TK-0055
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Sua $defs/path trong harness/schemas/task.schema.json cho phep tien to .github/ (F01, Q-B); tao harness/exit_codes.json so ma thoat mot nguon (E36) kem lop loi (E35 phan enum)
write_scope:
  - harness/schemas/task.schema.json
  - tools/tests/test_task_schema_path.py
  - harness/exit_codes.json
  - harness/VERSION
  - harness/HARNESS.md
constraints:
  - "Nhanh upgrade/; harness/VERSION 1.0.3 -> 1.0.4; dong 'Phien ban' trong harness/HARNESS.md sua cung so, khong sua gi khac trong HARNESS.md (C12)"
  - "Lenh OWNER 🔒 cho harness/ truoc khi mo PR; touched_protected: yes"
  - "Pattern moi dung: ^(?:\\.github/)?[A-Za-z0-9_][A-Za-z0-9_./-]*$ (dong delta TK-0055); chi mo rong, khong thu hep"
  - "Test 4 ca: .github/workflows/verify.yml hop le; .secrets.baseline, .git/config, ../x khong hop le; them 1 ca hoi quy: path thuong van hop le"
  - "exit_codes.json: dung tap ma 0 OK, 1 FAIL, 2 USAGE_OR_ENV, 3 UNKNOWN, 66 NO_INPUT (E5 DEC-0037 B1, E36); moi ma co ten va mo ta; pham vi rong tra 66"
  - "Quy uoc ON_CRASH da ghi o TK-0042; con tro tu SPEC_TOOLS toi exit_codes.json ghi o TK-0046 (DEC-0037 B8)"
  - "Moi the trong SRC-0003 van qua schema moi"
inputs:
  - harness/schemas/task.schema.json
  - harness/VERSION
  - harness/HARNESS.md
read_also:
  - 01_plan/SPEC_TOOLS.md#CONVENTIONS
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 250
verify: >-
  python -m pytest -q --tb=line tools/tests/test_task_schema_path.py
  && python -c "import json;d=json.load(open('harness/exit_codes.json',encoding='utf-8'));c={int(x['code']) for x in d['codes']};assert c=={0,1,2,3,66},c"
  && python tools/validate_task_schema.py --schema harness/schemas/task.schema.json 06_sources/SRC-0003_kaizen-chi-tiet-dot1.md
  && python tools/verify_doc_artifact.py harness/VERSION --no-links --regex "^1\.0\.4\s*$"
  && python -c "import re;v=open('harness/VERSION',encoding='utf-8').read().strip();h=open('harness/HARNESS.md',encoding='utf-8').read();assert re.search(r'^\| Phi\S+ b\S+ \| '+re.escape(v)+r' ',h,re.M),v"
done_when:
  - "test_task_schema_path 5 ca PASS tren Windows"
  - "exit_codes.json dung tap ma 0, 1, 2, 3, 66 (python -c)"
  - "Moi the SRC-0003 qua schema moi"
  - "harness/VERSION = 1.0.4 va khop HARNESS.md (C12)"
size: "1 session · 5 files"
depends_on:
  - TK-0042
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0043 — B3b · `task/`

```yaml
schema: 1
id: TK-0043
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Tao tools/validate.py kiem C1-C3 (HARNESS 8.3) va SAME_MODEL, mac dinh canh bao; them kiem self_check/CLAIM_MISMATCH (E40); cho sua test cu khi da khai truoc (E20)
write_scope:
  - tools/validate.py
  - tools/tests/test_validate_core.py
  - tools/README.md
constraints:
  - "Nhanh task/; touched_protected: no; khong sua .github/"
  - "C1, C2, C3 dung dinh nghia HARNESS muc 8.3 (bang kiem); SAME_MODEL theo harness/MODEL_POLICY.md#SAME_MODEL"
  - "E40: run co self_check (khoa tuy chon do TK-0042 them) mau thuan ket qua kiem thi bao CLAIM_MISMATCH"
  - "E20: task khai ten test cu duoc sua trong constraints truoc Run thi khong bao vi pham; khong khai thi bao"
  - "Giao dien: python tools/validate.py [--strict] [--json] [--base REF]; mac dinh canh bao (ma 0 kem WARN), --strict tra ma 1 khi co vi pham; ma thoat theo SPEC_TOOLS#CONVENTIONS va harness/exit_codes.json (TK-0042, TK-0055)"
  - "C1-C3 cham theo chenh lech base-head nhu gate (--base); run lich su khong bi cham lai (24/55 run cu da FAIL schema, DEC-0037 A4)"
  - "Chi doc; khong ghi file, khong goi mang; HARNESS 8.4: khong comment, khong docstring"
  - "E20: mac dinh khong sua test cu"
  - "DEC-0042: R2 duoc them dung L05, chi sua E40 trong tools/validate.py; duoc sua fixture E40 hien co va them ca hoi quy E40 trong tools/tests/test_validate_core.py"
  - "DEC-0044: R2 duoc them dung L06 de sua E20 va C1 trong tools/validate.py; duoc sua tools/tests/test_validate_core.py. Kiem ma E20 cho quyen doc/sua va C1 cho sua RVW thu ba/them RVW thu tu."
  - "DEC-0042 E40: evidence la tham chieu file khi khop nguyen mot phan tu run.evidence hoac tieu chi co dang file exists: <path>; con lai UNKNOWN; test kiem ma CLAIM_MISMATCH va so done_when"
inputs:
  - harness/schemas/run.schema.json
  - 01_plan/SPEC_TOOLS.md
  - harness/HARNESS.md
  - harness/exit_codes.json
  - tools/README.md
read_also:
  - harness/HARNESS.md
  - harness/MODEL_POLICY.md#SAME_MODEL
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 400
verify: >-
  python -m pytest -q --tb=line tools/tests/test_validate_core.py
  && python tools/validate.py --base origin/main --json
done_when:
  - "Test duong va am cho C1, C2, C3, SAME_MODEL, CLAIM_MISMATCH, E20; PASS tren Windows"
  - "Mac dinh tra ma 0 kem WARN; --strict tra ma 1 khi co vi pham (test)"
  - "Chay tren main voi --base origin/main tra ma 0"
  - "tools/README.md co muc validate.py: muc dich, lenh mau, ma thoat"
size: "1 session · 3 files · code"
depends_on:
  - TK-0055
fixes: ""
log_level: LOOP
max_loops: 4
```

### TK-0044 — B3c · `task/`

```yaml
schema: 1
id: TK-0044
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Tao tools/drift_check.py bon kiem troi (so PR lead/ mo <= 1; DEC lien tuc; VERSION; STATE theo C6) va so append-only (E38 phan so); STATE chi doc, khong dong bo ghi (E29); noi vao tools/validate.py
write_scope:
  - tools/drift_check.py
  - tools/tests/test_drift_check.py
  - tools/validate.py
  - tools/README.md
constraints:
  - "Nhanh task/; tuan tu sau TK-0043, khong song song cung write_scope; touched_protected: no"
  - "So PR lead/ mo: script khong goi mang; nhan so lieu tu tham so (--open-lead N hoac --open-prs file JSON do nguoi goi lay bang gh pr list); thieu so lieu thi bao WARN, khong PASS"
  - "DEC lien tuc: cham theo chenh lech: PR khong tao khoang trong moi, DEC moi = so lon nhat + 1; khoang trong lich su DEC-0022..0025, DEC-0027 la da biet (DEC-0037 dot 2 ghi nhan), khong bao loi"
  - "VERSION: dang X.Y.Z; khong giam so voi base; PR upgrade/ tang dung mot lan (E25 REJECTED)"
  - "STATE: C6 (HARNESS 8.3); chi doc, khong ghi, khong sync (E29)"
  - "C6: PHASE/CYCLE theo PREFLIGHT buoc 11, plan va cong chu ky. Muc 2 doi chieu ID/trang thai rui ro dang mo voi status moi nhat trong 04_control/risks; muc 3 lay toi da 9 DEC ACTIVE moi nhat theo ID giam dan tu 04_control/decisions; muc 5 doi chieu cac bullet cua 00_brief/BRIEF.md muc Khong lam. Bo qua dong con tro toi so day du."
  - "done_when 1 → tools/tests/test_drift_check.py::test_drift_matrix: doi chieu finding dung nhom cho lead 0/1/2/thieu input (WARN); DEC max+1/gap moi/gap lich su; VERSION hop le/sai dang/giam/upgrade dung va sai; C6 PHASE/CYCLE va tung muc 2/3/5 (thieu/du); so them dong/sua/xoa."
  - "C6 field tests in test_drift_matrix: section 2 compares ID, latest OPEN/MITIGATING status, level, owner and YAML title of each open risk; section 3 compares ordered ID, ACTIVE status and exact YAML title. Mutate each field alone, including title with unchanged ID; assert C6 for the affected record. Section 5 compares BRIEF exclusions including missing and extra bullets."
  - "DEC-0045: R1 them dung L03. --strict: WARN, co finding hoac JSON loi tra 1; chi PASS khi JSON hop le, status PASS va findings rong. Khi kiem main truyen --branch main; khi kiem PR truyen dung nhanh PR ke ca detached HEAD."
  - "done_when 2 → tools/tests/test_drift_check.py::test_clean_cli va CLI verify: strict detached thieu branch -> BRANCH_UNKNOWN/1; dung branch task, sach -> PASS/[]/0; upgrade/ tang VERSION sai buoc -> VERSION/1; test JSON loi -> 1."
  - "done_when 3 → tools/tests/test_drift_check.py::test_validate_drift_and_readme: goi validate voi drift tren fixture co sai lech, assert finding dung doi tuong; kiem muc drift_check.py trong tools/README.md."
  - "So append-only (E38 phan so): file trong 04_control/decisions, risks, requests va 05_memory/discussions chi them dong so voi base (nhu gate G3); phan casefold ten secret thuoc TK-0046"
  - "Ma thoat theo SPEC_TOOLS#CONVENTIONS va harness/exit_codes.json; HARNESS 8.4: khong comment, khong docstring; khong goi mang"
inputs:
  - tools/validate.py
  - 04_control/STATE.md
  - harness/VERSION
  - harness/HARNESS.md
read_also:
  - harness/HARNESS.md
  - tools/gate.py
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 300
verify: >-
  python -m pytest -q --tb=line tools/tests/test_drift_check.py
  && python tools/drift_check.py --base origin/main --branch task/TK-0044-R1 --open-lead 0 --json --strict
done_when:
  - "Test duong va am cho tung kiem (lead/ mo, DEC lien tuc gom ca ca khoang trong lich su, VERSION, C6, append-only); PASS tren Windows"
  - "Tren task HEAD so voi origin/main, lenh CLI strict trong verify tra 0 va JSON PASS khong finding; fixture base=head sach kiem cung hop dong."
  - "validate.py goi drift_check (hoac co co --drift); tools/README.md co muc drift_check.py"
size: "1 session · 4 files"
depends_on:
  - TK-0043
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0045 — B3d · `task/`

```yaml
schema: 1
id: TK-0045
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Tao .github/workflows/verify.yml chay tren windows-latest cho PR, permissions contents read; tools/hooks/pre-push quet secret bang detect-secrets (E23), chan khi gap ma 3 (E16) va khai ON_CRASH (E37)
write_scope:
  - .github/workflows/verify.yml
  - tools/hooks/pre-push
  - tools/tests/test_hooks_secret.py
  - tools/requirements.txt
  - tools/README.md
constraints:
  - "CAM mo PR truoc khi co lenh truc tiep OWNER O3.1 bang van ban (cham .github/, 🔒); touched_protected: yes"
  - "DEC-0046: OWNER cap dung L03 cho R1, chi sua theo bang chung tu runner Windows trong pham vi O3.1."
  - "Giao Run cho Terra chi sau khi the da merge va OWNER cap O3.1. V2 truoc merge: Luna chay fixture cach ly co doi chung tot, roi thay rieng trigger thanh pull_request_target, mot job thanh write-all, hoac hook tra 0 khi scanner bao secret gia. Ca tot phai dat; tung ca sai phai truot dung ly do. Ghi lenh, expected/actual va exit; neu dung fixture mo phong truoc Run thi ghi ro."
  - "done_when 1 → tools/tests/test_hooks_secret.py::test_workflow_policy: doc YAML workflow that; on chi co pull_request, bac bo pull_request_target/workflow_run/push ke ca khi di kem pull_request. Jobs khong rong, moi job windows-latest; workflow permissions dung {contents: read}, moi job ke thua hoac khai dung cung mapping. Kiem moi bieu thuc (ke ca if ngam dinh), cam secrets context khong phan biet hoa thuong, ke ca dot/bracket. Test doi chung tot va am cho tung quy tac."
  - "done_when 2 → tools/tests/test_hooks_secret.py::test_pre_push_policy: chay hook that bang sh cua Git for Windows, thieu sh phai fail co chan doan. Dung stdin ref push va scanner stub: nhanh hop le sach qua; secret gia, refs/heads/main, refs/tags/* deu bi chan; ma 3, thieu scanner, loi bat ngo bi chan kem chan doan; kiem ON_CRASH."
  - "done_when 3 → tools/tests/test_hooks_secret.py::test_requirements_and_readme: doi chieu detect-secrets ghim phien ban cu the va README huong dan cai, chay hook truoc khi bat core.hooksPath tai O3.4; kiem ca thieu pin/huong dan."
  - "Khong cap secret cho job CI; permissions: contents: read; on: pull_request"
  - "verify.yml chay pytest tools/tests/test_hooks_secret.py tren PR Windows; test.yml hien chi workflow_dispatch voi placeholder exit 0, khong chay pytest. Buoc python tools/ci/run_checks.py chi chay khi file ton tai (TK-0056)."
  - "DW1/test_workflow_policy: yeu cau job Windows cua PR co step run bat buoc voi lenh python -m pytest -q --tb=line tools/tests/test_hooks_secret.py. Fixture tot phai dat; bo step hoac thay run bang echo/lenh khac phai truot pytest_step_missing, ke ca khi ten step van ghi pytest. Luna chay ca doi chung nay trong V2."
  - "pull_request_target dung ngu canh base cua PR. Chi cho phep pull_request. README ghi O3.4 sau TK-0056: tren tung may cai pip install -r tools/requirements.txt, kiem lenh scanner da ghim chay duoc, roi moi bat core.hooksPath."
  - "pre-push: khai ON_CRASH = chan (hook gac, E37); ma 3 hoac loi khong ro thi chan, bao BLOCKED kem chan doan (E16, DEC-0037 B3); giu hanh vi hien co cua hook (bao ve main)"
  - "tools/requirements.txt them detect-secrets ghim phien ban (E24: cai qua pip); danh sach thu vien ngoai trong SPEC_TOOLS#CONVENTIONS do TK-0042 cap nhat"
  - "write_scope co .github/: the chi qua task.schema sau khi TK-0055 mo rong pattern (F01); truoc do validate_task_schema bao 1 vi pham da biet cho the nay"
  - "HARNESS 8.4 cho code Python; dong khai bao trinh thong dich cua hook duoc phep"
  - "Chan main/tag: stdout dung 'refused: destination ref <ref>', stderr rong, exit 1; chay truoc moi kiem khac (URL, mang, scanner) (DEC-0047)"
inputs:
  - .github/workflows/check.yml
  - tools/hooks/pre-push
  - 01_plan/SPEC_TOOLS.md
  - tools/requirements.txt
read_also:
  - harness/MAIN_PROTECTION.md
  - harness/tools/PREFLIGHT.md
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 350
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks_secret.py
done_when:
  - "Workflow that chi chay pull_request tren windows-latest va chay pytest tools/tests/test_hooks_secret.py; quyen workflow va job chi contents read; khong bieu thuc nao dung secrets context."
  - "Hook pre-push giu chan main/tag, chan secret, ma 3 va loi scanner kem chan doan; khai ON_CRASH; test PASS tren Windows."
  - "requirements.txt co detect-secrets ghim phien ban; tools/README.md cap nhat"
size: "1 session · 5 files"
depends_on:
  - TK-0044
fixes: ""
log_level: LOOP
max_loops: 7
```

### TK-0069 — sửa fixture TK-0045 · `task/`

```yaml
schema: 1
id: TK-0069
cycle: CYC-08
origin: DEC-0049
assignee: W1
goal: "Sua hai fixture A13 va without_cat sau TK-0045."
write_scope:
  - tools/tests/test_hooks_secret.py
constraints:
  - "Cho phep sua test cu tools/tests/test_hooks_secret.py; khong sua hook."
  - "A13: loai thu muc chua scanner khoi PATH fixture missing; giu python qua shim chi goi sys.executable tuyet doi, stub cung goi interpreter tuyet doi. Assert shutil.which('python', path=PATH) co ket qua va shutil.which('detect-secrets', path=PATH) is None; kiem python chay duoc va scanner vang trong cung Git sh, cwd va env cua hook."
  - "without_cat: dung sysconfig.get_path('scripts'), assert scanner executable ton tai truoc khi dung."
  - "DEC-0050: R1 (#143) BLOCKED vi the inline va G2; Run R2 tren nhanh task/TK-0069-R2, commit mang danh tinh tac tu; kiem git config user.name truoc commit dau."
  - "Doi chung Windows trong va ngoai venv, Linux neu co. Ca sai PATH cu phai truot vi scanner van tim thay. Neu hook khong chan khi scanner thuc su vang thi BLOCK va bao OWNER."
  - "done_when 1 → tools/tests/test_hooks_secret.py::test_pre_push_policy; ca missing that va doi chung PATH bi nhiem scanner."
  - "done_when 2 → tools/tests/test_hooks_secret.py::test_pre_push_without_cat; ghi evidence Windows co/khong venv."
inputs: [tools/hooks/pre-push, tools/requirements.txt]
read_also: [DEC-0049, DEC-0050]
line_budget: 100
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks_secret.py
done_when:
  - "Python chay duoc, scanner thuc su vang va hook chan voi chan doan detect-secrets unavailable; PATH sai cu bi phat hien."
  - "without_cat dat tren Windows co va khong venv; ghi ket qua Linux neu co."
size: "1 session"
depends_on: [TK-0045]
fixes: TK-0045
log_level: LOOP
max_loops: 2
```

### TK-0070 — toàn vẹn phép quét hook TK-0045 · `task/`

```yaml
schema: 1
id: TK-0070
cycle: CYC-08
origin: DEC-0051
assignee: W1
goal: "Hook pre-push quet noi dung blob khong sua; canary quet rieng; bang chung tung lan goi scanner; fail closed. Khong them ngoai le."
write_scope:
  - tools/hooks/pre-push
  - tools/tests/test_hooks_secret.py
constraints:
  - "DEC-0052: L04 chi ap dung cho R1, patch test_scan_integrity da preflight; verify tren snapshot co patch, dung neu FAIL."
  - "DEC-0051: chi sua tinh toan ven cua phep quet. CAM them ngoai le Hex, allowlist, mien theo OID/SHA-256 hay doi plugins/filters (task 2)."
  - "Moi blob: hai lan goi scanner TUAN TU, moi lan DUNG MOT file. Lan 1 blob.txt = noi dung goc qua normalize hien co, ghi UTF-8, doc lai decode UTF-8 truoc khi quet; KHONG noi them dong nao. Lan 2 canary.txt = dong 1 ky tu do ma hoa U+00C1, dong 2 canary AWS sinh luc chay."
  - "Moi lan goi: exit 0; dung 1 dong Checking file cho dung ten file; khong WARNING/ERROR/CRITICAL; JSON hop le; plugins_used/filters_used dung profile ghim hien co; results chi chua ten file do; PYTHONUTF8=1; --no-verify; timeout. Sai bat ky dieu nao thi BLOCKED kem chan doan."
  - "Canary hop le khi dung 1 finding AWS Access Key o dong 2 dung hashed_secret. Finding cua blob.txt: co bat ky finding nao thi BLOCKED: secret detected (giu hanh vi hien co)."
  - "Giu nguyen: hop dong chan main/tag (stdout refused: destination ref, stderr rong, exit 1, chay truoc moi kiem khac), ON_CRASH=block, cach tinh tap blob moi so voi remote, normalize, ghim profile."
  - "done_when 1 → tools/tests/test_hooks_secret.py::test_scan_integrity: tai tao noi dung YAML hop le co hex khong ngoac (nhu blob 2b7f0d68) thi hook BLOCK vi Hex; ban v1 noi canary vao cuoi phai bi phat hien la sai (doi chung)."
  - "done_when 2 → tools/tests/test_hooks_secret.py::test_scan_evidence_fail_closed: thieu Checking file, khoa la trong results, canary thieu / hai khoa / sai dong, profile sai, scanner exit khac 0, stderr WARNING deu BLOCK kem chan doan; tren Windows bo PYTHONUTF8 thi BLOCK vi canary."
  - "Cho phep sua tools/tests/test_hooks_secret.py; fixture test_pre_push_policy chi cap nhat so luot scanner va canary rieng, giu moi ca, ket qua ALLOW/BLOCK va chan doan."
  - "done_when 3 → tools/tests/test_hooks_secret.py::test_pre_push_policy: cac ca hien co van dat (main/tag, secret gia, ma 3, thieu scanner, ON_CRASH); lap bang ten ca/base/head."
  - "V2(3): audit ngoai repo bang hook that va scanner ghim, fixture co lap, moi lan mot blob snapshot aa66e4c; lap danh sach OID duy nhat va SHA256, doi chieu 632 path v5, phan biet so path va OID."
  - "V2(3): theo bang v5, blob co finding phai BLOCK secret detected, blob khong finding phai ALLOW; moi BLOCK ly do khac la loi kiem. Doi chung blob gate 2b7f0d68 tren base/head; CSV oid/v5/base/head/reason kem SHA256 va timing. Windows trong/ngoai venv, Linux neu co."
  - "Audit day du la bang chung nghiem thu san pham; truoc merge the kiem kha thi bang fixture nho va cac ca am V2, khong them mode vao hook."
  - "Ghi nhan: sau task nay hook chan NHIEU hon ban hien tai (khong con finding bi canary che). O3.4 chua bat cho toi khi task 2 (ngoai le Hex) merge."
inputs:
  - tools/hooks/pre-push
  - tools/tests/test_hooks_secret.py
read_also:
  - DEC-0051
line_budget: 160
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks_secret.py
done_when:
  - "Noi dung blob duoc quet nguyen ban; blob YAML co hex van bi chan; khong con finding bi canary che."
  - "Moi ca thieu bang chung doc file hoac canary sai deu fail closed kem chan doan; test PASS tren Windows trong va ngoai venv."
  - "Hanh vi hien co cua hook (main/tag, secret, ma 3, thieu scanner, ON_CRASH) giu nguyen; bang ten ca/base/head doi chieu ket qua."
size: "1 session · 2 files"
depends_on:
  - TK-0069
fixes: TK-0045
log_level: LOOP
max_loops: 8
```

### TK-0071 — sửa fixture SHA giả trong test_hooks · `task/`

```yaml
schema: 1
id: TK-0071
cycle: CYC-08
origin: DEC-0053
assignee: W1
goal: "Thay SHA gia entropy cao o tools/tests/test_hooks.py dong 13 bang SHA gia entropy thap de file khong con finding Hex theo profile hook; test giu nguyen y nghia."
write_scope:
  - tools/tests/test_hooks.py
constraints:
  - "E20: duoc sua test cu tools/tests/test_hooks.py::test_pre_push_reject_and_allow, chi doi gia tri hang SHA (dong 13). Ly do: gia tri hien tai bi detect-secrets bao Hex High Entropy String theo profile hook TK-0070, file se bi chan moi khi sua."
  - "Gia tri moi: 40 ky tu hex chu thuong, mot ky tu lap lai (vi du 40 chu so 1), KHAC hang ZERO; khong doi ham, assert, ca test nao khac."
  - "Khong sua hook, khong them ngoai le, allowlist hay pragma."
  - "Bang chung: quet tools/tests/test_hooks.py bang profile hook (PYTHONUTF8=1, --all-files, --no-verify, tat dung 4 filter DISABLED cua hook) truoc va sau: truoc 1 finding Hex dong 13, sau results khong co khoa file. Ghi lenh, phien ban, exit."
inputs:
  - tools/tests/test_hooks.py
  - tools/hooks/pre-push
read_also:
  - DEC-0053
line_budget: 10
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks.py
done_when:
  - "tools/tests/test_hooks.py PASS tren Windows trong va ngoai venv; bang test ID / base / head trung ket qua."
  - "Quet profile hook: base 1 finding Hex dong 13, head 0 finding."
size: "1 session · 1 file"
depends_on:
  - TK-0070
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0072 - Fixture scan integrity va quy uoc bang chung

```yaml
schema: 1
id: TK-0072
cycle: CYC-08
origin: DEC-0054
assignee: W1
goal: "Tao gia tri Hex tong hop luc chay cho fixture scan integrity va giu ca hoi quy TK-0070."
write_scope:
  - tools/tests/test_hooks_secret.py
constraints:
  - "Cho phep sua tools/tests/test_hooks_secret.py: E20 chi sua cach tao gia tri fixture trong test_scan_integrity tai dong 220; giu nguyen moi assertion va ca doi chung."
  - "Gia tri Hex tong hop phai on dinh va nam trong blob.txt khi test chay. Raw scan van co dung Hex dong 1; hook van BLOCK secret detected; doi chung noi canary chi co AWS dong 2."
  - "Bang chung moi chi ghi metadata da xac minh: digest co tien to sha256:, OID co tien to git:. Tranh hex dai dung rieng trong ngoac kep hoac file chi co mot dong key: hex. Khong doi artifact da merge."
  - "Truoc commit, quet tung file du kien commit bang ban scripts/quet_profile_hook.py da xac minh cua goi TK-0071 voi --file; moi file phai co findings rong. Ghi scanner 1.5.0 va lenh; co finding thi dung bao LEAD."
  - "Khong sua hook, profile, allowlist hay ngoai le; O3.4 giu tat."
inputs:
  - tools/tests/test_hooks_secret.py
  - tools/hooks/pre-push
read_also:
  - DEC-0054
line_budget: 12
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks_secret.py
done_when:
  - "Verify PASS tren Windows trong va ngoai venv; ca test_scan_integrity giu ket qua va assertions nhu base."
  - "Quet profile hook tung file moi hoac thay doi truoc commit cho findings rong; bang chung theo DEC-0054."
size: "1 session, 1 file"
depends_on:
  - TK-0071
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0073 — injection scanner, NOTICE và test (thay một phần TK-0056) · `task/`

```yaml
schema: 1
id: TK-0073
cycle: CYC-08
origin: DEC-0055
assignee: W1
goal: "Tao tools/injection_scan.py viet lai bang Python tu nguon GSD Core da ghim (DEC-0037 A2, B5) quet chen chi thi va base64 tren file .md, muc canh bao (E39); NOTICE MIT; test tung mau. Khong co baseline detect-secrets, khong co run_checks (TK-0074)."
write_scope:
  - tools/injection_scan.py
  - tools/NOTICE_injection_scan.md
  - tools/tests/test_injection_scan.py
constraints:
  - "Nhanh task/; touched_protected: no"
  - "Nguon: open-gsd/gsd-core commit 663f9ad90d31b09b457253bcff0d622c98d6b10f; blob scripts/prompt-injection-scan.sh 3b8e6adbcbc84bfe77ff988cf4c4a64d31225852, scripts/base64-scan.sh 8f99db627e10172194f4bf6aeabd3a19dc563e91, LICENSE d47f8ea21c0c46de01da7f0f61f92d4bee44631b; doi chieu blob id truoc khi viet"
  - "NOTICE_injection_scan.md: chep nguyen van LICENSE (MIT, Copyright (c) 2026 Open GSD) kem repo, SHA day du, blob id, va mo ta phan phai sinh (bo mau, nguong base64)"
  - "DEC-0053: NOTICE ghi SHA dang van ban `commit <SHA day du>` tren mot dong, khong dat SHA/blob id trong ngoac kep dung rieng; moi file trong write_scope (ke ca tools/ci/secrets_baseline.json) phai quet bang profile hook TK-0070 khong co finding, hoac dung lai va hoi LEAD; khong them ngoai le"
  - "Chuyen DU 34 phan tu PATTERNS (prompt-injection-scan.sh) va 18 phan tu DECODED_PATTERNS (base64-scan.sh) cua blob da ghim (DEC-0055, Luna xac nhan doc lap) sang Python re voi IGNORECASE; bien trai (?<![A-Za-z0-9]) thay cho (^|[^[:alnum:]])"
  - "Pham vi: --diff <base> lay file .md trong git diff --name-only --diff-filter=ACMR <base>...HEAD; them --file, --dir; goi git bang danh sach tham so, khong qua shell"
  - "Gioi han: file > 2 MiB bo qua (BO QUA qua lon); dong > 1 MiB bo qua dong (QUET MOT PHAN); base64 [A-Za-z0-9+/]{40,}={0,3}, toi da 1000 chuoi moi file; giai ma b64decode validate=True, loi thi bo chuoi; >= 70% ky tu in duoc; byte NUL trong 8 KiB dau thi bo qua (nhi phan)"
  - "Doc byte, bo BOM, giai ma UTF-8 errors=replace, doi CRLF thanh LF truoc regex (F53)"
  - "Hien thi chi duong dan, so dong, ten mau, trich <= 120 ky tu da thay ky tu dieu khien; khong in toan dong hay toan noi dung giai ma"
  - "Allowlist duong dan duoi day CHI ap dung cho injection scanner; quet secret van theo profile hook, khong allowlist hay ngoai le (DEC-0055)."
  - "Allowlist la danh sach duong dan chinh xac o dau file: tools/injection_scan.py, tools/tests/test_injection_scan.py, tools/NOTICE_injection_scan.md va thu muc fixture cua test; them muc moi can lenh OWNER"
  - "Muc canh bao mac dinh: co phat hien van ma 0 kem WARN; --strict ma 1; ma 2 loi dung hoac moi truong; 66 pham vi rong; 3 loi khong ro (harness/exit_codes.json)"
  - "Dong tong ket bat buoc: quet N, WARN W, bo qua S (ly do), mot phan P, loi doc E; file bo qua hoac loi khong bao gio tinh la sach; co loi doc thi ma 2"
  - "Chuoi mau trong test ghep tung doan de file test khong tu tao hit quet moi (nhu TK-0065)"
  - "Doi chieu so phan tu truoc khi viet: dem phan tu khong rong trong mang PATTERNS=( ... ) va DECODED_PATTERNS=( ... ) cua dung blob ghim; phai ra 34 va 18, khac thi dung bao LEAD. Test sinh mot ca duong cho tung phan tu theo vi tri (P01..P34, D01..D18), khong chi kiem tong so."
  - "Bang chung moi theo DEC-0054: sha256:, git:. Truoc commit quet tung file bang quet_profile_hook.py --file; findings rong, co finding thi dung bao LEAD. Khong them ngoai le, allowlist secret hay pragma."
inputs:
  - 06_sources/SRC-0008_gsd-core-de-xuat-kaizen.md
  - harness/exit_codes.json
  - 01_plan/SPEC_TOOLS.md
read_also:
  - 04_control/decisions/DEC-0037_the-buoc3.md
  - DEC-0055
  - tools/scan.py
line_budget: 400
verify: >-
  python -m pytest -q --tb=line tools/tests/test_injection_scan.py
  && python tools/injection_scan.py --dir 01_plan --json
  && python tools/verify_doc_artifact.py tools/NOTICE_injection_scan.md --no-links --contains "commit 663f9ad90d31b09b457253bcff0d622c98d6b10f" --contains "Copyright (c) 2026 Open GSD" --contains "Permission is hereby granted"
done_when:
  - "Moi phan tu P01..P34 va D01..D18 mot ca duong; ca am cho hau to; base64 chen chi thi WARN; base64 nhi phan bo qua; file > 2 MiB, dong > 1 MiB, loi doc, pham vi rong, --strict, CRLF/BOM, allowlist duong dan chinh xac; chuoi 1 MiB chay < 5 giay; PASS tren Windows trong va ngoai venv"
  - "injection_scan --dir 01_plan tra ma 0"
  - "NOTICE co dong commit <SHA>, dong ban quyen va doan cho phep MIT (--contains); moi file commit quet profile hook findings rong"
size: "1 session · 3 files"
depends_on:
  - TK-0045
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0074 — CI secret check A′ và verify.yml (thay một phần TK-0056) · `task/` 🔒

```yaml
schema: 1
id: TK-0074
cycle: CYC-08
origin: DEC-0055
assignee: W1
goal: "Tao tools/ci/run_checks.py chay hook pre-push lay tu base da ghim tren object cua PR (A'), roi injection_scan --diff; sua .github/workflows/verify.yml de co du lich su va truyen SHA base/head cua PR."
write_scope:
  - tools/ci/run_checks.py
  - tools/tests/test_run_checks.py
  - .github/workflows/verify.yml
constraints:
  - "Nhanh task/; touched_protected: yes (.github/workflows/verify.yml). Can lenh OWNER 🔒 ghi trong DEC-0055 hoac QUESTION TRUOC Run; khong co thi BLOCKED."
  - "Pham vi A' (DEC-0055): BASE_SHA = github.event.pull_request.base.sha, HEAD_SHA = github.event.pull_request.head.sha (khong dung merge commit). Bare repo tam chi quang ba BASE tai refs/heads/main; hook lay bang git show BASE:tools/hooks/pre-push, chay qua Git sh voi stdin refs/heads/ci HEAD refs/heads/task/ci <zero>. Tap quet bao trum tap push that; chenh lech chi BLOCK them."
  - "Fail closed ma 2 kem chan doan khi: SHA khong day du; base hoac head khong co trong checkout; checkout shallow; base khong co hook; khong tao/nap duoc bare repo; bare quang ba sai; khong tim thay sh. Hook BLOCK thi ma 1. Sach thi 0."
  - "Log ghi hook git:<OID> va sha256:<digest>, base git:<SHA>, head git:<SHA>; khong in gia tri finding."
  - "Khong dung baseline detect-secrets, khong goi detect-secrets truc tiep, khong sua hook, profile, allowlist, ngoai le. Buoc injection_scan --diff BASE lay ban tools/injection_scan.py tu base; muc canh bao theo TK-0073."
  - "verify.yml: actions/checkout fetch-depth: 0; truyen BASE_SHA/HEAD_SHA qua env tu su kien pull_request; giu buoc pytest hien co; khong doi trigger sang pull_request_target; permissions contents: read."
  - "Gioi han ghi trong PR: CI chi chan loi vo y; PR van co the sua runner hoac workflow; thay doi .github/, tools/ci/, tools/hooks/ can review rieng."
  - "Test fixture (Linux va Windows): PR sach 0; doi ten file co finding lich su 0; secret o commit trung gian roi xoa 1; PR sua hook thanh exit 0 + secret 1; blob trung o head khac 1; PR merge nhanh da co tren remote 1 (push that 0, ghi chenh lech); base khong co 2; base khong co hook 2; shallow 2."
  - "Bang chung theo DEC-0054 (sha256:, git:); quet tung file commit bang quet_profile_hook.py --file, findings rong."
inputs:
  - tools/hooks/pre-push
  - .github/workflows/verify.yml
read_also:
  - DEC-0055
  - DEC-0051
line_budget: 250
verify: >-
  python -m pytest -q --tb=line tools/tests/test_run_checks.py
done_when:
  - "9 ca fixture dung ma thoat va ly do tren Windows trong va ngoai venv."
  - "PR thu tren GitHub (Windows runner): log ghi base/head thuc te, fetch-depth, hook git:/sha256:; ca commit trung gian, thieu ref va PR sua hook cho ket qua dung."
  - "verify.yml chi doi checkout/env/buoc goi run_checks; diff duoc OWNER duyet 🔒."
size: "1 session · 3 files"
depends_on:
  - TK-0073
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0056 — B3d2 · `task/`

> **DEC-0055: TK-0056 được thay bằng TK-0073 (scanner, NOTICE, test) và TK-0074 (CI A′, verify.yml); bỏ `tools/ci/secrets_baseline.json`. Không giao TK-0056.**

```yaml
schema: 1
id: TK-0056
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Tao tools/injection_scan.py viet lai bang Python tu nguon GSD Core (DEC-0037 A2, B5) quet chen chi thi va base64 tren file .md thay doi trong PR, muc canh bao (E39); NOTICE MIT; tools/ci/run_checks.py va baseline detect-secrets tools/ci/secrets_baseline.json (Q-C)
write_scope:
  - tools/injection_scan.py
  - tools/NOTICE_injection_scan.md
  - tools/tests/test_injection_scan.py
  - tools/ci/run_checks.py
  - tools/ci/secrets_baseline.json
constraints:
  - "Nhanh task/; touched_protected: no"
  - "Nguon: open-gsd/gsd-core commit 663f9ad90d31b09b457253bcff0d622c98d6b10f; blob scripts/prompt-injection-scan.sh 3b8e6adbcbc84bfe77ff988cf4c4a64d31225852, scripts/base64-scan.sh 8f99db627e10172194f4bf6aeabd3a19dc563e91, LICENSE d47f8ea21c0c46de01da7f0f61f92d4bee44631b; doi chieu blob id truoc khi viet"
  - "NOTICE_injection_scan.md: chep nguyen van LICENSE (MIT, Copyright (c) 2026 Open GSD) kem repo, SHA day du, blob id, va mo ta phan phai sinh (bo mau, nguong base64)"
  - "DEC-0053: NOTICE ghi SHA dang van ban `commit <SHA day du>` tren mot dong, khong dat SHA/blob id trong ngoac kep dung rieng; moi file trong write_scope (ke ca tools/ci/secrets_baseline.json) phai quet bang profile hook TK-0070 khong co finding, hoac dung lai va hoi LEAD; khong them ngoai le"
  - "Chuyen 26 mau PATTERNS va 18 mau DECODED_PATTERNS sang Python re voi IGNORECASE; bien trai (?<![A-Za-z0-9]) thay cho (^|[^[:alnum:]])"
  - "Pham vi: --diff <base> lay file .md trong git diff --name-only --diff-filter=ACMR <base>...HEAD; them --file, --dir; goi git bang danh sach tham so, khong qua shell"
  - "Gioi han: file > 2 MiB bo qua (BO QUA qua lon); dong > 1 MiB bo qua dong (QUET MOT PHAN); base64 [A-Za-z0-9+/]{40,}={0,3}, toi da 1000 chuoi moi file; giai ma b64decode validate=True, loi thi bo chuoi; >= 70% ky tu in duoc; byte NUL trong 8 KiB dau thi bo qua (nhi phan)"
  - "Doc byte, bo BOM, giai ma UTF-8 errors=replace, doi CRLF thanh LF truoc regex (F53)"
  - "Hien thi chi duong dan, so dong, ten mau, trich <= 120 ky tu da thay ky tu dieu khien; khong in toan dong hay toan noi dung giai ma"
  - "Allowlist la danh sach duong dan chinh xac o dau file: tools/injection_scan.py, tools/tests/test_injection_scan.py, tools/NOTICE_injection_scan.md va thu muc fixture cua test; them muc moi can lenh OWNER"
  - "Muc canh bao mac dinh: co phat hien van ma 0 kem WARN; --strict ma 1; ma 2 loi dung hoac moi truong; 66 pham vi rong; 3 loi khong ro (harness/exit_codes.json)"
  - "Dong tong ket bat buoc: quet N, WARN W, bo qua S (ly do), mot phan P, loi doc E; file bo qua hoac loi khong bao gio tinh la sach; co loi doc thi ma 2"
  - "Khong goi shell, khong eval, khong mang; chi thu vien chuan (rieng run_checks.py goi detect-secrets da cho phep o SPEC_TOOLS, DEC-0037 A6); HARNESS 8.4"
  - "Chuoi mau trong test ghep tung doan de file test khong tu tao hit quet moi (nhu TK-0065)"
  - "run_checks.py: chay injection_scan --diff va detect-secrets voi baseline; la diem cam cho verify.yml cua TK-0045"
inputs:
  - 06_sources/SRC-0008_gsd-core-de-xuat-kaizen.md
  - harness/exit_codes.json
  - 01_plan/SPEC_TOOLS.md
read_also:
  - 04_control/decisions/DEC-0037_the-buoc3.md
  - tools/scan.py
line_budget: 400
verify: >-
  python -m pytest -q --tb=line tools/tests/test_injection_scan.py
  && python tools/injection_scan.py --dir 01_plan --json
  && python tools/verify_doc_artifact.py tools/NOTICE_injection_scan.md --no-links --contains "commit 663f9ad90d31b09b457253bcff0d622c98d6b10f" --contains "Copyright (c) 2026 Open GSD" --contains "Permission is hereby granted"
  && python -c "import json;d=json.load(open('tools/ci/secrets_baseline.json',encoding='utf-8'));assert {'version','results'}<=set(d)"
done_when:
  - "Moi mau mot ca duong; ca am cho hau to; base64 chen chi thi WARN; base64 nhi phan bo qua; file > 2 MiB, dong > 1 MiB, loi doc, pham vi rong, --strict, CRLF/BOM, allowlist chinh xac; chuoi 1 MiB chay < 5 giay; PASS tren Windows"
  - "injection_scan --dir 01_plan tra ma 0"
  - "NOTICE co SHA, dong ban quyen va doan cho phep MIT (--contains); baseline co khoa version, results"
size: "1 session · 5 files"
depends_on:
  - TK-0045
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0046 — B3e · `task/`

```yaml
schema: 1
id: TK-0046
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Ghi van ban khung theo E4, E6 mot phan, E9 mot phan, E24, E38 phan casefold (DEC-0036 B2-B4, DEC-0032) vao WORKER.md, BLOCKS.md, HARNESS.md, SPEC_TOOLS.md; tang VERSION
write_scope:
  - harness/rules/WORKER.md
  - harness/templates/BLOCKS.md
  - harness/HARNESS.md
  - harness/VERSION
  - 01_plan/SPEC_TOOLS.md
constraints:
  - "Nhanh task/ (nhu TK-0042, TK-0055; run.schema chi nhan task/); harness/VERSION 1.1.0 -> 1.1.1; dong 'Phien ban' trong HARNESS.md sua cung so (C12)"
  - "Lenh OWNER 🔒 cho harness/ truoc khi mo PR; touched_protected: yes"
  - "E4 (DEC-0036 B2): danh sach diem dung cua WORKER chuyen tu WORKER.md sang muc moi ## STOP trong harness/templates/BLOCKS.md; WORKER.md tro toi do; 'khong ro model' khong con la diem dung (E21); them luat lech ke hoach chi trong write_scope va khong thu ten goi gan giong"
  - "E6 (DEC-0036 B3): ghi dung muc da co: verify chay trong worktree tam cua head bang gate lay tu origin/main, mot lan chay chuan; worktree tam chi tach thu muc checkout, KHONG phai sandbox; raw capture va cach ly day du HOAN (RSK do LEAD mo o PR lead/ rieng, ngoai write_scope)"
  - "E9 (DEC-0036 B4): UTF-8 khong BOM, LF cho file khung tu viet, cam Out-File PowerShell 5.1, cong cu moi cai qua pip; -text cho toan bo checks/ HOAN cung E22; kiem ma hoa khong thay the giu nguyen byte"
  - "E24: danh sach binary nen da duyet (Git, Python, pwsh 7.4, 9Router, Codex CLI); binary moi can DEC"
  - "E38 phan casefold: ten file hoac bien secret so khop khong phan biet hoa thuong; phan so append-only o TK-0044"
  - "E22 HOAN Dot 2 (DEC-0034 O2.1): khong dua vao van ban"
  - "SPEC_TOOLS#CONVENTIONS them con tro toi harness/exit_codes.json (DEC-0037 B8)"
  - "WORKER.md ngan hon ban truoc: duoi 847 tu (dem bang len(text.split()) UTF-8, nhu verify_doc_artifact --max-words)"
inputs:
  - harness/rules/WORKER.md
  - harness/templates/BLOCKS.md
  - 05_memory/upstream/00_tong_quan_upstream.md
  - harness/VERSION
read_also:
  - 05_memory/upstream/02_quyen_worker_va_phong_thu_injection.md
  - 04_control/decisions/DEC-0036_ghi-nhan-cua-so-b3.md
  - 04_control/decisions/DEC-0037_the-buoc3.md
line_budget: 300
verify: >-
  python tools/verify_doc_artifact.py harness/rules/WORKER.md --no-links --contains "harness/templates/BLOCKS.md" --max-words 846
  && python tools/verify_doc_artifact.py harness/templates/BLOCKS.md --no-links --contains "## STOP" --contains "write_scope"
  && python tools/verify_doc_artifact.py 01_plan/SPEC_TOOLS.md --no-links --contains "exit_codes.json" --contains "Out-File" --contains "sandbox" --contains "9Router"
  && python tools/verify_doc_artifact.py harness/HARNESS.md --no-links --contains "casefold"
  && python tools/verify_doc_artifact.py harness/VERSION --no-links --regex "^1\.1\.1\s*$"
  && python -c "import re;v=open('harness/VERSION',encoding='utf-8').read().strip();h=open('harness/HARNESS.md',encoding='utf-8').read();assert re.search(r'^\| Phi\S+ b\S+ \| '+re.escape(v)+r' ',h,re.M),v"
done_when:
  - "WORKER.md duoi 847 tu va tro BLOCKS.md; BLOCKS.md co muc ## STOP (diem dung) va luat write_scope"
  - "SPEC_TOOLS ghi muc cach ly that (worktree, khong sandbox), quy tac ghi file Windows, binary nen va con tro exit_codes.json; HARNESS ghi casefold"
  - "harness/VERSION = 1.1.1 va khop HARNESS.md (C12)"
size: "1 session · 5 files"
depends_on:
  - TK-0074
fixes: ""
log_level: LOOP
max_loops: 2
```

### TK-0047 — B3f · `task/` (C9 cuối Bước 3, Q13)

```yaml
schema: 1
id: TK-0047
cycle: CYC-08
origin: DEC-0037
assignee: W1
goal: Them kiem C9 vao tools/validate.py theo dac ta DEC-0036 B5 (task da dong khong cham theo trang thai DEC hien tai; muc CAN KIEM TRA); merge truoc moi tach file Buoc 4
write_scope:
  - tools/validate.py
  - tools/tests/test_validate_c9.py
  - tools/README.md
constraints:
  - "Nhanh task/; touched_protected: no; cuoi Buoc 3 (Q13 YES, DEC-0036 B5); C9 PASS tren main la dieu kien vao TK-0048"
  - "Task da dong = co dong outcome DONE hoac CANCELLED trong neo TASKS cua 02_work/cycles/CYC-nn.md tren base. Neo hop le: moi marker ANCHOR va END xuat hien dung mot lan, dung rieng mot dong, ANCHOR truoc END; ap dung cho cycle, DEC va PLAN (DEC-0056)"
  - "Cycle lien quan (DEC-0056): cycle tren base hong neo la lien quan toi TK-X neu (a) chua duong dan TK-X tren base hoac (b) van ban tho co dong khop mau dong dong cua TK-X; khi do moi path cua TK-X la R5. File cycle cua task tren base bi thieu: R5. Ma chi nhac trong ghi chu: khong finding. Task moi chua co tren base: cham nhu task mo"
  - "Ngay lap task = %cs cua commit them file 02_work/tasks/**/TK-nnnn.md, tra theo ma bang git log --full-history --diff-filter=A, chon commit them la to tien cua moi commit them khac; khong dung --follow (--follow do ca ban chep); xoa roi them lai khong dat lai ngay lap; khong co commit nhu vay thi R5. Ngay them file DEC dung cung quy tac. So ngay lich, khong xet mui gio (DEC-0056)"
  - "R1 task mo: origin va DEC trong constraints phai ACTIVE bay gio (PASS/FAIL)"
  - "R2 task da dong, PR khong dung: khong cham"
  - "R3 task da dong chi doi ten nguyen byte (blob khong doi): cham theo trang thai DEC tai ngay lap; khong ACTIVE luc do thi FAIL; file DEC duoc them sau ngay lap (lich su du) cung FAIL"
  - "R4 task da dong co bat ky thay doi noi dung: CAN KIEM TRA, liet ke truong doi; khong tu PASS"
  - "R5 thu tu su kien khong xac dinh (dong Status cung ngay, thieu ngay lap, khong thay DEC o decisions/ va superseded/, file DEC co truoc ngay lap nhung chua co dong Status, clone nong, cycle lien quan hong neo hoac thieu, file them doc lap tren nhieu nhanh): CAN KIEM TRA; rieng task mo khong thay DEC thi FAIL; clone nong khong anh huong task mo va PLAN"
  - "R6 01_plan/PLAN.md based_on: moi DEC phai ACTIVE bay gio (LEAD luat 21); PLAN co front matter ma thieu hoac rong based_on thi FAIL; PLAN khong co front matter: gioi han da biet, khong cham"
  - "Pham vi: C9 trong TK-0047 kiem R1-R6 doi voi origin, DEC trong constraints va PLAN.md#based_on. C9 PASS chi xac nhan pham vi nay. Kiem cac con tro khac la viec rieng"
  - "Muc CAN KIEM TRA khong tinh la PASS trong ma thoat va dong tong ket (theo harness/exit_codes.json)"
  - "DEC-0056: R1 (#164) BLOCKED vi gate L02 FAIL G11; Run R2 tren nhanh task/TK-0047-R2 tu main sau PR the; duoc dua lai noi dung R1; khong sua tools/tests/test_drift_check.py; line_budget tinh validate.py, README va test, khong tinh ho so run va evidence; vuot thi dung va bao OWNER"
  - "DEC-0057: R2 them dung L05 (max_loops 3) chi de sua R3: khi co ngay lap, ngay them file DEC luon duoc xet truoc trang thai, ke ca khi dong Status ghi lui ngay; them sau ngay lap thi FAIL, khong suy ra duoc (them doc lap tren nhieu nhanh, thieu lich su) thi R5. Them test hoi quy ca Status ghi lui ngay. line_budget 400 giu nguyen. Noi dung L05 do Claude 2 soan, WORKER chep theo sha256"
  - "Test dung repo git tam trong tmp_path, khong dung du lieu that; HARNESS 8.4; khong goi mang"
inputs:
  - tools/validate.py
  - harness/HARNESS.md
  - harness/schemas/POINTER_GRAMMAR.md
  - 02_work/cycles/CYC-03.md
read_also:
  - 04_control/decisions/DEC-0036_ghi-nhan-cua-so-b3.md
  - 04_control/decisions/DEC-0056_tk0047-c9-r2.md
  - harness/HARNESS.md
line_budget: 400
verify: >-
  python -m pytest -q --tb=line tools/tests/test_validate_c9.py tools/tests/test_drift_check.py
  && python tools/validate.py --base origin/main --json
done_when:
  - "Test T1-T13 cua dac ta C9 (task mo ACTIVE/RETIRED/SUPERSEDED; DONE va CANCELLED khong dung; doi ten nguyen byte truoc/sau ngay RETIRED; sua mot ky tu; doi ten kem sua; cung ngay; thieu lich su git; PLAN based_on RETIRED/ACTIVE; CAN KIEM TRA khong tinh PASS) va A1-A3 (DEC chua co Status tai ngay lap; file DEC them sau ngay lap; clone nong van cham task mo) va ca DEC-0056 (marker thieu, lap, dao, chung dong; cycle cua task hong hoac thieu; doi ten tu cycle hong; dong dong o cycle khac hong; ma chi trong ghi chu khong finding; cycle hong khong lien quan khong finding; xoa roi them lai; ngay khong don dieu; hai nhanh doc lap cung them ma task hoac file DEC) PASS tren Windows"
  - "validate.py --base origin/main tren main tra ma 0 va C9 PASS (L4.0)"
  - "tools/README.md cap nhat muc validate.py (C9)"
  - "tools/tests/test_drift_check.py khong doi so voi base va PASS tren Windows co va khong venv"
size: "1 session · 3 files"
depends_on:
  - TK-0046
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0075 — hook pre-push trả về trong hạn tổng khi lệnh con quá hạn (RSK-0007) · `task/` 🔒

```yaml
schema: 1
id: TK-0075
cycle: CYC-08
origin: DEC-0062
assignee: W1
goal: "Hook pre-push: khi mot lenh con qua han, ke ca khi tien trinh chau con giu pipe tren Windows, hook thoat trong han tong 150 giay, BLOCKED: command timed out ma 1, khong de tien trinh mo coi va don thu muc tam."
write_scope:
  - tools/hooks/pre-push
  - tools/tests/test_hooks_secret.py
constraints:
  - "Chi sua cach khoi chay, cho va ngat tien trinh con. Moi loi goi subprocess co han trong hook (run, scan_file, command -v, --version, git config) di qua cung mot ham xu ly qua han."
  - "Giu nguyen: chan main/tag (vong read cua sh va kiem trong main), dong 'ON_CRASH=block', dong 'PLUGINS = \"...\"' va 'FILTERS = \"...\"' o dau dong, DISABLED, canary, co dong lenh cua scanner, normalize, cach tinh tap blob, quet TUAN TU tung blob. Khong them ngoai le, allowlist, pragma hay quet song song."
  - "Giu nguyen ten, tham so va vai tro cac ham run, normalize, scan, scan_file. Chuoi python -c ' va def main(): moi chuoi xuat hien dung mot lan. Moi ham, hang so moi dat TRUOC def main():; phan truoc def main(): chi gom import, dinh nghia va gan hang (khung khao sat ngoai repo exec phan nay)."
  - "Han: dong 'HOOK_TIMEOUT = 120' va 'HOOK_GRACE = 30', moi dong dung mot lan o dau dong; khong con chuoi timeout=120 hay so han viet thang o cho khac. Han tong: tu luc lenh con qua han bat dau den luc tien trinh hook thoat <= HOOK_TIMEOUT + HOOK_GRACE. Qua han lan dau thi hook ket thuc."
  - "Khi qua han: ngat ca cay tien trinh, gom ca tien trinh chau da mat cha cua sh MSYS, BEN TRONG ham xu ly qua han, truoc khi exception roi ham; moi lan cho sau khi ngat deu co han trong HOOK_GRACE. Loi don thu muc tam hay loi ngat khong duoc che thong bao: stderr phai co 'BLOCKED: command timed out', ma 1, khong bao gio ALLOW."
  - "Windows: neu gan Job Object (hoac co che tuong duong) that bai thi KHONG BLOCK o duong binh thuong; ghi mot dong canh bao stderr va dung cach ngat du phong. Cam CREATE_BREAKAWAY_FROM_JOB va co cho phep thoat job. Nen khac Windows: nhom tien trinh rieng, ngat ca nhom."
  - "Chi dung thu vien chuan cua Python va cong cu co san cua Windows/Git. Khong dua vao ps.exe hay sleep.exe cua Git. Than Python nam trong python -c '...' nen khong duoc chua dau nhay don."
  - "Khong them bien moi truong, git config hay tham so nao de doi han khi chay that. Test rut han bang ham short_hook tren BAN SAO hook trong tmp_path: HOOK_TIMEOUT 120->3, HOOK_GRACE 30->5, timeout=120->3; assert co it nhat mot cho thay han lenh con."
  - "E20: duoc sua tools/tests/test_hooks_secret.py chi de THEM test, ham phu, va them tham so tuy chon hook=None vao hook_run (None giu nguyen duong dan ROOT/tools/hooks/pre-push). Khong doi assertion, ca hay fixture dang co. Khong sua .github/."
  - "Lenh gia: detect-secrets gia tra loi --version la 1.5.0 va command -v binh thuong; khi quet thi tao ba tien trinh mang dau nhan dang rieng moi test trong dong lenh: (a) con truc tiep giu stdout va stderr; (b) tach roi qua subshell thoat ngay, giu stdout va stderr; (c) tach roi qua subshell thoat ngay, KHONG giu stdin, stdout, stderr, thu muc lam viec nam ngoai thu muc quet. (a), (b) tu thoat sau toi da 60 giay, (c) sau toi da 90 giay. Moi tien trinh ghi mot file dau khi khoi chay. Test ngat moi tien trinh mang dau trong finally. Khong chua chuoi giong bi mat."
  - "Ba test moi chi chay tren Windows (os.name != 'nt' thi return, nhu test dang co); assert thoi gian hook <= 20 giay voi ban rut han; test 1 va 2 assert du ba file dau khoi chay (hook qua han truoc khi quet thi test FAIL) va stderr khong co 'WARNING: job object unavailable'; ghi thoi gian do duoc vao run."
  - "done_when 1 → tools/tests/test_hooks_secret.py::test_pre_push_timeout_returns; doi chung tren hook base do REVIEWER chay (DEC-0062 B2)"
  - "done_when 2 → tools/tests/test_hooks_secret.py::test_pre_push_timeout_cleans_up"
  - "done_when 3 → tools/tests/test_hooks_secret.py::test_pre_push_after_timeout"
  - "done_when 4 → verify (toan file test_hooks_secret.py) + gate G11 (tools/tests) + job Verify tren windows-latest"
  - "Truoc commit, quet tung file doi bang quet_profile_hook.py voi --file; findings phai rong (DEC-0054). O3.4 giu tat."
inputs:
  - tools/hooks/pre-push
  - tools/tests/test_hooks_secret.py
read_also:
  - DEC-0051
  - DEC-0054
  - DEC-0061
  - DEC-0062
  - RSK-0007
line_budget: 450
verify: >-
  python -m pytest -q --tb=line tools/tests/test_hooks_secret.py
done_when:
  - "Voi ban hook rut han (3 + 5 giay) va lenh gia qua han co hai tien trinh giu pipe (con truc tiep va tach roi) va mot tien trinh tach roi khong giu pipe, hook tren Windows thoat ma 1 trong <= 20 giay, stderr co 'BLOCKED: command timed out'. Cung test chay voi hook base phai FAIL (doi chung do REVIEWER chay)."
  - "Sau khi hook thoat: khong con tien trinh nao mang dau nhan dang cua lenh gia (liet ke bang Get-CimInstance Win32_Process); khong con thu muc pre-push-scan-* trong TEMP rieng cua test."
  - "Ngay sau lan qua han, chay hook (ban goc, khong rut han) voi scanner gia binh thuong tren cung repo va TEMP cho ALLOW (ma 0)."
  - "Moi test dang co trong tools/tests/test_hooks_secret.py giu ket qua nhu base; tools/tests khong co test hong moi (gate G11); job Verify tren windows-latest pass."
size: "1 session · 2 files"
depends_on: []
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0076 — injection_scan ghi stdout UTF-8; test_diff_mode đạt trên Windows không cần PYTHONUTF8 (G11) · `task/`

```yaml
schema: 1
id: TK-0076
cycle: CYC-08
origin: DEC-0063
assignee: W1
goal: "tools/injection_scan.py luon ghi stdout va stderr bang UTF-8 ke ca khi la pipe tren Windows (cp1252), de ten tep ngoai cp1252 khong lam scanner thoat ma 3 (UnicodeEncodeError); test_diff_mode dat tren Windows khi KHONG dat PYTHONUTF8 va PYTHONIOENCODING."
write_scope:
  - tools/injection_scan.py
  - tools/tests/test_injection_scan.py
constraints:
  - "Chan doan da do tren Windows (Python 3.12.10, locale cp1252, stdout la pipe: sys.stdout.encoding cp1252, utf8_mode 0): test_diff_mode loi o dong 147 (json.loads dau ra rong) vi injection_scan.py thoat ma 3 voi stderr 'loi khong ro: UnicodeEncodeError' khi in ten tep 'tài liệu đã xét.md' bang json.dumps(ensure_ascii=False). Day la loi san pham; run_checks.py che loi nay bang PYTHONUTF8=1 va PYTHONIOENCODING=utf-8 trong injection_step."
  - "tools/injection_scan.py: duoc sua chi de them o dau def main(argv=None): hai lenh sys.stdout.reconfigure(encoding='utf-8') va sys.stderr.reconfigure(encoding='utf-8') (bo qua neu luong khong co reconfigure); khong doi RULES, DRULES, PATTERNS, ALLOWLIST, ma thoat, dinh dang dau ra va ensure_ascii."
  - "tools/tests/test_injection_scan.py: duoc sua ham run() chi de them encoding='utf-8' vao subprocess.run, them tham so tuy chon env=None, va khi env la None thi truyen ban sao os.environ da bo hai bien PYTHONUTF8 va PYTHONIOENCODING; duoc them test moi; khong doi assertion, ca hay fixture dang co. Khong dat PYTHONUTF8 trong test."
  - "Test moi test_stdout_utf8_pipe: tao tep co ten 'tài liệu đã xét.md' (viet bang ma Unicode trong Python) chua mot ca duong (dung POS['P30']); goi run(tmp_path, '--file', ten, '--json', env=e) voi e la ban sao os.environ da bo PYTHONUTF8 va dat PYTHONIOENCODING=cp1252 (bat ky he dieu hanh nao, de ep luong cua tien trinh con ve cp1252); assert ma 0 va path trong JSON dung bang ten. Tren ban base tien trinh con thoat ma 3 o moi he dieu hanh."
  - "Khong sua tools/ci/run_checks.py va .github/ (viec go bo PYTHONUTF8 trong injection_step, neu can, thuoc the khac). Ten tep khong phai UTF-8 hop le (os.fsdecode, Linux) nam ngoai pham vi the nay; reconfigure giu errors mac dinh."
  - "Doi chung (DEC-0045): REVIEWER chay test_diff_mode va test_stdout_utf8_pipe tren Windows voi tools/injection_scan.py thay bang ban base; ca hai PHAI FAIL (exit 3); ghi ly do FAIL. Ngoai ra job Verify tren windows-latest phai pass (do REVIEWER va CI xac nhan, khong phai bang chung cua WORKER)."
  - "Truoc commit, quet tung file doi bang quet_profile_hook.py voi --file; findings phai rong (DEC-0054). O3.4 giu tat."
inputs:
  - tools/injection_scan.py
  - tools/tests/test_injection_scan.py
read_also:
  - DEC-0054
  - DEC-0063
line_budget: 60
verify: >-
  python -m pytest -q --tb=line tools/tests/test_injection_scan.py
done_when:
  - "tools/tests/test_injection_scan.py::test_stdout_utf8_pipe"
  - "tools/tests/test_injection_scan.py::test_diff_mode dat khi PYTHONUTF8 va PYTHONIOENCODING khong dat trong moi truong chay pytest"
  - "Moi test dang co trong tools/tests/test_injection_scan.py giu ket qua nhu base (lenh verify xanh)."
size: "1 session · 2 files"
depends_on: []
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0067 — validate: RVW thiếu hoặc rỗng worker_models (sửa TK-0043) · `task/`

```yaml
schema: 1
id: TK-0067
cycle: CYC-08
origin: DEC-0044
assignee: W1
goal: "tools/validate.py: voi RVW co trong diff, worker_models thieu, rong, sai kieu hoac trung lap bao C1 'invalid review record' (ke ca trong ngoai le B3); ngoai ngoai le B3, worker_models thieu hoac rong con bao MODEL_UNKNOWN du run worker nam o base."
write_scope:
  - tools/validate.py
  - tools/tests/test_validate_core.py
constraints:
  - "Doc dung doan tools/validate.py tu dong 'reviews = [' den het ham check (khoang dong 171 den 192 tai base git:25b11fbe) cung ham record() (khoang dong 29 den 37) va model_codes() (khoang dong 60 den 67), va cac test lien quan trong tools/tests/test_validate_core.py (test_dec0039_b3_model_unknown_is_not_a_failure, test_b3_not_applied_outside_scope_or_after_supersession, ham parametrize SAME_MODEL/MODEL_UNKNOWN). Khong doc toan file."
  - "Hien tai dong 181 duyet review.get('worker_models', []) khong kiem kieu: gia tri null hoac so lam validate thoat loi, chuoi duoc duyet tung ky tu, va khi thieu thi danh sach worker rong nen khong bao gi. Sua: KIEM KIEU TRUOC khi duyet. worker_models cua RVW khong phai danh sach khong rong, khong gom chuoi khong rong, hoac co phan tu trung nhau thi bao C1 'invalid review record' (theo harness/schemas/review.schema.json: minItems 1, uniqueItems, phan tu chuoi khong rong) va khong duyet danh sach do. Quy tac C1 nay ap dung o MOI truong hop, ke ca trong ngoai le B3 (task file TK-0067 done_when 1 khong dieu kien); danh sach hop le thi khong bao ma nay."
  - "Ngoai ngoai le B3 (bien exception hien co, DEC-0039 B3): RVW thieu hoac rong worker_models cung bao MODEL_UNKNOWN voi chi tiet 'unknown model for worker_models', ke ca khi run worker o base va khong co trong diff; RVW co worker_models hop le va reviewer_model hop le, khac nhau, thi KHONG bao MODEL_UNKNOWN. Trong ngoai le B3 giu nguyen hanh vi MODEL_UNKNOWN hien co (khong bao MODEL_UNKNOWN); chi them C1 theo rule tren."
  - "Giu nguyen ma, thong diep va dieu kien hien co cua C1 (review limit exceeded), SAME_MODEL, MODEL_UNKNOWN cho cac truong hop khac; khong doi cach tinh limit ba RVW moi chu ky; khong them ma loi moi."
  - "tools/tests/test_validate_core.py: duoc sua de them test moi; duoc sua helper cua test chi khi can them tham so tuy chon; khong doi assertion dang co. Hai test moi phai neu ro cac ca: thieu, danh sach rong, null, chuoi, so, phan tu rong, phan tu trung, danh sach hop le, va ca trong ngoai le B3."
  - "Doi chung (DEC-0045): chay hai test moi tren tools/validate.py base, ca hai PHAI FAIL; ghi vao run. Sau khi sua, chay them 'python tools/validate.py --strict --drift --json --branch <nhanh Run> --open-lead 0' va ghi ket qua vao run; khong co loi moi so voi base."
  - "Truoc commit, quet tung file doi bang quet_profile_hook.py voi --file; findings phai rong (DEC-0054). O3.4 giu tat."
inputs:
  - harness/schemas/review.schema.json
  - harness/MODEL_POLICY.md
  - tools/validate.py
  - tools/tests/test_validate_core.py
read_also:
  - DEC-0039
  - DEC-0044
  - DEC-0063
line_budget: 150
verify: >-
  python -m pytest -q --tb=line tools/tests/test_validate_core.py
done_when:
  - "tools/tests/test_validate_core.py::test_rvw_only_worker_models_schema (RVW thieu, rong, sai kieu, phan tu rong hoac trung worker_models bao C1 'invalid review record'; danh sach hop le khong bao)"
  - "tools/tests/test_validate_core.py::test_rvw_only_model_unknown (ngoai B3: thieu hoac rong bao MODEL_UNKNOWN du run o base; hai model khac nhau da xac minh khong bao; trong B3 khong bao MODEL_UNKNOWN)"
size: "1 session · 2 files"
depends_on: [TK-0043]
fixes: TK-0043
log_level: LOOP
max_loops: 3
```

### TK-0048 — B4a · `task/` 🔒 (phụ lục A–D → RATIONALE.md, DEC-0065) — HỦY (DEC-0067), thay bằng TK-0079

```yaml
schema: 1
id: TK-0048
cycle: CYC-08
origin: DEC-0065
assignee: W1
goal: "Chuyen nguyen van phu luc A-D cua harness/HARNESS.md sang harness/RATIONALE.md; giu neo CONCEPTS va THEORIES chuyen huong trong HARNESS.md; them dong RATIONALE.md vao bang neo POINTER_GRAMMAR; nang VERSION mot muc PATCH."
write_scope:
  - harness/HARNESS.md
  - harness/RATIONALE.md
  - harness/VERSION
  - harness/schemas/POINTER_GRAMMAR.md
  - tools/tests/test_harness_split.py
constraints:
  - "Doc lai dai dong o base luc giao: tu dong '## PHỤ LỤC A' den het file (tai 3c93761 la dong 730 den 1104). Chi doc dong dau, dong cuoi va cac dong ANCHOR, END, tieu de ## trong dai; chi tinh dong tu viet vao line_budget."
  - "Chuyen bang script Python doc va ghi UTF-8, newline \\n; khoi chuyen giong het ban goc tung byte; khong viet lai, khong sua chinh ta, khong them rao (mau phu luc D da nam trong khoi rao yaml co san)."
  - "harness/RATIONALE.md: dong dau la tieu de '# RATIONALE — Phu luc cua HARNESS' va mot cau noi day la phu luc A-D chuyen tu harness/HARNESS.md; sau do la khoi da chuyen."
  - "harness/HARNESS.md: thay khoi da chuyen bang tieu de '## PHỤ LỤC A–D' va bon dong: cap neo CONCEPTS bao mot cau 'Da chuyen sang harness/RATIONALE.md#CONCEPTS'; cap neo THEORIES bao mot cau tuong tu; mot cau noi phu luc C va D o harness/RATIONALE.md. Khong doi dong nao khac cua HARNESS.md, tru dong 'Phiên bản' (dong 10) doi cung so voi harness/VERSION (C12, DEC-0065 B10)."
  - "harness/schemas/POINTER_GRAMMAR.md: chi them dong bang muc 3 '| `harness/RATIONALE.md` | `CONCEPTS` · `THEORIES` |' ngay sau dong cua harness/HARNESS.md; khong doi dong nao khac."
  - "harness/VERSION: nang mot muc PATCH so voi VERSION o base luc giao."
  - "Khong sua file nao khac; khong sua con tro cu o README.md, GLOSSARY.md, extensions, LEAD.md, SPEC hay ban ghi lich su; khong them neo BATCH_RULES vao bang muc 3."
  - "tools/tests/test_harness_split.py (file moi): doc file tai HEAD; bo qua dong nam trong khoi rao (dong mo va dong dong bang ba dau backtick) khi dem neo; kiem (a) moi cap ANCHOR/END khong trung trong moi file harness/HARNESS.md va harness/RATIONALE.md; (b) moi con tro dang 'harness/HARNESS.md#<ten neo>' va 'harness/RATIONALE.md#<ten neo>' (ten neo la chu hoa, so, gach duoi) trong file .md va .yaml cua repo (tru 03_output va 02_work/runs, vi ban ghi run la lich su khong sua) tro toi neo co that; (c) noi dung RATIONALE.md sau dong tieu de bang dung khoi phu luc A-D cua HARNESS.md o commit base ghi trong test bang git show; commit base ghi bang SHA 12 ky tu cua commit base luc giao, khong dung chuoi hex 40 ky tu."
  - "Doi chung (DEC-0045): chay test tren ban sao da xoa cap neo CONCEPTS khoi harness/RATIONALE.md, va tren ban sao co them mot ky tu vao khoi da chuyen; ca hai phai FAIL; ghi vao run."
  - "done_when 1 → tools/tests/test_harness_split.py::test_rationale_moved_verbatim"
  - "done_when 2 → tools/tests/test_harness_split.py::test_harness_anchors_resolve"
  - "done_when 3 → chay rieng, ghi vao run: python tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; tep moi phai ALLOW; quet_profile_hook cho findings rong voi moi tep moi hoac doi. Co hit moi thi dung, bao LEAD."
  - "SHA base trong test (DEC-0066): test tu kiem luc chay git rev-parse --verify <SHA 12 ky tu>^{commit} tra dung mot commit va commit do la base da ghi; khong lay base bang lenh Git dong nhu merge-base."
  - "Truoc khi day nhanh: python tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3); commit tam trong bang chung ghi SHA 12 ky tu. O3.4 giu tat."
inputs:
  - harness/HARNESS.md
  - harness/schemas/POINTER_GRAMMAR.md
  - harness/VERSION
read_also:
  - DEC-0065
line_budget: 250
verify: >-
  python -m pytest -q --tb=line tools/tests/test_harness_split.py
done_when:
  - "harness/RATIONALE.md chua nguyen van phu luc A-D cua HARNESS.md o base; HARNESS.md khong con noi dung do."
  - "Moi neo trong HARNESS.md va RATIONALE.md (ngoai khoi rao) khong trung; moi con tro HARNESS.md#<ten neo> va RATIONALE.md#<ten neo> trong repo phan giai duoc."
  - "validate.py --strict --drift khong co loi moi so voi base; VERSION tang mot muc PATCH."
size: "1 session · 5 files"
depends_on: [TK-0047]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0079 — B4a · `task/` 🔒 (phụ lục A–D → RATIONALE.md, thay TK-0048, DEC-0067)

```yaml
schema: 1
id: TK-0079
cycle: CYC-08
origin: DEC-0067
assignee: W1
goal: "Chuyen nguyen van phu luc A-D cua harness/HARNESS.md sang harness/RATIONALE.md; giu neo CONCEPTS va THEORIES chuyen huong trong HARNESS.md; nang VERSION mot muc PATCH; khong dung toi tep dong bang (xem rang buoc)."
write_scope:
  - harness/HARNESS.md
  - harness/RATIONALE.md
  - harness/VERSION
  - tools/tests/test_harness_split.py
constraints:
  - "Doc lai dai dong o base luc giao: tu dong '## PHỤ LỤC A' den het file (tai 3c93761 la dong 730 den 1104). Chi doc dong dau, dong cuoi va cac dong ANCHOR, END, tieu de ## trong dai; chi tinh dong tu viet vao line_budget."
  - "Chuyen bang script Python doc va ghi UTF-8, newline \\n; khoi chuyen giong het ban goc tung byte; khong viet lai, khong sua chinh ta, khong them rao (mau phu luc D da nam trong khoi rao yaml co san). Digest khoi (moi dong co xuong dong cuoi) chi kiem bang script mot lan luc lam: tinh sha256 khoi o base, so voi gia tri o 03_output/CYC-08/checks/TK-0048_R3_base.txt (dong digest khoi phu luc A-D); lech thi dung, bao LEAD; khop thi ghi ket qua vao bang chung o 03_output (DEC-0068)."
  - "harness/RATIONALE.md: dong dau la tieu de '# RATIONALE — Phu luc cua HARNESS'; cau noi sau do noi day la phu luc A-D chuyen tu harness/HARNESS.md va neu dang con tro 'harness/RATIONALE.md#<ten neo>' cho hai neo CONCEPTS va THEORIES; sau do la khoi da chuyen."
  - "harness/HARNESS.md: thay khoi da chuyen bang tieu de '## PHỤ LỤC A–D' va bon dong: cap neo CONCEPTS bao mot cau 'Da chuyen sang harness/RATIONALE.md#CONCEPTS'; cap neo THEORIES bao mot cau tuong tu; mot cau noi phu luc C va D o harness/RATIONALE.md. Khong doi dong nao khac cua HARNESS.md, tru dong 'Phiên bản' (dong 10) doi cung so voi harness/VERSION (C12, DEC-0065 B10)."
  - "harness/VERSION: nang mot muc PATCH so voi VERSION o base luc giao."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): KHONG sua harness/schemas/POINTER_GRAMMAR.md, tools/tests/data/freeze_manifest.json hay tep nao trong 33 tep A7 cua DEC-0064; khong them dong RATIONALE.md vao bang muc 3 cua POINTER_GRAMMAR."
  - "Khong sua file nao khac; khong sua con tro cu o README.md, GLOSSARY.md, extensions, LEAD.md, SPEC hay ban ghi lich su."
  - "tools/tests/test_harness_split.py (file moi): doc file tai HEAD; bo qua dong nam trong khoi rao (dong mo va dong dong bang ba dau backtick) khi dem neo; kiem (a) moi cap ANCHOR/END khong trung trong moi file harness/HARNESS.md va harness/RATIONALE.md; (b) moi con tro dang 'harness/HARNESS.md#<ten neo>' va 'harness/RATIONALE.md#<ten neo>' (ten neo la chu hoa, so, gach duoi) trong file .md va .yaml cua repo (tru 03_output va 02_work/runs, vi ban ghi run la lich su khong sua) tro toi neo co that; (c) noi dung RATIONALE.md sau dong tieu de va cau dan bang dung khoi phu luc A-D cua HARNESS.md o commit base ghi trong test bang git show; commit base ghi bang SHA 12 ky tu cua commit base luc giao, khong dung chuoi hex 40 ky tu."
  - "Doi chung (DEC-0045): chay test tren ban sao da xoa cap neo CONCEPTS khoi harness/RATIONALE.md, va tren ban sao co them mot ky tu vao khoi da chuyen; ca hai phai FAIL; ghi vao run."
  - "done_when 1 → tools/tests/test_harness_split.py::test_rationale_moved_verbatim"
  - "done_when 2 → tools/tests/test_harness_split.py::test_harness_anchors_resolve"
  - "done_when 3 → chay rieng, ghi vao run: python tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; tep moi phai ALLOW; quet_profile_hook cho findings rong voi moi tep moi hoac doi. Co hit moi thi dung, bao LEAD."
  - "SHA base trong test (DEC-0066): test tu kiem luc chay git rev-parse --verify <SHA 12 ky tu>^{commit} tra dung mot commit va commit do la base da ghi; khong lay base bang lenh Git dong nhu merge-base."
  - "Kiem tep dong bang (DEC-0067): truoc khi day nhanh chay python -m pytest -q tools/tests/test_storage_freeze.py tools/tests/test_trace_open.py phai xanh; tools/tests day du chay nen phai khong co hong moi so voi do nen o base."
  - "Khong hang so hex dai (DEC-0068): khong ghi chuoi hex dai (SHA day du, digest sha256) vao tep nao duoc commit ngoai 03_output, ke ca tools/tests/test_harness_split.py va ban ghi run; test (c) chi so khoi voi base bang git show, khong dung hang so digest. Bang chung o 03_output ghi digest dang sha256:<hex> viet lien trong cau, khong dat trong ngoac kep, khong viet thanh dong key: hex rieng."
  - "Quet bang chung (DEC-0068): truoc commit chay quet_profile_hook --file cho tung tep bang chung o 03_output va tung tep duoc commit; findings phai rong; scan.py moi tep theo quy tac DEC-0066. HARNESS.md co hit ke thua (hai ly do QUARANTINE o base) la ke thua, khong phai loi."
  - "Commit khong BOM (DEC-0068): viet tin commit ra tep UTF-8 khong BOM roi git commit -F; truoc khi day kiem git log -1 --format=%B khong bat dau bang BOM."
  - "Truoc khi day nhanh: python tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3); commit tam trong bang chung ghi SHA 12 ky tu. O3.4 giu tat."
inputs:
  - harness/HARNESS.md
  - harness/VERSION
read_also:
  - DEC-0065
  - DEC-0066
  - DEC-0067
line_budget: 250
verify: >-
  python -m pytest -q --tb=line tools/tests/test_harness_split.py
done_when:
  - "harness/RATIONALE.md chua nguyen van phu luc A-D cua HARNESS.md o base; HARNESS.md khong con noi dung do."
  - "Moi neo trong HARNESS.md va RATIONALE.md (ngoai khoi rao) khong trung; moi con tro HARNESS.md#<ten neo> va RATIONALE.md#<ten neo> trong repo phan giai duoc."
  - "validate.py --strict --drift khong co loi moi so voi base; VERSION tang mot muc PATCH; POINTER_GRAMMAR.md va freeze_manifest.json khong doi."
size: "1 session · 4 files"
depends_on: [TK-0047]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0077 — B4a2 · `task/` 🔒 (mục 8 → DATA_CONTRACT.md, DEC-0065)

```yaml
schema: 1
id: TK-0077
cycle: CYC-08
origin: DEC-0065
assignee: W1
goal: "Chuyen nguyen van muc 8 (Hop dong du lieu, 8.1-8.4) cua harness/HARNESS.md sang harness/DATA_CONTRACT.md; giu tieu de ## 8 chuyen huong trong HARNESS.md; nang VERSION mot muc PATCH."
write_scope:
  - harness/HARNESS.md
  - harness/DATA_CONTRACT.md
  - harness/VERSION
  - tools/tests/test_harness_split.py
constraints:
  - "Doc lai dai dong o base luc giao: tu dong '## 8. Hợp đồng dữ liệu' den truoc dong '## 9.' (tai 3c93761 la dong 601 den 659). Chi tinh dong tu viet vao line_budget."
  - "Chuyen bang script Python doc va ghi UTF-8, newline \\n; cac dong '### 8.1' den '### 8.4' va noi dung cua chung giong het ban goc tung byte, giu nguyen danh so."
  - "harness/DATA_CONTRACT.md: dong dau '# DATA_CONTRACT — Muc 8 cua HARNESS' va mot cau noi nguon; sau do la cac muc 8.1-8.4 da chuyen. Khong them neo."
  - "harness/HARNESS.md: giu dong '## 8. Hợp đồng dữ liệu'; thay noi dung 8.1-8.4 bang mot cau 'Da chuyen sang harness/DATA_CONTRACT.md' va bon dong liet ke 8.1 Schema, 8.2 Ba ket qua kiem tra, 8.3 Cac kiem tra tren moi PR, 8.4 Quy tac khong ghi chu. Khong doi dong nao khac, tru dong 'Phiên bản' (dong 10) doi cung so voi harness/VERSION (C12, DEC-0065 B10)."
  - "harness/VERSION: nang mot muc PATCH so voi VERSION o base luc giao."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): khong sua harness/schemas/POINTER_GRAMMAR.md, tools/tests/data/freeze_manifest.json hay tep nao trong 33 tep A7 cua DEC-0064; khong sua cho nhac 'muc 8.x' o file khac. Truoc khi day nhanh chay python -m pytest -q tools/tests/test_storage_freeze.py tools/tests/test_trace_open.py phai xanh."
  - "Khong hang so hex dai (DEC-0068): khong ghi chuoi hex dai (SHA day du, digest sha256) vao tep nao duoc commit ngoai 03_output, ke ca tools/tests/test_harness_split.py va ban ghi run; test chi so khoi voi base bang git show. Bang chung o 03_output ghi digest dang sha256:<hex> viet lien trong cau, khong dat trong ngoac kep, khong viet thanh dong key: hex rieng."
  - "Quet bang chung (DEC-0068): truoc commit chay quet_profile_hook --file cho tung tep bang chung o 03_output va tung tep duoc commit; findings phai rong. HARNESS.md co hit ke thua (hai ly do QUARANTINE o base) la ke thua, khong phai loi."
  - "Commit khong BOM (DEC-0068): viet tin commit ra tep UTF-8 khong BOM roi git commit -F; truoc khi day kiem git log -1 --format=%B khong bat dau bang BOM."
  - "E20: duoc sua tools/tests/test_harness_split.py de them test; khong doi assertion dang co."
  - "Test moi kiem: (a) DATA_CONTRACT.md chua bon tieu de 8.1-8.4; (b) noi dung 8.1-8.4 giong het khoi o commit so sanh cua test: dung hang so BASE_SHA da co trong tools/tests/test_harness_split.py (SHA 12 ky tu da duoc LEAD quet hook, khoi muc 8 giong het o commit do va o base luc giao; DEC-0069), khong them hang so SHA moi, khong dung chuoi hex 40 ky tu; (c) HARNESS.md con tieu de '## 8.' va dong chuyen huong, khong con noi dung 8.1-8.4."
  - "Doi chung (DEC-0045): chay test moi tren ban sao da xoa tieu de 8.3 khoi DATA_CONTRACT.md; phai FAIL; ghi vao run."
  - "done_when 1 → tools/tests/test_harness_split.py::test_data_contract_moved_verbatim"
  - "done_when 2 → chay rieng, ghi vao run: python tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; tep moi phai ALLOW; quet_profile_hook cho findings rong voi moi tep moi hoac doi. Co hit moi thi dung, bao LEAD."
  - "SHA so sanh trong test (DEC-0066, DEC-0069): test dung lai BASE_SHA co san, tu kiem luc chay git rev-parse --verify BASE_SHA^{commit} tra dung mot commit; khong lay commit bang lenh Git dong nhu merge-base. Khong them hang so SHA hay hex nao khac vao tep commit: muc entropy cua hook phu thuoc tung gia tri (DEC-0069)."
  - "Truoc khi day nhanh: python tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3); commit tam trong bang chung ghi SHA 12 ky tu. O3.4 giu tat."
inputs:
  - harness/HARNESS.md
  - harness/VERSION
  - tools/tests/test_harness_split.py
read_also:
  - DEC-0065
line_budget: 200
verify: >-
  python -m pytest -q --tb=line tools/tests/test_harness_split.py
done_when:
  - "harness/DATA_CONTRACT.md chua nguyen van muc 8.1-8.4 cua HARNESS.md o base, giu danh so; HARNESS.md giu tieu de ## 8 va dong chuyen huong."
  - "validate.py --strict --drift khong co loi moi so voi base; VERSION tang mot muc PATCH."
size: "1 session · 4 files"
depends_on: [TK-0079]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0080 — B4a3 · `task/` 🔒 (luật WORKER 15–18, DEC-0070)

```yaml
schema: 1
id: TK-0080
cycle: CYC-08
origin: DEC-0070
assignee: W1
goal: "Them 4 luat 15-18 vao harness/rules/WORKER.md: -X utf8, validate --strict --drift, quet ke thua, mui ten trong done_check; khong doi luat 1-14."
write_scope:
  - harness/rules/WORKER.md
constraints:
  - "Chen dung 4 dong duoi day, nguyen van tung byte, ngay sau dong bat dau bang '14. Gọi script đúng lúc' (luat 14); khong doi dong nao khac. Khong danh so lai."
  - "Hit ke thua (DEC-0068 B5 muc 4): harness/rules/WORKER.md o base da la QUARANTINE theo scan.py; so ly do theo tung quy tac khong tang la dat, khong phai loi."
  - "Dong 15: 15. Mọi lệnh Python chạy với `-X utf8` (bắt buộc trên Windows), ví dụ `python -X utf8 tools/validate.py …`. Tệp văn bản đọc và ghi bằng UTF-8, xuống dòng `\\n`, không BOM; tin commit cũng không BOM."
  - "Dong 16: 16. `validate` luôn chạy với `--strict --drift`, cùng các đối số task ghi (thường là `python -X utf8 tools/validate.py --base origin/main --strict --drift --open-lead 0 --json`); phải mã 0 và `PASS`. Ghi đúng lệnh đã chạy vào bằng chứng."
  - "Dong 17: 17. Quét kế thừa trước commit: chạy `scan` cho mọi tệp mới hoặc đổi. Tệp đổi không được có lý do mới so với cùng tệp ở base (lý do đã có ở base là kế thừa, chấm như G5); tệp mới phải `ALLOW`; `BLOCK` luôn dừng. Có lý do mới thì dừng, nộp `BLOCKED` với `escalate: yes`."
  - "Dong 18: 18. Mỗi dòng `done_check` có dạng `n → <đường dẫn>`: mũi tên `→` (U+2192), không dùng `->`; đường dẫn phải có trong `evidence` và tồn tại (`validate` kiểm)."
  - "Moi lenh Python chay voi -X utf8. Sua bang script Python doc va ghi UTF-8, giu nguyen kieu xuong dong cua base, khong BOM."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): khong sua tools/tests/data/freeze_manifest.json, tep nao trong 33 tep A7 cua DEC-0064, harness/schemas/POINTER_GRAMMAR.md, harness/schemas/LOG_GRAMMAR.md. Khong sua DEC, DSC, SRC (ban ghi lich su)."
  - "Khong nang harness/VERSION va khong sua harness/HARNESS.md trong the nay; lan nang PATCH gop vao TK-0049 (DEC-0070 B3)."
  - "Khong hang so hex dai (DEC-0068): khong ghi chuoi hex dai vao tep nao duoc commit ngoai 03_output. Bang chung o 03_output ghi digest dang sha256:<hex> viet lien trong cau."
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; quet_profile_hook --file cho findings rong voi moi tep doi va moi tep bang chung. Co hit moi thi dung, bao LEAD."
  - "Commit khong BOM (DEC-0068): viet tin commit ra tep UTF-8 khong BOM roi git commit -F; truoc khi day kiem git log -1 --format=%B khong bat dau bang BOM."
  - "Truoc khi day nhanh: python -X utf8 tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3). O3.4 giu tat."
  - "Doi chung (DEC-0045): chay verify tren ban sao da doi '→' thanh '->' o luat 18; phai FAIL; ghi vao run."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng, ghi vao run: python -X utf8 tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "done_when 3 → chay rieng, ghi vao run: git diff --numstat origin/main...HEAD"
inputs:
  - harness/rules/WORKER.md
read_also:
  - DEC-0070
line_budget: 10
verify: >-
  python -X utf8 -c "import pathlib,re;L=pathlib.Path('harness/rules/WORKER.md').read_text(encoding='utf-8').splitlines();N=[int(m.group(1)) for m in (re.match(r'(\d+)[.] ',l) for l in L) if m];assert N==list(range(1,19)),N;T={n:l for n,l in ((int(l.split('.')[0]),l) for l in L if re.match(r'\d+[.] ',l))};assert '-X utf8' in T[15] and '--strict --drift' in T[16] and 'k\u1ebf th\u1eeba' in T[17] and '\u2192' in T[18] and '->' in T[18]"
done_when:
  - "WORKER.md co luat 15-18 dung nguyen van the; luat 1-14 va mau giu nguyen."
  - "validate.py --strict --drift PASS; git diff --numstat chi co harness/rules/WORKER.md 4/0."
size: "1 session · 1 file"
depends_on: [TK-0077]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0081 — B4a4 · `task/` 🔒 (con trỏ mục 8.x trong 5 tệp `harness/`, DEC-0070)

```yaml
schema: 1
id: TK-0081
cycle: CYC-08
origin: DEC-0070
assignee: W1
goal: "Cap nhat cho nhac 'muc 8.x' trong 5 tep harness/ tro sang tep DATA_CONTRACT cua mục 8 (sau TK-0077); khong doi noi dung khac."
write_scope:
  - harness/CHAT_UX.md
  - harness/GIT_CONVENTIONS.md
  - harness/extensions/README.md
  - harness/tools/README.md
  - harness/tools/BUILD_TASKS.md
constraints:
  - "Chi thay dung cac chuoi duoi day; moi chuoi xuat hien dung mot lan o base luc giao (kiem truoc khi sua, khac thi dung, bao LEAD). Khong doi dong nao khac."
  - "Hit ke thua (DEC-0068 B5 muc 4): harness/GIT_CONVENTIONS.md, harness/extensions/README.md, harness/tools/README.md o base da la QUARANTINE theo scan.py; so ly do theo tung quy tac khong tang la dat, khong phai loi."
  - "Thay trong harness/CHAT_UX.md: '(`harness/HARNESS.md` mục 8.4)' → '(`harness/DATA_CONTRACT.md` mục 8.4)'"
  - "Thay trong harness/GIT_CONVENTIONS.md: 'Cấm (`harness/HARNESS.md` mục 8.4)' → 'Cấm (`harness/DATA_CONTRACT.md` mục 8.4)'"
  - "Thay trong harness/extensions/README.md: 'tuân mục 8.4 như code bàn giao' → 'tuân `harness/DATA_CONTRACT.md` mục 8.4 như code bàn giao'"
  - "Thay trong harness/extensions/README.md: 'của nó (mục 8.4).' → 'của nó (`harness/DATA_CONTRACT.md` mục 8.4).'"
  - "Thay trong harness/tools/README.md: 'lỗi định dạng mục 8.2)' → 'lỗi định dạng `harness/DATA_CONTRACT.md` mục 8.2)'"
  - "Thay trong harness/tools/README.md: 'danh sách ở `harness/HARNESS.md` mục 8.3' → 'danh sách ở `harness/DATA_CONTRACT.md` mục 8.3'"
  - "Thay trong harness/tools/BUILD_TASKS.md: 'Code tuân mục 8.4:' → 'Code tuân `harness/DATA_CONTRACT.md` mục 8.4:'"
  - "Thay trong harness/tools/BUILD_TASKS.md: '`AUTOFIX` theo mục 8.2' → '`AUTOFIX` theo `harness/DATA_CONTRACT.md` mục 8.2'"
  - "Moi lenh Python chay voi -X utf8. Sua bang script Python doc va ghi UTF-8, giu nguyen kieu xuong dong cua base, khong BOM."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): khong sua tools/tests/data/freeze_manifest.json, tep nao trong 33 tep A7 cua DEC-0064, harness/schemas/POINTER_GRAMMAR.md, harness/schemas/LOG_GRAMMAR.md. Khong sua DEC, DSC, SRC (ban ghi lich su)."
  - "Khong nang harness/VERSION va khong sua harness/HARNESS.md trong the nay; lan nang PATCH gop vao TK-0049 (DEC-0070 B3)."
  - "Khong hang so hex dai (DEC-0068): khong ghi chuoi hex dai vao tep nao duoc commit ngoai 03_output. Bang chung o 03_output ghi digest dang sha256:<hex> viet lien trong cau."
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; quet_profile_hook --file cho findings rong voi moi tep doi va moi tep bang chung. Co hit moi thi dung, bao LEAD."
  - "Commit khong BOM (DEC-0068): viet tin commit ra tep UTF-8 khong BOM roi git commit -F; truoc khi day kiem git log -1 --format=%B khong bat dau bang BOM."
  - "Truoc khi day nhanh: python -X utf8 tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3). O3.4 giu tat."
  - "Doi chung (DEC-0045): tra lai cho thay muc 8.3 trong harness/tools/README.md ve ban cu tren ban sao; verify phai FAIL; ghi vao run."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng, ghi vao run: python -X utf8 tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "done_when 3 → chay rieng, ghi vao run: git diff --numstat origin/main...HEAD"
inputs:
  - harness/CHAT_UX.md
  - harness/GIT_CONVENTIONS.md
  - harness/extensions/README.md
  - harness/tools/README.md
  - harness/tools/BUILD_TASKS.md
  - harness/DATA_CONTRACT.md
read_also:
  - DEC-0070
line_budget: 20
verify: >-
  python -X utf8 -c "import pathlib,re;E={'harness/CHAT_UX.md': 1, 'harness/GIT_CONVENTIONS.md': 1, 'harness/extensions/README.md': 2, 'harness/tools/README.md': 2, 'harness/tools/BUILD_TASKS.md': 2};B=[(f,n) for f in E for n,l in enumerate(pathlib.Path(f).read_text(encoding='utf-8').splitlines(),1) if re.search(r'm\u1ee5c 8[.][1-4]',l) and 'DATA_CONTRACT.md' not in l];C={f:len(re.findall(r'DATA_CONTRACT[.]md.? m\u1ee5c 8[.][1-4]',pathlib.Path(f).read_text(encoding='utf-8'))) for f in E};assert not B,B;assert C==E,C"
done_when:
  - "Moi cho nhac muc 8.1-8.4 trong 5 tep tro toi harness/DATA_CONTRACT.md; dem dung so cho thay."
  - "validate.py --strict --drift PASS; git diff --numstat dung: harness/CHAT_UX.md 1/1, harness/GIT_CONVENTIONS.md 1/1, harness/extensions/README.md 2/2, harness/tools/README.md 2/2, harness/tools/BUILD_TASKS.md 2/2."
size: "1 session · 5 files"
depends_on: [TK-0080]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0082 — B4a5 · `task/` 🔒 (con trỏ mục 8.x trong `schemas/` và `01_plan/`, DEC-0070)

```yaml
schema: 1
id: TK-0082
cycle: CYC-08
origin: DEC-0070
assignee: W1
goal: "Cap nhat cho nhac 'muc 8.x' trong 2 tep harness/schemas/ va 2 tep 01_plan/ tro sang tep DATA_CONTRACT cua mục 8; khong doi noi dung khac."
write_scope:
  - harness/schemas/EVOLUTION.md
  - harness/schemas/STATUS_GRAMMAR.md
  - 01_plan/SPEC_ORCA_PROMPT.md
  - 01_plan/SPEC_TOOLS.md
constraints:
  - "Chi thay dung cac chuoi duoi day; moi chuoi xuat hien dung mot lan o base luc giao (kiem truoc khi sua, khac thi dung, bao LEAD). Khong doi dong nao khac. EVOLUTION.md: muc 11 van o harness/HARNESS.md."
  - "Hit ke thua (DEC-0068 B5 muc 4): 01_plan/SPEC_ORCA_PROMPT.md o base da la QUARANTINE theo scan.py; so ly do theo tung quy tac khong tang la dat, khong phai loi."
  - "Thay trong harness/schemas/EVOLUTION.md: 'Theo `harness/HARNESS.md` mục 8.1 và 11.' → 'Theo `harness/DATA_CONTRACT.md` mục 8.1 và `harness/HARNESS.md` mục 11.'"
  - "Thay trong harness/schemas/STATUS_GRAMMAR.md: 'là `REJECT` (mục 8.2).' → 'là `REJECT` (`harness/DATA_CONTRACT.md` mục 8.2).'"
  - "Thay trong 01_plan/SPEC_ORCA_PROMPT.md: 'C14 của harness/HARNESS.md mục 8.3;' → 'C14 của harness/DATA_CONTRACT.md mục 8.3;'"
  - "Thay trong 01_plan/SPEC_TOOLS.md: 'Code tuân `harness/HARNESS.md` mục 8.4:' → 'Code tuân `harness/DATA_CONTRACT.md` mục 8.4:'"
  - "Moi lenh Python chay voi -X utf8. Sua bang script Python doc va ghi UTF-8, giu nguyen kieu xuong dong cua base, khong BOM."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): khong sua tools/tests/data/freeze_manifest.json, tep nao trong 33 tep A7 cua DEC-0064, harness/schemas/POINTER_GRAMMAR.md, harness/schemas/LOG_GRAMMAR.md. Khong sua DEC, DSC, SRC (ban ghi lich su)."
  - "Khong nang harness/VERSION va khong sua harness/HARNESS.md trong the nay; lan nang PATCH gop vao TK-0049 (DEC-0070 B3)."
  - "Khong hang so hex dai (DEC-0068): khong ghi chuoi hex dai vao tep nao duoc commit ngoai 03_output. Bang chung o 03_output ghi digest dang sha256:<hex> viet lien trong cau."
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong duoc co ly do moi so voi ban cung tep o base (cach G5 cham, hit co san la ke thua); BLOCK luon dung; quet_profile_hook --file cho findings rong voi moi tep doi va moi tep bang chung. Co hit moi thi dung, bao LEAD."
  - "Commit khong BOM (DEC-0068): viet tin commit ra tep UTF-8 khong BOM roi git commit -F; truoc khi day kiem git log -1 --format=%B khong bat dau bang BOM."
  - "Truoc khi day nhanh: python -X utf8 tools/ci/run_checks.py --base <SHA base> --head <HEAD> phai ra RUN_CHECKS OK (DEC-0058 B3). O3.4 giu tat."
  - "Doi chung (DEC-0045): tra lai cho thay trong harness/schemas/STATUS_GRAMMAR.md ve ban cu tren ban sao; verify phai FAIL; ghi vao run."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng, ghi vao run: python -X utf8 tools/validate.py --base origin/main --strict --drift --open-lead 0 --json phai ma 0 va status PASS"
  - "done_when 3 → chay rieng, ghi vao run: git diff --numstat origin/main...HEAD"
inputs:
  - harness/schemas/EVOLUTION.md
  - harness/schemas/STATUS_GRAMMAR.md
  - 01_plan/SPEC_ORCA_PROMPT.md
  - 01_plan/SPEC_TOOLS.md
  - harness/DATA_CONTRACT.md
read_also:
  - DEC-0070
line_budget: 20
verify: >-
  python -X utf8 -c "import pathlib,re;E={'harness/schemas/EVOLUTION.md': 1, 'harness/schemas/STATUS_GRAMMAR.md': 1, '01_plan/SPEC_ORCA_PROMPT.md': 1, '01_plan/SPEC_TOOLS.md': 1};B=[(f,n) for f in E for n,l in enumerate(pathlib.Path(f).read_text(encoding='utf-8').splitlines(),1) if re.search(r'm\u1ee5c 8[.][1-4]',l) and 'DATA_CONTRACT.md' not in l];C={f:len(re.findall(r'DATA_CONTRACT[.]md.? m\u1ee5c 8[.][1-4]',pathlib.Path(f).read_text(encoding='utf-8'))) for f in E};assert not B,B;assert C==E,C"
done_when:
  - "Moi cho nhac muc 8.1-8.4 trong 4 tep tro toi harness/DATA_CONTRACT.md; dem dung so cho thay."
  - "validate.py --strict --drift PASS; git diff --numstat dung: harness/schemas/EVOLUTION.md 1/1, harness/schemas/STATUS_GRAMMAR.md 1/1, 01_plan/SPEC_ORCA_PROMPT.md 1/1, 01_plan/SPEC_TOOLS.md 1/1."
size: "1 session · 4 files"
depends_on: [TK-0081]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0086 — B4c1 · `lead/` 🔒 (nối validate vào CI, DEC-0074)

```yaml
schema: 1
id: TK-0086
cycle: CYC-08
origin: DEC-0074
assignee: W1
goal: "Noi validate vao CI: them 2 buoc cuoi trong .github/workflows/verify.yml chay tools/validate.py --strict (C1-C3, C5, C7, C9, C12, C13) va tools/drift_check.py tren PR; chep dung ban trong goi TK0086."
write_scope:
  - .github/workflows/verify.yml
constraints:
  - "Nhanh lead/ (DEC-0074 B1); LEAD thuc hien; OWNER cap lenh 🔒 cho .github/ truoc khi sua."
  - "Chep dung goi: chay python -I -X utf8 <goi>/ap_tk0086.py <goi> tai goc repo; script kiem digest goi va digest verify.yml o base (BASE_SHA256.txt), ghi ban moi. Ra 'AP_TK0086 DAT'. Khong sua tay, khong dinh dang lai."
  - "Giu nguyen 5 buoc cu va thu tu (test_workflow_policy dung steps[3]); chi them 2 buoc cuoi. Khong doi permissions (chi contents: read), runs-on, trigger; khong dung secrets; khong them if hay continue-on-error."
  - "drift_check chay khong --strict: OPEN_LEAD la WARN vi CI khong co quyen doc danh sach PR; LEAD van chay --open-lead tai may truoc khi day (LEAD luat). DEC, C6, VERSION FAIL van lam CI do."
  - "Gia tri tu PR (base.sha, head_ref) chi truyen qua env, khong noi truc tiep vao lenh."
  - "Commit danh tinh tac tu (F50), khong BOM. Truoc khi day: tools/ci/run_checks.py --base <SHA base> --head <HEAD> ra RUN_CHECKS OK."
  - "Gate: python -X utf8 tools/gate.py --base <SHA base> --head HEAD --task TK-0086; set -o pipefail; DAT va ma thoat 0."
  - "Doi chung (DEC-0045): tren ban sao, xoa buoc validate moi; verify phai FAIL; ghi vao bang chung PR."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng, ghi vao than PR: validate --strict --drift --open-lead <so PR lead/ dang mo> --branch <nhanh> ma 0; git diff --numstat origin/main...HEAD ra 9 0 .github/workflows/verify.yml"
  - "done_when 3 → tren chinh PR nay, CI Verify chay 2 buoc moi va xanh (LEAD doc log Actions, ghi vao than PR)"
inputs:
  - .github/workflows/verify.yml
  - tools/validate.py
  - tools/drift_check.py
  - tools/tests/test_hooks_secret.py
read_also:
  - DEC-0074
line_budget: 15
verify: >-
  python -X utf8 -m pytest -q tools/tests/test_hooks_secret.py -k workflow_policy && python -X utf8 -c "from ruamel.yaml import YAML;import pathlib;d=YAML(typ='safe').load(pathlib.Path('.github/workflows/verify.yml').read_text(encoding='utf-8'));s=d['jobs']['verify']['steps'];r=[x.get('run','') for x in s if isinstance(x,dict) and 'if' not in x and not x.get('continue-on-error')];assert any('tools/validate.py --base' in x and x.endswith('--strict') for x in r),r;assert any('tools/drift_check.py --base' in x and '--branch' in x for x in r),r;assert d['permissions']=={'contents':'read'}"
done_when:
  - "test_workflow_policy PASS; verify.yml co 2 buoc moi, khong if, khong continue-on-error, permissions chi contents: read."
  - "validate --strict --drift PASS tai may; numstat dung 9/0 cho .github/workflows/verify.yml."
  - "CI Verify cua PR chay 2 buoc moi va xanh."
size: "1 session · 1 file"
depends_on: [TK-0050]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0087 — B4c2 · `task/` T2 (nen output H3-7, DEC-0075)

```yaml
schema: 1
id: TK-0087
cycle: CYC-08
origin: DEC-0075
assignee: W1
goal: "Nen output H3-7: them tools/luu_output.py (boc lenh, luu nguyen byte dau ra gop vao log ngoai repo, in tom tat co gioi han), test va muc README; chep dung ban trong goi TK0087."
write_scope:
  - tools/luu_output.py
  - tools/tests/test_luu_output.py
  - tools/README.md
constraints:
  - "Nhanh task/ (DEC-0075 B6), hang T2. Khong sua tools/gate.py, tools/validate.py, harness/, 01_plan/, .github/."
  - "Chep dung goi: chay python -I -X utf8 <goi>/ap_tk0087.py <goi> tai goc repo; ra 'AP_TK0087 DAT'. Khong sua tay, khong dinh dang lai. Ma khong co chu thich hay docstring (DATA_CONTRACT 8.4)."
  - "Log thu nghiem chi o thu muc tam ngoai repo; khong commit log."
  - "Commit danh tinh tac tu (F50), khong BOM. Truoc khi day: tools/ci/run_checks.py --base <SHA base> --head <HEAD> ra RUN_CHECKS OK."
  - "Gate: python -X utf8 tools/gate.py --base <SHA base> --head HEAD --task TK-0087 --run-tools-tests --timeout 1800; set -o pipefail; DAT va ma thoat 0. Do thoi gian bang Measure-Command hoac time (DEC-0072 B4)."
  - "Doi chung (DEC-0045): tren ban sao, doi open(path, 'xb') thanh open(path, 'wb') trong tools/luu_output.py; verify phai FAIL (ca khong ghi de); ghi vao bang chung."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng: validate --strict --drift --branch <nhanh> ma 0; git diff --numstat origin/main...HEAD dung 3 dong nhu HUONG_DAN"
  - "done_when 3 → Worker Windows chay verify tren ban da ap, PYTHONPATH rong; ghi he dieu hanh, phien ban Python va ket qua vao bang chung run"
inputs:
  - tools/README.md
  - tools/gate.py
read_also:
  - DEC-0075
line_budget: 260
verify: >-
  python -X utf8 -m pytest -q tools/tests/test_luu_output.py
done_when:
  - "test_luu_output PASS: log khop tung byte va hash, ma thoat tra nguyen, FAIL dau 10 duoi 30, PASS 1 dong, tran 8 KiB, 124/125/127 danh dau LOG_CHUA_DAY_DU, khong ghi de."
  - "validate --strict --drift PASS; numstat dung 3 tep."
  - "verify PASS tren Windows, gom ca het thoi gian co tien trinh con va ca hai lan goi trung ten."
size: "1 session · 3 files"
depends_on: [TK-0050]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0050 — B4c · `task/` (C5, C7, C12, C13 vào validate, DEC-0074)

```yaml
schema: 1
id: TK-0050
cycle: CYC-08
origin: DEC-0074
assignee: W1
goal: "Them kiem C5, C7, C12, C13 (DATA_CONTRACT muc 8.3) vao tools/validate.py qua tep moi tools/c_checks.py va test doi chung; chep dung ban da chot trong goi TK0050."
write_scope:
  - tools/c_checks.py
  - tools/tests/test_c_checks.py
  - tools/validate.py
  - tools/README.md
constraints:
  - "Chep dung goi da chot: chay python -I -X utf8 <goi>/ap_tk0050.py <goi> tai goc repo; truoc do chay sha256sum -c SHA256SUMS.txt trong thu muc goi; script kiem digest goi va digest tools/validate.py, tools/README.md o base (BASE_SHA256.txt, base git:faf31af), chep 2 tep moi, sua 3 cho trong tools/validate.py va 2 cho trong tools/README.md. Ra 'AP_TK0050 DAT'. Khong sua tay, khong dinh dang lai noi dung nao."
  - "Pham vi DEC-0074: C13 Dot 1 chi kiem ban ghi task, run, DEC, RSK, REQ, DSC, RVW; C7 va C13 chi kiem tep them hoac sua trong diff; C12 khi diff cham harness/VERSION hoac harness/HARNESS.md. Khong quet tools/*.py hien co. Khong noi CI (TK-0086). Khong lam H3-7 (TK-0087)."
  - "Khong nang harness/VERSION, khong sua harness/, 01_plan/, .github/ (nhanh task/, DEC-0037 B8)."
  - "Moi lenh Python chay voi -X utf8. Lenh pytest chay khong -I tu goc repo; PYTHONPATH phai rong (goi tools trung ten che namespace package)."
  - "Tep dong bang (DEC-0064 B4, DEC-0067): khong sua tools/tests/data/freeze_manifest.json va 33 tep A7 cua DEC-0064."
  - "Khong hang so hex dai (DEC-0068) trong tep commit ngoai 03_output; bang chung ghi sha256:<hex> lien trong cau."
  - "Quet truoc commit (DEC-0066): scan.py moi tep doi khong co ly do moi so voi base; quet_profile_hook --file findings rong cho moi tep doi va tep bang chung."
  - "Commit khong BOM (DEC-0068), danh tinh tac tu (F50). Truoc khi day: tools/ci/run_checks.py --base <SHA base> --head <HEAD> ra RUN_CHECKS OK."
  - "Gate: python -X utf8 tools/gate.py --base <SHA base> --head HEAD --task TK-0050 --run-tools-tests --timeout 1800; bat set -o pipefail; DAT va ma thoat 0. Ghi thoi gian tools/tests base va head vao run (DEC-0072 B4)."
  - "Doi chung (DEC-0045): tren ban sao, sua tools/c_checks.py de check() tra ve danh sach rong; verify phai FAIL; ghi vao run."
  - "done_when 1 → verify (trace)"
  - "done_when 2 → chay rieng, ghi vao run: python -X utf8 tools/validate.py --base origin/main --strict --drift --open-lead 0 --json ma 0, status PASS; git diff --numstat origin/main...HEAD"
  - "done_when 3 → chay rieng, ghi vao run: python -I -X utf8 <goi>/replay_c_checks.py tools/c_checks.py <SHA base> (dong TOTAL, gom so commit va git:<base>)"
inputs:
  - tools/validate.py
  - tools/README.md
  - harness/DATA_CONTRACT.md
  - harness/HARNESS.md
read_also:
  - DEC-0074
line_budget: 300
verify: >-
  python -X utf8 -m pytest -q tools/tests/test_c_checks.py tools/tests/test_validate_core.py tools/tests/test_validate_c9.py
done_when:
  - "16 test c_checks va test validate core, c9 PASS."
  - "validate --strict --drift PASS; numstat dung: tools/c_checks.py 191/0, tools/tests/test_c_checks.py 112/0, tools/validate.py 6/0, tools/README.md 5/1."
  - "Chay lai tren lich su main: chi bao cac vi pham co that (so dong TOTAL ghi vao run, khong la dieu kien PASS)."
size: "1 session · 4 files"
depends_on: [TK-0049]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0049 — bổ sung ràng buộc (DEC-0070 B2), chép vào thẻ khi viết đầu Bước 4

Lý do: TK-0049 viết lại `harness/rules/LEAD.md` (ở `d39ed19` có 1982 từ, đếm bằng `split()`), và `write_scope` của nó đã có `harness/VERSION` và `harness/HARNESS.md`. Mọi sửa `LEAD.md` trước TK-0049 sẽ bị viết đè. Vì vậy con trỏ mục 8.x trong `LEAD.md`, `HARNESS.md` và luật tự kiểm của LEAD được đưa vào TK-0049, không mở thẻ riêng.

`write_scope` giữ 3 mục: `harness/rules/LEAD.md`, `harness/VERSION`, `harness/HARNESS.md`.

#### Thêm vào `depends_on`
`[TK-0079, TK-0077, TK-0080, TK-0081, TK-0082]`

#### Ràng buộc thêm (LEAD chép vào thẻ khi viết thẻ đầu Bước 4)

1. `LEAD.md` mới có một luật tự kiểm thẻ, nội dung tối thiểu như dưới (khoảng 90 từ, tính trong ngân sách 1300 từ). Số luật do bản viết lại quyết định.

   > NN. Trước khi giao thẻ, LEAD tự kiểm và dán kết quả vào PR sửa thẻ: (1) `write_scope` ≤ 5 mục, không có tệp trong `tools/tests/data/freeze_manifest.json` hay bảng A7 của DEC-0064; (2) không ràng buộc nào bắt ghi hằng số hex dài vào tệp commit; (3) tệp mẫu hoặc bản nháp có thể sinh hằng số đã qua `quet_profile_hook --file`, `findings` rỗng; (4) thẻ ghi rõ tệp có hit kế thừa; (5) mọi SHA hay hex sẽ vào tệp commit, kể cả SHA 12 ký tự, đã quét trước trên một dòng mẫu, `findings` rỗng (DEC-0068 B5, DEC-0069 B4).

2. Mọi chỗ nhắc mục 8.1–8.4 trong `LEAD.md` mới trỏ tới `harness/DATA_CONTRACT.md`. Ở `d39ed19` có hai chỗ (luật 27 và 42); bản viết lại giữ nghĩa, chỉ đổi tệp đích.
3. `HARNESS.md`: thay đúng bốn chuỗi `HARNESS.md` dưới (mỗi chuỗi xuất hiện một lần ở `d39ed19`), cùng dòng `Phiên bản` khớp `harness/VERSION` (C12). Không đổi dòng nào khác.

Danh sách thay (gồm cả hai chỗ trong `LEAD.md` ở `d39ed19`, để đối chiếu):

   - `harness/rules/LEAD.md`: chuỗi cũ `` rà tay theo `harness/HARNESS.md` mục 8.3) `` → chuỗi mới `` rà tay theo `harness/DATA_CONTRACT.md` mục 8.3) ``
   - `harness/rules/LEAD.md`: chuỗi cũ `` rà tay `harness/HARNESS.md` mục 8.3; `` → chuỗi mới `` rà tay `harness/DATA_CONTRACT.md` mục 8.3; ``
   - `harness/HARNESS.md`: chuỗi cũ `` theo danh sách kiểm ở mục 8.3 | `` → chuỗi mới `` theo danh sách kiểm ở `harness/DATA_CONTRACT.md` mục 8.3 | ``
   - `harness/HARNESS.md`: chuỗi cũ `` | Cấm (mục 8.4) | `` → chuỗi mới `` | Cấm (`harness/DATA_CONTRACT.md` mục 8.4) | ``
   - `harness/HARNESS.md`: chuỗi cũ `` ba kết quả mục 8.2; `` → chuỗi mới `` ba kết quả `harness/DATA_CONTRACT.md` mục 8.2; ``
   - `harness/HARNESS.md`: chuỗi cũ `` và phải tuân mục 8.4. `` → chuỗi mới `` và phải tuân `harness/DATA_CONTRACT.md` mục 8.4. ``

4. `harness/VERSION`: nâng một mức so với base lúc giao. Lần nâng này gồm cả thay đổi của TK-0080, TK-0081, TK-0082 (DEC-0070 B3). Ghi rõ trong tin commit.
5. `HARNESS.md` có hit kế thừa (QUARANTINE ở base); `LEAD.md` cũng vậy. So lý do theo từng quy tắc không tăng là đạt.
6. Các ràng buộc chung giống TK-0081: `-X utf8`, tệp đóng băng, không hằng số hex, quét kế thừa, commit không BOM, `run_checks`, `validate --strict --drift --open-lead 0`.
7. Đếm từ: dùng `-X utf8` khi chạy lệnh `verify` của TK-0049 trên Windows.

Không đổi: mục tiêu ≤ 1300 từ, thứ tự prefix H3-2, "không sửa WORKER.md trong task này" (WORKER.md đã sửa ở TK-0080).

### TK-0051 — B5a · `lead/` (bảng đối chứng L5.1, DEC-0077)

```yaml
schema: 1
id: TK-0051
cycle: CYC-08
origin: DEC-0077
assignee: W1
goal: "Ghi bang doi chung L5.1 da che: 16 dong (khung cu git:7ad7aa6 va khung moi tai SHA co dinh; moi khung 3 phien x 2 lan, phien 3 tach LEAD va WORKER) vao 03_output/CYC-08/checks/remeasure_token_usage.md, kem hang tong hop CS1-CS4."
write_scope:
  - 03_output/CYC-08/checks/remeasure_token_usage.md
constraints:
  - "Nhanh lead/ (SRC-0003); khong chay phien trong task, L5.1 da chay; dau vao la ban tom tat da che LEAD dua ngoai repo."
  - "Khong secret, khong duong dan may, khong ten nguoi dung; khong suy model actual tu ten tuyen."
  - "Moi dong bang dang: | khung | phien | lan | vai | tuyen | actual | prompt_tokens | cached_tokens | completion_tokens | CS1 | CS2 | CS3 | CS4 |; khung la khung-cu hoac khung-moi; o khong do duoc ghi n/a kem ly do o muc Ghi chu."
  - "Dau tep ghi: SHA khung cu git:7ad7aa6, SHA khung moi (7 ky tu), diem do (relay, 9Router, noi doc usage), cap model dung cho ca 12 luot. Khong so truc tiep voi L1.1 (DEC-0033)."
  - "Commit danh tinh tac tu (F50), khong BOM; hook profile findings rong; run_checks RUN_CHECKS OK; gate --task TK-0051 DAT, ma 0."
  - "done_when 1 → verify"
  - "done_when 2 → LEAD doi chieu tung dong voi artifact local, ghi vao than PR"
inputs:
  - 03_output/CYC-08/checks/baseline_session_spec.md
read_also:
  - DEC-0033
  - DEC-0077
line_budget: 80
verify: >-
  python -X utf8 -c "import pathlib;t=pathlib.Path('03_output/CYC-08/checks/remeasure_token_usage.md').read_text(encoding='utf-8').splitlines();a=[x for x in t if x.startswith('| khung-cu |')];b=[x for x in t if x.startswith('| khung-moi |')];assert len(a)==8 and len(b)==8,(len(a),len(b));assert all(x.count('|')==14 for x in a+b);assert '7ad7aa6' in '\n'.join(t)"
done_when:
  - "Bang co dung 8 dong khung-cu va 8 dong khung-moi, moi dong 13 cot; ghi SHA hai khung."
  - "Moi so trong bang khop artifact local da che; actual lay tu metadata, khong tu ten tuyen."
size: "1 session · 1 file"
depends_on: [TK-0050, TK-0086]
fixes: ""
log_level: LOOP
max_loops: 3
```

### TK-0052 — B5b · `lead/` (trạng thái E trên H0, nháp Kaizen 2, DEC-0078)

```yaml
schema: 1
id: TK-0052
cycle: CYC-08
origin: DEC-0078
assignee: W1
goal: "Cap nhat trang thai E1-E43 tren H0 theo DEC va bang chung Dot 1; soan nhap goi Kaizen 2 (03_output/CYC-08/checks/KAIZEN2_DRAFT.md) theo SRC-0009, thu cong (Q11)."
write_scope:
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 03_output/CYC-08/checks/KAIZEN2_DRAFT.md
constraints:
  - "Nhanh lead/; khong tao tep 02_work/runs (G9 chi ap task/); RESULT ghi trong than PR."
  - "H0: trang thai theo SRC-0009 muc 4: them cuoi dong '→ ACCEPTED → DEC-nnnn' hoac '→ REJECTED'; khong co DEC tren main thi de trong. Khong sua noi dung E; khong dung lai ma; de xuat moi danh tu E44."
  - "E27-E43: trang thai lay tu DEC-0032 (ACCEPTED, DEFERRED Dot 2 ghi '→ ACCEPTED → DEC-0032 (hoan Dot 2)', REJECTED); E da lam trong Dot 1 them con tro TK va PR merge (vi du TK-0049 PR #216)."
  - "Moi trang thai moi phai co con tro DEC, PR hoac so do; khong suy doan. E nham giam doc nguyen tep (CS2) ghi 'chua du bang chung do' trong KAIZEN2_DRAFT, khong ghi dat."
  - "KAIZEN2_DRAFT: 5 phan theo SRC-0009 muc 1, tieu de '## 1.' den '## 5.'; phan 1-3 tro tep kem SHA main, khong dan nguyen van; phan 4 theo muc 5 (Dinh chinh, So do, Su co moi, Chua thu thap duoc); phan 5 dung prompt khung muc 6, cau hoi P1-Pn co gioi han do dai; thoi gian OWNER de '[OWNER dien]'."
  - "So do lay tu remeasure_token_usage.md (PR #228): khung cu git:7ad7aa6, khung moi git:561d7ef; ket luan o muc xu huong (2 lan moi o); neu ro phien 1 tang prompt, CS3 tang 4 len 12, CS2 chua thu thap duoc; khong so truc tiep voi L1.1 (DEC-0033)."
  - "Khong secret, khong duong dan may, khong ten nguoi dung, khong email; khong hex dai ngoai sha256: va SHA 7 ky tu."
  - "done_when 1, 2 → verify"
  - "done_when 3 → REVIEWER doi chieu tung trang thai E voi DEC va PR, ghi vao than PR"
inputs:
  - 05_memory/upstream/00_tong_quan_upstream.md
  - 03_output/CYC-08/checks/remeasure_token_usage.md
  - 06_sources/SRC-0009_readme-goi-kaizen.md
  - 04_control/decisions/DEC-0032_gsd-dot1.md
read_also:
  - DEC-0031
  - DEC-0077
  - DEC-0078
  - 02_work/cycles/CYC-08.md
line_budget: 250
verify: >-
  python -X utf8 -c "import pathlib,re;h=pathlib.Path('05_memory/upstream/00_tong_quan_upstream.md').read_text(encoding='utf-8').splitlines();e={i:[x for x in h if x.startswith('- E%d |'%i)] for i in range(1,44)};assert all(len(v)==1 for v in e.values()),[k for k,v in e.items() if len(v)!=1];assert all('DEC-0032' in e[i][0] for i in range(27,44)),[i for i in range(27,44) if 'DEC-0032' not in e[i][0]];k=pathlib.Path('03_output/CYC-08/checks/KAIZEN2_DRAFT.md').read_text(encoding='utf-8');assert all(re.search('^## %d[.]'%i,k,re.M) for i in range(1,6));assert all(s in k for s in ['remeasure_token_usage.md','7ad7aa6','561d7ef','CS2','O5.1'])"
done_when:
  - "H0 co du E1-E43 moi ma mot dong; E27-E43 deu co trang thai tro DEC-0032."
  - "KAIZEN2_DRAFT.md co 5 phan theo SRC-0009 va so do L5.1 kem hai SHA khung; san trinh OWNER cho O5.2-O5.3."
  - "Moi trang thai E moi khop DEC va PR tren main; REVIEWER khac moi model WORKER da lam trong CYC-08."
size: "1 session · 2 files"
depends_on: [TK-0051]
fixes: ""
log_level: LOOP
max_loops: 3
```

### Bước 3–5 — không thẻ YAML trong P6d (Q-E)

Chỉ áp **Bảng delta** (và đồ thị batch). Thẻ YAML đủ trường cho TK-0042…TK-0052 / TK-0055/0056/0059 viết ở đầu mỗi Bước, PR `lead/` riêng, sau khi có số đo L1.1.
Thẻ P5 của TK-0043, 0044, 0046, 0049 **không sửa nghĩa** trong P6d (SAI LỆCH 3).

Thẻ YAML P5 của TK-0042…TK-0052: bản gốc ở `06_sources/SRC-0003_kaizen-chi-tiet-dot1.md` @ `7ad7aa6`; thẻ đầu Bước lấy bản đó làm gốc và chỉ áp Bảng delta (DEC-0033).

---

## 5. CÂU HỎI CHO OWNER

| ID | Câu hỏi | Trạng thái |
|---|---|---|
| Q1 | Path H0–H4 = `05_memory/upstream/`? | ĐÃ TRẢ LỜI — ĐỒNG Ý |
| Q2 | E14 giữ chung hay tách tài khoản máy? | ĐÃ TRẢ LỜI — TÁCH; tài khoản tác tử riêng đã có; kiểm quyền ở O1.3, không tạo mới |
| Q3 | E15 chuyển repo mẹ theo nhóm PROPOSAL? | ĐÃ TRẢ LỜI — ĐỒNG Ý |
| Q4 | 5 quyết định chặn Bước 0: YES/NO từng ý? | ĐÃ TRẢ LỜI — ĐỒNG Ý cả 5 |
| Q5 | Khóa 5 DEC retire = 0007,0012,0014,0028,0029? Đích ACTIVE 15 vs 16? | CHỜ OWNER |
| Q6 | `ag/` free hay trả phí? Model nào trong POOL được dùng cho task T2 theo giới hạn Đợt 1? | CHỜ OWNER |
| Q7 | Số PR mẫu tối thiểu cho warn&gt;20%? | CHỜ OWNER |
| Q8 | `CYC-08` cho Kaizen Đợt 1? | CHỜ OWNER |
| Q9 | VERSION sau B2 bắt đầu `1.0.2`? E25 REJECTED Đợt 1? | CHỜ OWNER |
| Q10 | Chuẩn đếm từ LEAD = `Measure-Object -Word` UTF-8? | CHỜ OWNER |
| Q11 | Tên script dựng gói hay giữ thủ công? | CHỜ OWNER |
| Q12 | Xác nhận điểm đo/baseline trước kết luận Đ5? | CHỜ OWNER |
| Q13 | Chấp nhận **C9 ở cuối Bước 3** (TK-0047) dù KE_HOACH_KAIZEN ghi C9 ở Bước 4? | CHỜ OWNER |
| Q14 | Chấp nhận Bước 2 **3 merge** (2 lead/ + 1 upgrade/) vì giới hạn 5 path? | CHỜ OWNER |
| Q15 | Cho phép cập nhật catalog/probe toàn chuỗi model linh hoạt trước giao WORKER theo `MODEL_LINH_HOAT.md`? | ĐÃ ĐƯỢC THAY THẾ — áp dụng `MODEL_LINH_HOAT.md`; L0.1 probe toàn chuỗi, TK-0040 ghi nhận model đạt |

---
## 6. GIẢ ĐỊNH / CHƯA XÁC MINH

| ID | Loại | Nội dung |
|---|---|---|
| A1 | Giả định | CYC-08 |
| A2 | Giả định | DEC-0031 |
| A3 | Giả định | Path upstream Q1 |
| A4 | CHƯA XN | 15 vs 16 ACTIVE |
| A5 | CHƯA XN | Free/paid `ag/` |
| A6 | Giả định | windows-latest đủ |
| A7 | Giả định | Điểm đo 9Router+relay khóa B1 |
| A8 | Giả định | DSC cố định `DSC-20261121-kzn1.md` |
| A9 | Giả định | Đ5 chạy phiên = L5.1; TK-0051 chỉ ghi bảng |
| A10 | Giả định | Gói Kaizen 2 thủ công tới Q11 |
| A11 | CHƯA XN | `grok-4.5` chưa có catalog; terra thiếu agent-tools mới; không tự ELIGIBLE |
| A12 | Giả định | Tách mục 8 → `DATA_CONTRACT.md` đủ “mục lớn” Đ4-A; nếu HARNESS vẫn quá lớn sau TK-0048, P4 sau/OWNER thêm task lead không mở rộng scope lúc này |

---

## 7. Khung Đợt 2–4 (giữ bảng ngắn)

| Đợt | Trọng tâm | Hướng |
|---|---|---|
| 2 — K4/K5 | An toàn còn lại, định tuyến, WORKER free | Sau Đợt 1 + E14; W1–W4; free chỉ sau đủ điều kiện; scan nguồn ngoài nếu thiếu |
| 3 — K6 | Hạ tầng / khôi phục | Theo số liệu tách lỗi Đợt 1; có thể thu nhỏ nếu hiếm |
| 4 — K7 | OWNER / Brainstorm | Sau `state`+`validate` ổn; ADVISOR/Basic Plan; cắt ngữ cảnh động chỉ nếu tách tĩnh chưa đủ |

---

## 8. Chọn model linh hoạt

Quy tắc đầy đủ, thứ tự dự phòng theo vai, xử lý lỗi giữa loop và ghi nhận nằm trong `MODEL_LINH_HOAT.md` mục 1–5. Đây là nguồn điều hành phân công; model đề xuất trong task chỉ là gợi ý.

Cổng chung cho mọi lượt giao: **POOL từ L0.1 (probe toàn chuỗi)**. Chỉ giao model có trong catalog và có ROUTE_CHECKS `agent-tools` OK mới nhất cho đúng tuyến. Ghi lần giao/đổi vào `SO_GIAO_VIEC.md`. REVIEWER phải khác họ với actual WORKER; actual trùng hoặc `UNKNOWN` thì dừng. Không dùng tên tuyến thay actual.

L0.1 probe toàn bộ chuỗi trong mục 2 của `MODEL_LINH_HOAT.md`; chỉ các model đủ điều kiện theo mục 3 mới vào POOL. Khi lỗi model/tuyến, chỉ fallback sang model kế tiếp đã ở POOL; đổi model không cộng/reset loop. Dừng khi cả chuỗi vai đó không còn model trong POOL.

---
## 9. SẴN SÀNG GIAO

| Task / cổng | Có thể giao khi |
|---|---|
| L0.1 | Trước lượt WORKER đầu: probe agent-tools toàn bộ chuỗi model ở `MODEL_LINH_HOAT.md` mục 2; lập POOL từ những model đạt mục 3. Không đủ kết quả thì không giao model ngoài POOL. |
| TK-0036 | Giao ngay sau L0.1 khi POOL có ít nhất một model WORKER và một REVIEWER khác họ; Q1 đã ĐỒNG Ý. Quét SHARED không secret trước khi chuyển nội dung. |
| TK-0037 | Sau TK-0036 merged; Q2/Q3/Q4 đã trả lời; Q8 về CYC-08 còn chờ OWNER; ghi E14 và RSK-0004 theo quyết định tách. |
| TK-0038 | Sau TK-0037 merged. |
| L1.1 / O1.1–O1.5 | Sau đặc tả TK-0038; ruleset, luật thẻ, secret scanning, push protection và quyền tài khoản riêng được xác minh trước baseline. |
| TK-0039 | Q5 khóa 5 mã và đích ACTIVE; Q14 nếu cần chốt scope/merge. |
| TK-0040 | Sau TK-0039; O2.1 nhóm E; ghi candidate/ROUTE_CHECKS đạt từ L0.1 theo `MODEL_LINH_HOAT.md`. |
| TK-0041 | Sau TK-0040; Q9. |
| TK-0042…0044 | Sau Bước 2 merge; O2.1; model lấy từ POOL chung. |
| TK-0045 | O3.1 lệnh trực tiếp OWNER trước khi mở PR; model lấy từ POOL chung. |
| TK-0046 | Sau khi E4/E6/E9/E22/E24 được chốt. |
| TK-0047 | Q13 YES; sau TK-0046. |
| TK-0048…0050 | L4.0 C9 PASS; Q10 cho TK-0049; Q6 nếu lựa chọn model Gemini bị ảnh hưởng bởi điều kiện free/paid. |
| TK-0051 | L5.1 xong và file đầu vào đã che có mặt. |
| TK-0052 | TK-0051; Q11/Q12. |
| Đ5-C | O5.* hoàn tất. |

Mọi task dùng cùng cổng POOL ở mục 8; model trong cột đề xuất không tự tạo quyền giao. Q15 đã được thay bằng chỉ dẫn `MODEL_LINH_HOAT.md`; không chặn TK-0036 nếu L0.1 đã có cặp model đủ điều kiện trong POOL.

---
## 10. Xử lý rà soát P3

| Dòng review | Đã sửa / chuyển OWNER | Cách xử lý |
|---|---|---|
| TK-0036b sai pattern | Đã sửa | Đổi thành **TK-0037** (bắt buộc); bỏ hậu tố chữ |
| B0b/B1a overlap STATE + 2 lead/ | Đã sửa | B0b=TK-0037; B1a=TK-0038 chỉ ghi `baseline_session_spec.md`; không còn “nếu có” |
| TK-0036 goal/scope lệch; O0.5 một merge | Đã sửa | TK-0036 chỉ H0–H4; TK-0037 DSC/DEC/STATE; O0.5+O0.6 = 2 merge |
| Thiếu trường schema | Đã sửa | Mỗi TK có đủ required schema |
| DSC placeholder | Đã sửa | `05_memory/discussions/2026/DSC-20261121-kzn1.md` |
| TK-0038 không hợp assignee/scope | Đã sửa | Chạy phiên/ảnh → L1.1; TK-0038 chỉ file spec cố định |
| TK-0039 vượt 5 file / follow-up | Đã sửa + Q14 | Tách TK-0039 (5 DEC) và TK-0040 (STATE/catalog/H0); cập nhật 3 merge B2 |
| depends_on chứa O/E/lệnh | Đã sửa | Chỉ TK id; O/E → constraints/inputs/bảng OWNER |
| Bảng tổng vs chi tiết E/lệnh | Đã sửa | Đồng bộ; E/lệnh không nằm depends_on |
| C9 sau tách file | Đã sửa + Q13 | **TK-0047 C9 cuối B3**; ghi sai lệch KE_HOACH |
| Đ4-A thiếu mục lớn/neo | Đã sửa | Thêm `DATA_CONTRACT.md` + danh sách neo nghiệm thu |
| TK-0047 scope có điều kiện WORKER.md | Đã sửa | Scope cố định 3 file; không WORKER.md |
| TK-0049 chạy phiên / local scope | Đã sửa | L5.1 chạy; TK-0051 chỉ path checks cố định |
| Thiếu inputs/outputs path; phụ thuộc P1 | Đã sửa | inputs/write_scope path; P1 chỉ truy vết ở header |
| Assignee không theo mục 5 | Đã sửa | Cột vai `(đề xuất: …)` + W-ID khi xuất file |
| grok-4.5 chưa catalog / đủ điều kiện | Đã thay cổng từng dòng bằng POOL chung; Q15 được thay bởi chỉ dẫn OWNER về model linh hoạt | L0.1 probe toàn chuỗi; model chỉ dùng sau khi vào POOL |
| Tỉ lệ Gemini gắn cứng 7/14 | Đã sửa | Theo `SO_GIAO_VIEC.md` thực nhận |
| REVIEWER chỉ khác route | Đã sửa | Mục 8 preflight actual |
| Không secret trong plan | Đạt — giữ | Giữ scan; không path máy trong write_scope |

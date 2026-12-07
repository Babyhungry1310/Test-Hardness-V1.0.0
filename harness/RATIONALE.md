# RATIONALE — Phu luc cua HARNESS
Phụ lục A–D chuyển nguyên văn từ harness/HARNESS.md. Neo: harness/RATIONALE.md#CONCEPTS và harness/RATIONALE.md#THEORIES.

## PHỤ LỤC A — BẢNG KHÁI NIỆM

<!-- ANCHOR: CONCEPTS -->
| Thuật ngữ (EN) | Mã / ký hiệu | Nghĩa | Mục |
|---|---|---|---|
| Harness | — | Bộ khung lõi vận hành dự án đa mô hình | 1 |
| Owner | `OWNER` | Chủ dự án, con người, người duy nhất được merge | 3.1 |
| Lead | `LEAD` | Model điều phối: brainstorm với OWNER, giữ sổ, review | 3.1 |
| Worker | `WORKER`, `W1`… | Model thực hiện một task | 3.1 |
| Reviewer | `REVIEWER` | Người hoặc model kiểm định độc lập | 3.1 |
| Session type | `ASK`, `RUN`, `CHANGE`, `DISCUSS` | Bốn loại phiên làm việc | 3.3 |
| Standard block | `CONFIRM`, `RESULT`, `MERGE`, `REVIEW`, `QUESTION` | Khối chuẩn: dạng duy nhất của thông điệp cuối phiên | 3.4 |
| Task | `TK-nnnn` | Phiếu việc; gói ngữ cảnh tự thân cho WORKER | 7.1 |
| Run | `TK-nnnn_Rn_<OUTCOME>` | Bản ghi một lần nộp của task | 7.1 |
| Outcome | `DONE`, `BLOCKED`, `CANCELLED` | Kết quả của một lần nộp | 4.1 |
| Loop | `Lnn` | Một vòng "làm → kiểm" khi thực hiện task | 7.3 |
| Span | `Snn` | Một bước trong loop | 7.3 |
| Trace ID | `TK-nnnn.Lnn.Snn` | Mã vết của một loop hoặc span | 4.1, 7.3 |
| Log level | `LOOP`, `SPAN` | Mức chi tiết của log theo vết | 7.3 |
| Log event | `LOOP_START`, `VERIFY_END`… | Mã sự kiện trong dòng log | 7.3 |
| Severity | `DEBUG`, `INFO`, `WARN`, `ERROR` | Mức nghiêm trọng của dòng log | 7.3 |
| Cycle | `CYC-nn` | Một vòng làm – kiểm định của một phần plan | 7 |
| Phase | `BRAINSTORM`, `PLAN`, `EXECUTE`, `VERIFY`, `CLOSE`, `CLOSED` | Giai đoạn của dự án | 7 |
| Brainstorm | `BRAINSTORM` | Phase OWNER và LEAD bàn và chốt hướng làm | 7 |
| Plan | `PLAN`, `PLAN.md` | Phase LEAD tự lập plan cụ thể từ các `DEC` đã chốt; file plan do OWNER duyệt | 6.4, 7 |
| Loop limit | `max_loops` | Giới hạn lặp: mặc định 3 loop mỗi run, 3 vòng kiểm định mỗi chu kỳ | 7, 7.3 |
| Loop trigger | "Start CYC-nn", `loop` | Cách OWNER kích hoạt loop: qua LEAD hoặc chạy script | 3.3, 9 |
| Profile | `SHORT`, `MEDIUM`, `LONG` | Hồ sơ quy mô theo thời gian | 6.3 |
| Gate | `PLAN_GO`, `PASS` | Cổng duyệt plan và cổng nghiệm thu chu kỳ | 7.2 |
| Acceptance sheet | — | Bảng nghiệm thu ở đầu file cổng PASS | 7.2 |
| Decision | `DEC-nnnn` | Bản ghi quyết định | 6.2 |
| Risk | `RSK-nnnn` | Bản ghi rủi ro | 6.2 |
| Request | `REQ-nnnn` | Yêu cầu thay đổi ngoài điều đã chốt | 6.2 |
| Source | `SRC-nnnn` | Nguồn tài liệu đã được OWNER duyệt | 5.1 |
| Discussion record | `DSC-YYYYMMDD-xxxx` | Bản ghi một phiên thảo luận | 6.4 |
| Event | `E1`, `E2`… | Một dòng sự kiện trong `DSC` | 6.4 |
| Event type | `PROPOSAL`, `ASSUMPTION`, `IDEA`, `QUESTION` | Loại sự kiện thảo luận | 6.4 |
| Review record | `RVW-CYC-nn` | Bản ghi kiểm định một chu kỳ | 4.1 |
| Origin | `origin`, `based_on` | Trường truy nguồn: task → `DEC` hoặc plan, plan → `DEC`, `DEC` → `DSC#Ex` | 6.4 |
| Ledger | — | Sổ: tập bản ghi `DEC`, `RSK`, `REQ` | 6.2 |
| Status log | `## Status (newest first)` | Nhật ký trạng thái chỉ-thêm của một bản ghi | 6.2 |
| Cold storage | `superseded/`, `closed/`, `resolved/` | Kho lạnh cho bản ghi đã đóng | 6.2 |
| Anchor | `<!-- ANCHOR: X -->` | Neo đánh dấu một đoạn trong file | 4.2 |
| Pointer | `CODE#ANCHOR` | Con trỏ tới một bản ghi hoặc một đoạn | 4.2 |
| Memory tier | `L0`, `L1`, `L2` | Ba tầng bộ nhớ dự án | 6.1 |
| State / Handover board | `STATE.md` | Trạng thái dự án, bản chiếu cho LEAD | 6.3 |
| Projection | — | Bản chiếu: file sinh ra từ bản gốc, sinh lại được | 6.3 |
| Digest | `digests/`, `topics/` | Bản tóm tắt chu kỳ hoặc chủ đề | 6.5 |
| Write scope | `write_scope` | Danh sách file một task được phép ghi | 7.1 |
| Deviations | `assumptions`, `differences`, `unverified` | Sai biệt của lần nộp so với task | 7.1 |
| Escalation | `escalate`, `escalation` | Báo bế tắc lên LEAD và OWNER | 7.1 |
| No-annotation rule | — | Quy tắc không ghi chú trong bản ghi, dữ liệu, code | 8.4 |
| Project config | `harness.yaml` | Cấu hình dự án: `kind`, `product_paths`, `verify_default`, `log_level`, `max_loops` | 5.1 |
| Project kind | `code`, `doc`, `research`, `mixed` | Loại dự án | 5.5 |
| Product paths | `product_paths` | Vị trí sản phẩm trong repo | 5.5 |
| Squash merge | — | Mỗi PR thành một commit trên `main` | 5.4 |
| Data zone | `Zone 1`, `Zone 2`, `Zone 3` | Ba vùng dữ liệu theo độ nhạy cảm | 5.3 |
| Protected area | 🔒 | Vùng bảo vệ, OWNER phải đọc kỹ khi PR chạm | 5.1 |
| Sign-off file | ✍ | File chỉ có hiệu lực khi OWNER merge | 5.1 |
| Check | `C1`…`C14` | Kiểm tra bằng máy trên mỗi PR | 8.3 |
| Validation result | `PASS`, `REJECT`, `AUTOFIX` | Ba kết quả kiểm bản ghi | 8.2 |
| Scan level | `ALLOW`, `WARN`, `QUARANTINE`, `BLOCK` | Bốn mức xử lý dữ liệu ngoài | 10.2 |
| Call mode | `SETUP`, `AGENT`, `MANUAL` | Ba cách gọi script | 9 |
| Extension | `harness/extensions/` | Phần mở rộng cắm vào khung | 11 |
| Model catalog | `04_control/MODEL_CATALOG.md` | Danh mục mã model cụ thể, nguồn thông tin, ngày cập nhật | 3.5 |
| Model matrix | `04_control/MODEL_MATRIX.md` | Ma trận ưu tiên model theo vai và fallback | 3.5 |
| Tier | `T1`, `T2`, `T3`, `UNRATED` | Hạng model theo chính sách trước DEC-0018; không còn hiệu lực từ DEC-0018 | 3.5 |
| Model role | `BRAINSTORM`, `PLANNING`, `REVIEWER`, `WORKER` | Vai dùng model trong ma trận | 3.5 |
| Summary | `SUMMARY` | Phần tóm tắt dạng dọc đứng trước khối kết thúc | 3.6 |
| Chat / Storage | — | Hai nơi viết với hai bộ quy tắc: trao đổi với OWNER, và file trong repo | 3.6 |
| External data tag | `EXTERNAL_DATA` | Thẻ bọc dữ liệu ngoài khi đưa vào prompt | 10.2 |
| Pre-flight gate | — | Kiểm đầu phiên và trước mỗi commit, push | 10.1 |
| RFC | `RFC-nnnn` | Đề xuất đổi khung còn mở | 7.3 |
| Local store | `<project>.local/` | Thư mục trên máy cho dữ liệu tạm, log, cách ly | 5.2 |
| Theory | `THY-nn` | Lý thuyết nền | Phụ lục B |
| Design choice | `DC-nn` | Lựa chọn thiết kế của khung | Phụ lục C |
<!-- END: CONCEPTS -->

## PHỤ LỤC B — BẢNG LÝ THUYẾT NỀN

<!-- ANCHOR: THEORIES -->
| Mã | Lý thuyết | Nguồn | Áp dụng trong Harness |
|---|---|---|---|
| THY-01 | Orchestrator–Workers; Evaluator–Optimizer | Anthropic, "Building Effective Agents" (2024) | Vai LEAD / WORKER / REVIEWER |
| THY-02 | Lost in the Middle | Liu và cộng sự (2023) | Thông tin then chốt ở đầu file; giới hạn độ dài |
| THY-03 | Progressive Disclosure | Thiết kế tương tác; Jakob Nielsen (NN/g) | Đọc theo tầng; bản đồ đọc |
| THY-04 | Convention over Configuration | David Heinemeier Hansson, Ruby on Rails (2004) | Phân loại phiên; quy ước tên file |
| THY-05 | Single Source of Truth / DRY | Hunt & Thomas, *The Pragmatic Programmer* (1999) | Trỏ mã, không chép nội dung |
| THY-06 | Information Hiding | David Parnas (1972) | Góc nhìn theo vai; task tự thân |
| THY-07 | Tiered memory (MemGPT); Hierarchical Storage Management | Packer và cộng sự (2023); lưu trữ doanh nghiệp | L0 / L1 / L2; kho lạnh |
| THY-08 | Event Sourcing & CQRS | Martin Fowler (2005); Greg Young | Bản ghi chỉ-thêm; `STATE.md` là bản chiếu |
| THY-09 | Principle of Least Privilege | Saltzer & Schroeder (1975) | Phạm vi ghi; giới hạn quyền phiên đọc dữ liệu ngoài |
| THY-10 | Fail-safe Defaults | Saltzer & Schroeder (1975) | Phân vân → `CHANGE`, Zone 2, đưa lên OWNER |
| THY-11 | Defense in Depth | Thực hành an ninh thông tin | Bốn lớp bảo vệ |
| THY-12 | Separation of Duties | Kiểm soát nội bộ (khung COSO) | Người làm không nghiệm thu; chỉ OWNER merge |
| THY-13 | Human-in-the-Loop | Thực hành an toàn hệ thống AI | Brainstorm, cổng và merge do con người |
| THY-14 | Closed-loop Communication (read-back) | Quản trị nguồn lực tổ lái trong hàng không | Khối `CONFIRM` và các khối chuẩn |
| THY-15 | Poka-yoke | Shigeo Shingo, Toyota | Thư mục `.local` ngoài Git; kiểm tra trước merge |
| THY-16 | CRDT — Grow-only Set | Shapiro và cộng sự (2011) | `runs/` chỉ tăng; mã không trùng |
| THY-17 | Lamport Clock | Leslie Lamport (1978) | Số run và số loop = 1 + lớn nhất |
| THY-18 | Architecture Decision Records | Michael Nygard (2011) | Mỗi `DEC` một file; plan dựa trên các `DEC` |
| THY-19 | Single-Writer Principle | Martin Thompson | Chỉ LEAD ghi sổ và cấp mã tuần tự |
| THY-20 | Feature Branch Workflow | Thực hành Git | Nhánh theo task, merge qua PR |
| THY-21 | INVEST | Bill Wake (2003) | Chuẩn sẵn sàng của task |
| THY-22 | Goodhart's Law; Specification Gaming | Goodhart (1975); Krakovna và cộng sự (2020) | Bằng chứng chạy lại được; ghi `unverified`; đánh dấu PR nới test |
| THY-23 | Thiên lệch LLM-as-a-Judge | Zheng và cộng sự (2023) | REVIEWER khác model với WORKER |
| THY-24 | Design by Contract | Bertrand Meyer (1986) | Schema; `done_when`; khối chuẩn |
| THY-25 | Definition of Done / Ready | *Scrum Guide*; thực hành Agile | `done_when`; điều kiện giao task |
| THY-26 | Semantic Versioning | Tom Preston-Werner | Phiên bản khung, schema, sản phẩm |
| THY-27 | Rolling Wave Planning; Pre-mortem | PMI, *PMBOK Guide*; Gary Klein (2007) | Plan chia chu kỳ, task chi tiết cho chu kỳ gần; câu 7 cổng PLAN |
| THY-28 | Stage-Gate | Robert G. Cooper | Cổng PLAN, PASS |
| THY-29 | Single-loop & Double-loop Learning | Argyris & Schön (1978) | Loop sửa sản phẩm; loop đóng thì xem lại task, đặc tả, plan |
| THY-30 | Atomic Notes / Zettelkasten | Niklas Luhmann | Mỗi bản ghi một file, có từ khóa |
| THY-31 | Tóm tắt phân cấp đệ quy | Wu và cộng sự, OpenAI (2021) | Log → `loops` → run → digest chu kỳ → `CORE.md` |
| THY-32 | Plain Language; BLUF | ISO 24495-1:2023; chuẩn viết của Quân đội Hoa Kỳ | Câu hỏi cổng; khối `QUESTION` |
| THY-33 | Ma trận RACI | PMI, *PMBOK Guide* | Bảng ai quyết điều gì |
| THY-34 | Detective Controls | Kiểm soát nội bộ (khung COSO) | Cảnh báo thay đổi nhánh chính |
| THY-35 | Complete Mediation | Saltzer & Schroeder (1975) | Kiểm mọi PR theo nội dung |
| THY-36 | Management by Exception | Thực hành quản trị kiểm soát | Run chỉ ghi sai biệt |
| THY-37 | Goal–Question–Metric | Victor Basili (1994) | Đo ngữ cảnh và token bằng số liệu thật |
| THY-38 | Power of Plain Text | Hunt & Thomas (1999) | Bộ nhớ và log là file văn bản |
| THY-39 | Cool URIs don't change | Tim Berners-Lee, W3C (1998) | Mã bất biến; con trỏ |
| THY-40 | Inverted Index | Manning, Raghavan & Schütze (2008) | Chỉ mục tùy chọn |
| THY-41 | Schema Evolution (tương thích ngược/xuôi) | Kleppmann, *Designing Data-Intensive Applications* (2017) | Nâng đời bản ghi lúc đọc |
| THY-42 | Parse, don't validate | Alexis King (2019) | Ngữ pháp dòng trạng thái và dòng log |
| THY-43 | Repository pattern | Fowler, *Patterns of Enterprise Application Architecture* (2002) | Một cổng đọc/ghi |
| THY-44 | Open–Closed Principle | Bertrand Meyer (1988) | Mở rộng không sửa lõi |
| THY-45 | Microkernel architecture | Buschmann và cộng sự (1996) | Lõi nhỏ + phần mở rộng |
| THY-46 | Indirect Prompt Injection; OWASP LLM01 | Greshake và cộng sự (2023); OWASP Top 10 for LLM Applications | Quét, bọc, giới hạn quyền |
| THY-47 | Retrieval-Augmented Generation | Lewis và cộng sự (2020) | Nạp ngữ cảnh theo con trỏ; neo nguồn `SRC` |
| THY-48 | Unix philosophy | Doug McIlroy (1978) | Script nhỏ, một việc |
| THY-49 | Reference Monitor | James P. Anderson (1972) | Bộ kiểm tra lấy từ nhánh chính |
| THY-50 | Kanban & giới hạn WIP | David J. Anderson (2010) | Mỗi WORKER một task |
| THY-51 | Clean Code: mã tự diễn đạt, ghi chú là dấu hiệu mã chưa rõ | Robert C. Martin, *Clean Code* (2008) | Quy tắc không ghi chú |
| THY-52 | Distributed Tracing: trace và span lồng nhau | Sigelman và cộng sự, "Dapper" (Google, 2010); đặc tả OpenTelemetry | Mã vết task → loop → span |
| THY-53 | Trunk-Based Development: nhánh sống ngắn, nhánh chính luôn phát hành được | Paul Hammant; Forsgren, Humble & Kim, *Accelerate* (2018) | Nhánh theo task, squash merge |
| THY-54 | Circuit Breaker: ngừng thử lại sau một số lần thất bại liên tiếp | Michael Nygard, *Release It!* (2007) | Giới hạn ba lần cho loop và cho chu kỳ |
<!-- END: THEORIES -->

## PHỤ LỤC C — CÁC LỰA CHỌN THIẾT KẾ

| Mã | Lựa chọn | Lý do | Lý thuyết |
|---|---|---|---|
| DC-01 | Bộ nhớ là file Markdown có YAML đầu file, lưu trong Git | Đọc được bằng mọi công cụ sau nhiều năm; so sánh được từng dòng | THY-38, THY-08 |
| DC-02 | Bản ghi chỉ-thêm; bản chiếu sinh lại được | Không mất lịch sử; bản chiếu hỏng thì sinh lại | THY-08, THY-16 |
| DC-03 | Mỗi bản ghi một file; chia theo năm; kho lạnh | Hai nhánh cùng thêm không xung đột; thư mục gốc luôn nhỏ | THY-18, THY-30, THY-07 |
| DC-04 | Một thư mục `.local` cố định, ngoài mọi worktree | Không mất khi dọn worktree; không thể commit nhầm | THY-15, THY-10 |
| DC-05 | Nhánh theo task; squash merge; chỉ OWNER merge | Tách việc song song; một task một commit; giữ bằng chứng duyệt | THY-20, THY-53, THY-12 |
| DC-06 | Lõi tách khỏi phần mở rộng; `harness/` thay nguyên khối | Thêm chức năng và nâng cấp không đụng dữ liệu dự án | THY-44, THY-45, THY-26 |
| DC-07 | Ba tầng bộ nhớ, góc nhìn theo vai | Mỗi vai chỉ đọc phần mình cần | THY-07, THY-06, THY-03 |
| DC-08 | Giới hạn theo số dòng cho phần được nạp; gộp quyết định theo chủ đề | Quyết định hiệu lực tích lũy qua năm; số dòng không phụ thuộc hãng | THY-02, THY-31 |
| DC-09 | Mã bất biến và con trỏ; không số dòng, không đường dẫn tới sổ | Số dòng lệch khi file đổi; đường dẫn gãy khi chuyển kho | THY-39, THY-05 |
| DC-10 | Trạng thái có ngữ pháp riêng, chỉ gồm khóa–giá trị | Trạng thái là thông tin hay tra nhất; máy phải đọc được | THY-24, THY-42 |
| DC-11 | Chỉ mục là bộ tăng tốc tùy chọn | Quy mô nhỏ thì quét thư mục đã đủ nhanh | THY-40 |
| DC-12 | `DSC` chỉ cho phiên `DISCUSS` | Phiên khác đã có chỗ ghi; không ghi trùng | THY-05, THY-36 |
| DC-13 | Brainstorm chốt hướng thành `DEC`; LEAD tự lập `PLAN.md` từ các `DEC`; OWNER duyệt ở cổng PLAN | OWNER quyết hướng đi mà không phải soạn chi tiết; mỗi task truy được về plan và quyết định nguồn | THY-13, THY-18, THY-27, THY-33 |
| DC-14 | Model ghi bản ghi có cấu trúc cuối phiên; script chỉ kiểm định dạng | Lọc theo nghĩa không làm được bằng script thuần | THY-36 |
| DC-15 | Schema là hợp đồng; nâng đời lúc đọc | Chặn lỗi định dạng bằng máy; bản ghi cũ vẫn đọc được | THY-24, THY-41 |
| DC-16 | Một cổng đọc/ghi | Một nơi áp schema, một nơi sửa khi định dạng đổi | THY-43, THY-06 |
| DC-17 | Mã tuần tự chỉ LEAD cấp; bản ghi song song dùng ngày + mã phiên | Tránh trùng mã khi merge | THY-19, THY-16 |
| DC-18 | Mỗi script khai báo cách gọi | Prompt đi thẳng tới tác tử; script không tự chạy | THY-04, THY-15 |
| DC-19 | Nạp ngữ cảnh bằng luật xác định, có nhãn tin cậy | Tìm ngữ cảnh không tốn token; kết quả lặp lại được | THY-02, THY-47 |
| DC-20 | Quét injection là cảnh báo và cách ly, đi kèm giới hạn quyền | Danh sách mẫu luôn lách được | THY-46, THY-11, THY-09 |
| DC-21 | Kiểm vai trong script chỉ chống nhầm; chặn thật là kiểm tra PR | Vai do model tự khai | THY-35 |
| DC-22 | Ghi model thực tế của mỗi phiên | Cổng model có thể đổi model giữa phiên | THY-37, THY-23 |
| DC-23 | Mã và ký hiệu bằng tiếng Anh | Repo đọc được với người dùng và công cụ tiếng Anh | THY-04 |
| DC-24 | Bảo vệ nhánh phía GitHub là lớp chính; hook và chỉ dẫn chỉ chống nhầm | Mọi thứ nằm trên máy của tác tử đều vượt qua được | THY-11, THY-35, THY-49 |
| DC-25 | Tier gắn với mã model cụ thể được OWNER duyệt, không gắn với tên dòng model | Biến thể cùng dòng khác nhau về năng lực và giá | THY-22, THY-33 |
| DC-26 | Hết model phù hợp thì dừng và báo OWNER; REVIEWER luôn khác model thực tế với WORKER của phần được kiểm | Tự dùng model chưa kiểm hoặc để người làm tự kiểm làm mất giá trị của kiểm định | THY-10, THY-23 |
| DC-27 | Chat dạng dọc; storage theo schema; hai bộ quy tắc tách nhau | Người đọc và mục đích khác nhau; file cũ không bị viết lại vì quy tắc trình bày | THY-06, THY-32, THY-41 |
| DC-28 | Tên nhánh kiểm định duy nhất theo chu kỳ, vòng, mã phiên; model là dữ liệu của bản ghi | Model có thể đổi giữa phiên; tên nhánh trùng làm lẫn hai lượt kiểm định | THY-16, THY-39 |
| DC-29 | Dọn nhánh theo hai bước: liệt kê rồi xóa đúng danh sách OWNER duyệt | Xóa là thao tác không hoàn tác được | THY-13, THY-15 |
| DC-30 | `scan` xác định, độc lập, không sửa bản gốc, có giới hạn kích thước và độ sâu giải mã | Kết quả lặp lại được; không làm hỏng dữ liệu; không bị ép chạy vô hạn | THY-46, THY-48, THY-10 |
| DC-24 | Mã vết ba cấp task → loop → span; loop khép bằng lần chạy `verify` | Ranh giới loop do máy xác định, model không phải tự ghi log; thêm span không đổi định dạng | THY-52, THY-17 |
| DC-25 | Log đầy đủ ở máy; chỉ tóm tắt loop lên repo | Log thô lớn và nhiễu; run vẫn cho biết đã thử mấy vòng, vòng nào đạt | THY-31, THY-38 |
| DC-26 | Thông điệp cuối phiên chỉ là một khối chuẩn | Giao việc, review, nghiệm thu đọc trong vài giây và máy đọc được | THY-14, THY-24 |
| DC-27 | Run là bản ghi thuần YAML; bảng nghiệm thu do script sinh | Không có văn xuôi để diễn giải; OWNER nghiệm thu trên một bảng | THY-36, THY-24 |
| DC-28 | Không ghi chú trong bản ghi, dữ liệu và code; lý do ghi vào `DEC` và đặc tả | Đầu ra gọn, một nguồn sự thật cho lý do; ghi chú dễ lệch khỏi mã | THY-51, THY-05 |
| DC-29 | Dự án code: mã nguồn ở vị trí chuẩn của ngôn ngữ, khai báo qua `product_paths` | Công cụ build và test chạy không cần chỉnh; khung không ép cấu trúc lên sản phẩm | THY-04 |
| DC-31 | Giới hạn ba lần cho loop của task và cho vòng kiểm định của chu kỳ; hết giới hạn thì đóng và gom lỗi cho LEAD | Model không lặp vô hạn trên một đặc tả sai; lỗi lặp lại là tín hiệu phải xem lại task hoặc plan | THY-54, THY-29 |
| DC-32 | OWNER kích hoạt loop bằng lời với LEAD hoặc bằng script `loop` | Việc thi công chỉ bắt đầu khi con người ra lệnh; chạy được cả có và không có LEAD trực | THY-13, THY-48 |
| DC-30 | Hai workflow tách rời: kiểm tra của khung không chạy code PR; test của PR chỉ để tham khảo | PR không tự sửa bộ kiểm tra để cho mình qua, mà test vẫn có người chạy lại | THY-49, THY-22 |

## PHỤ LỤC D — MẪU BẢN GHI

**Project config** `harness.yaml`

```yaml
schema: 1
kind: code
product_paths: ["src/", "tests/", "pyproject.toml"]
verify_default: "pytest -q --tb=short"
log_level: LOOP
max_loops: 3
```

**Plan** `01_plan/PLAN.md`

```yaml
---
schema: 1
id: PLAN
date: 2026-11-12
based_on: [DEC-0010, DEC-0011, DEC-0012]
---
## Status (newest first)
- 2026-11-12 | ACTIVE | version: 1
<!-- ANCHOR: CYC_01 -->
## CYC-01
- TK-0001 | Đọc nguồn câu hỏi | depends: none | assignee: W1
- TK-0002 | Kiểm tra dữ liệu đầu vào | depends: TK-0001 | assignee: W2
<!-- END: CYC_01 -->
<!-- ANCHOR: CYC_02 -->
## CYC-02
- TK-0007 | Xuất danh sách bài tập ra .xlsx | depends: TK-0005 | assignee: W1
<!-- END: CYC_02 -->
<!-- ANCHOR: RISKS -->
## Risks
- RSK-0004
<!-- END: RISKS -->
```

**Task** `02_work/tasks/CYC-02/TK-0007.md`

```yaml
---
schema: 1
id: TK-0007
cycle: CYC-02
origin: DEC-0012
assignee: W1
goal: "Xuất danh sách bài tập ra file .xlsx"
write_scope: ["src/export.py", "tests/test_export.py"]
constraints:
  - "DEC-0012: chỉ xuất .xlsx, không dùng macro"
  - "NEVER: không đưa tên thật vào dữ liệu thử"
inputs:
  - "TK-0005 (DONE R1): src/reader.py — load() trả về list[dict]"
read_also: ["01_plan/SPEC_EXPORT.md", "SRC-0002#COLUMNS"]
line_budget: 165
verify: "pytest -q --tb=short tests/test_export.py"
done_when:
  - "File .xlsx mở được, đủ 4 cột"
  - "Đạt 5/5 kiểm tra trong tests/test_export.py"
size: "1 session · 2 files · ~180 lines"
depends_on: [TK-0005]
fixes: ""
log_level: LOOP
max_loops: 3
---
```

**Run** `02_work/runs/TK-0007_R2_DONE.md`

```yaml
---
schema: 1
task: TK-0007
run: 2
outcome: DONE
model: "<lấy từ nhật ký công cụ>"
branch: task/TK-0007-R2
outputs: ["src/export.py", "tests/test_export.py"]
evidence: ["03_output/CYC-02/checks/TK-0007_R2_verify.txt"]
done_check:
  - "1 → 03_output/CYC-02/checks/TK-0007_R2_verify.txt"
  - "2 → ci"
loops:
  - "L04 | FAIL | passed=3 failed=2"
  - "L05 | PASS | passed=5 failed=0"
deviations: {assumptions: [], differences: [], unverified: []}
escalate: no
escalation: {spec: "", problem: "", proposal: ""}
touched_protected: no
keywords: [export-xlsx, exercises]
usage: []
---
```

**Decision** `04_control/decisions/DEC-0012_export-format.md`

```yaml
---
schema: 1
id: DEC-0012
date: 2026-11-11
title: "Xuất bài tập dạng .xlsx"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-02
origin: "DSC-20261111-a1b2#E1"
supersedes: "DEC-0003"
cancels: []
waives: []
affects: [TK-0007, "01_plan/SPEC_EXPORT.md"]
keywords: [export, xlsx]
---
## Status (newest first)
- 2026-11-11 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
<!-- END: CONSEQUENCES -->
```

**Risk** `04_control/risks/RSK-0004_missing-source.md`

```yaml
---
schema: 1
id: RSK-0004
opened: 2026-11-05
title: "Thiếu nguồn số liệu cho chương 4"
related: []
keywords: [source, ch4]
---
## Status (newest first)
- 2026-11-08 | MITIGATING | level: MEDIUM | due: 2026-11-15 | owner: LEAD
- 2026-11-05 | OPEN | level: HIGH | due: 2026-11-15 | owner: LEAD
<!-- ANCHOR: IMPACT -->
## Impact
<!-- END: IMPACT -->
<!-- ANCHOR: RESPONSE -->
## Response
<!-- END: RESPONSE -->
```

**Discussion** `05_memory/discussions/2026/DSC-20261111-a1b2.md`

```yaml
---
schema: 1
id: DSC-20261111-a1b2
date: 2026-11-11
cycle: CYC-02
topic: "Việc của chu kỳ 2 và định dạng bài tập"
model: "<lấy từ nhật ký công cụ>"
keywords: [cycle-scope, export, exercises]
---
## Status (newest first)
- 2026-11-11 | E1 ACCEPTED → DEC-0012
- 2026-11-11 | E3 REJECTED
## Events
- E1 | PROPOSAL | Đổi bài tập sang .xlsx vì Excel online không chạy macro
- E2 | ASSUMPTION | Khoảng 40% người học dùng máy công ty
- E3 | PROPOSAL | Thêm video hướng dẫn cho mỗi chương
- E4 | IDEA | Bộ bài tập nâng cao cho bản sau
- E5 | QUESTION | Người học dùng phiên bản Excel nào là chính?
```

**Review** `03_output/CYC-02/checks/RVW-CYC-02.md`

```yaml
---
schema: 1
id: RVW-CYC-02
cycle: CYC-02
date: 2026-11-20
reviewer_model: "<lấy từ nhật ký công cụ>"
worker_models: ["<model của các run trong chu kỳ>"]
verdict: PASS
items:
  - "TK-0007 | done 2/2 | PASS"
  - "TK-0008 | done 3/3 | PASS"
findings: []
---
```

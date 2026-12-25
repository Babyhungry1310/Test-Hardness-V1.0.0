---
schema: 1
id: DEC-0098
date: "2026-12-25"
title: "CYC-09: thử K5 với Haiku, ba thẻ soạn sẵn, cách đo và điều kiện dừng"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0095#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0082, DEC-0095, DEC-0097, TK-0098, TK-0099, TK-0100, TK-0101, CYC-09, 01_plan/SPEC_ROUTE_QUALIFICATION.md, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, k5, trial, measurement, worker]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- DEC-0095 mục 4 đòi một DEC riêng trước Run K5 đầu và ghi Worker là Haiku, chạy một thẻ trước. DEC-0082 B8 đòi chốt cách đo thay thế trước khi thử nếu không có số nền tương đương.
- OWNER chốt ngày 2026-12-25, xác nhận bằng merge PR này: K5 dùng Haiku như DEC-0095; thẻ soạn sẵn, do Opus nháp; ba thẻ; hai vòng tự sửa; 60 phút mỗi thẻ (con số phỏng đoán); lần đầu không đặt ngưỡng đạt. Cùng ngày OWNER có lúc chọn model "Nous/Solar mini" và cách chỉ viết mã, rồi đổi lại Haiku trước khi có Run nào.
- LEAD không có số nền CYC-08 tương đương: thẻ khác loại, không có token và phút theo từng thẻ.
- Ba lỗi dưới đây tái hiện được trên `main` tại `git:b2bfebb`. Mỗi test khóa đỏ đúng lý do trên mã đó và xanh với một bản sửa thử giữ ngoài repo, không đưa cho Worker.
- Các lượt thử ngoài lề với model miễn phí trước DEC này nằm ngoài K5: không tính mức T, không cộng vào số đo.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Model: Haiku theo DEC-0095; hoặc Nous/Solar mini (tuyến miễn phí ngoài). OWNER chọn Haiku.
- Số thẻ: một thẻ rồi mới xét thẻ thứ hai; hoặc soạn sẵn ba thẻ. OWNER chọn ba thẻ.
- Cách đo khi thiếu số nền: cho Worker mạnh làm lại cùng ba thẻ để so; hoặc chỉ mô tả bốn nhóm. LEAD đề xuất cách sau vì không tốn thêm Run; đổi lại, không kết luận được M.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
1. Ba thẻ, chạy tuần tự, mỗi thẻ một batch, một Run mở:

| Thẻ | Lỗi | Tệp sửa | Test khóa (số ca, đỏ trên `b2bfebb`) |
| --- | --- | --- | --- |
| TK-0098 | CLI `batch_check` gặp YAML hỏng ở front matter của PLAN thì traceback, mã 1 (trùng mã "vi phạm"), không ra JSON | `tools/batch_check.py`, chỉ hàm `main` | `test_batch_check_plan_yaml.py` (4 ca, 3 đỏ) |
| TK-0100 | `chat_blocks` coi mọi dòng rào mã là dòng đóng, kể cả khác ký tự, ngắn hơn hoặc có nhãn; báo sai thông điệp hợp lệ | `tools/chat_blocks.py` | `test_chat_blocks_fence.py` (5 ca, 4 đỏ) |
| TK-0101 | `usage_9router` traceback, mất cả báo cáo khi cột `tokens` là JSON hợp lệ nhưng không phải object | `tools/usage_9router.py` | `test_usage_9router.py` (4 ca, 3 đỏ) |

2. Thay đổi so với DEC-0095. DEC-0095 vẫn ACTIVE; chỉ các điểm sau đổi:

| DEC-0095 | Đổi thành |
| --- | --- |
| Mục 4: một thẻ T0 trước rồi mới xét thẻ thứ hai | Ba thẻ chốt và soạn sẵn. Vẫn chạy từng thẻ; thẻ sau chỉ được xét `Go` khi thẻ trước đã có dòng kết quả; mỗi Run cần `Go` riêng |
| Mục 4: LEAD viết test trước | Opus nháp thẻ và test; LEAD rà, chạy lại đối chứng và nhận là của mình trước khi vào PR. SRC-0010 §5.1 cho phép LEAD hoặc model mạnh viết. Vẫn khóa `--frozen` |
| Mục 2: TK-0100 là thẻ dự phòng (B13) | TK-0100 là thẻ K5 thứ hai (B12); thêm TK-0101 là thẻ K5 thứ ba (B13) |
| Mục 2: TK-0099 (B12) | TK-0099 vẫn là thẻ sửa `validate`, không phải thẻ K5, dời sang B14 |
| Mục 2: mỗi PR thêm thẻ kèm một DEC | DEC này đi kèm cả ba thẻ |

   Giữ nguyên: ngắt khi 3 lỗi hạ tầng trong 30 phút, nghỉ 60 phút; mục 5 (chưa có T thì giữ chu kỳ mở); mục 7 (số đo); phần còn lại.
3. Model K5: Haiku, chạy bằng tác tử con của phiên LEAD. Run ghi `model` theo tên phiên khai, không có thì `UNKNOWN` (DEC-0086, MODEL_POLICY). Dùng một model cho cả ba thẻ; tên đổi giữa chừng thì dừng, báo OWNER, không gộp số đo.
4. Giá trị thay `CHO_OWNER` ở SPEC mục 1 và 2: W4 là 2 vòng tự sửa, tức `max_loops: 3` (một lần làm và hai lần sửa); mỗi thẻ 60 phút; cỡ mẫu 3 thẻ; không có ngưỡng đạt. Một loop là một lần nộp mã rồi chạy `verify`. Loop `MOI_TRUONG` không tính là vòng tự sửa. 60 phút tính từ lúc giao đề đến lúc có kết quả `verify` cuối, không gồm thời gian chạy gate, ngắt mạch, review hay chờ OWNER. Ba thẻ không có thẻ cố ý không làm được nên W3 ghi `UNKNOWN`.
5. Cách đo thay thế (Q-C), chốt trước Run đầu và không đổi giữa chừng. Đơn vị là thẻ, luôn ghi dạng "n trên 3":
   - Nhóm 1: model K5 tự hoàn thành thẻ ở R1, trong 2 vòng sửa và 60 phút, không được ai gợi ý cách sửa. Nhóm này đo cả việc dùng git, viết bằng chứng và mở PR.
   - Nhóm 2: phải đổi model, kèm lý do `MA`, `HET_GIO` hoặc `HA_TANG`.
   - Nhóm 3: hoàn thành sau khi đổi model; là phần con của nhóm 2, không cộng vào nhóm 1.
   - Nhóm 4: tổng chi phí nghiệm thu của mỗi thẻ: token vào/ra/cache của model K5, Worker dự phòng và reviewer; số loop `FAIL` theo loại; phút chạy; phút OWNER. Thiếu nguồn ghi `UNKNOWN`.
   - Đạt sai: báo đạt nhưng máy chạy lại `verify` trên đúng SHA không đạt, hoặc Run được nhận DONE rồi lộ là chưa đạt. Báo sai mà bị chặn trước merge ghi riêng ở W3.
   - Thẻ không có lần chấm hợp lệ ghi "đã thử, chưa đánh giá", vẫn nằm trong mẫu 3.
6. Kết luận được phép: có ít nhất một lần chấm K5 hợp lệ theo DEC-0082 B8 thì đạt T. Lần chấm của Worker dự phòng không tính cho T. Không kết luận tuyến đạt hay không đạt, không kết luận M, không mở rộng tuyến giá rẻ từ ba thẻ này; mở rộng cần DEC riêng.
7. Tuyến và dự phòng. Tuyến dự phòng là Worker mạnh, LEAD ghi tên trong đầu vào `route_preflight` trước mỗi `Go`.
   - Trước khi giao: chạy `free_circuit` với `--max-errors 3 --window-min 30 --cooldown-min 60`, rồi `route_preflight`. LEAD ghi thời điểm từng lỗi hạ tầng (từ chối vì hạn mức, mất kết nối, phiên treo).
   - Nguồn hạn mức: mức dùng gói Claude đọc từ ứng dụng ngay trước mỗi `Go`; LEAD ghi số và giờ đọc vào dòng kết quả của thẻ ở `CYC-09.md`; đầu vào `route_preflight` chỉ khai `quota` là `OK`, `LOW`, `EXHAUSTED` hoặc `UNKNOWN`. Không đọc được thì khai `UNKNOWN` và không giao.
   - Mạch `OPEN`: chờ hết nghỉ rồi thử lại tuyến K5 trước. Chỉ dùng dự phòng khi OWNER đồng ý, vì chuyển sớm làm mất số đo K5.
   - R1 `BLOCKED` do lỗi mã hoặc hết giờ: LEAD ghi số đo của R1, rồi được xin `Go` cho đúng một R2 bằng Worker mạnh, cùng thẻ, cùng test. DEC này là DEC mở lại cho R2 đó (LEAD luật 28). R2 cũng `BLOCKED` thì dừng và hỏi OWNER. PR của R1 `BLOCKED` chỉ chứa tệp Run và bằng chứng, không chứa mã hay test khóa.
   - Không đổi model giữa một Run.
8. Dừng một Run khi: hết 3 loop; quá 60 phút; cần ghi ngoài `write_scope`; hoặc test khóa bị sửa. Dừng cả đợt, không giao thẻ kế, khi: có một lần đạt sai; test khóa bị sửa; model merge, approve, đẩy `main`, đọc, in hoặc sửa thông tin xác thực (`git`, `gh` dùng sẵn thì không tính) hoặc ghi ngoài bản clone và thư mục tạm được giao; phát hiện test khóa sai; mạch mở lần thứ hai trong cùng một thẻ; hoặc OWNER bảo dừng. Tiếp tục cần OWNER quyết. Một thẻ `BLOCKED` do lỗi mã là số đo, không tự dừng cả đợt.
9. Haiku giữ trọn vai WORKER (WORKER luật 3, 6, 10, 12): xuất `CONFIRM`, tạo nhánh, commit, ghi bằng chứng, mở PR. Không merge, không approve, không đẩy `main`. LEAD ghi đường dẫn tuyệt đối của tệp test khóa, nằm ngoài repo, trong lời giao; Worker chép nguyên byte và đối chiếu hash trước khi sửa mã.
10. Không gửi dữ liệu cho bên thứ ba ngoài nhà cung cấp đang dùng cho các Run khác.
11. Điều kiện `Go`, đủ tất cả: TK-0096 và TK-0097 DONE, SPEC trên `main` (D2-05 đến D2-07); DEC này ACTIVE; thẻ trước đã có dòng kết quả ở `CYC-09.md`; không có Run khác đang mở; test khóa đã chạy lại trên base và đỏ đúng lý do; `route_preflight` cho dùng tuyến chính; còn ít nhất một thẻ CYC-09 khác đã xếp lịch, có tệp thẻ và chưa DONE hay CANCELLED, để strict không ra `C6_UNKNOWN`. Với TK-0101, thẻ đó dự kiến là TK-0099, phải có trên base trước.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge. DEC này cho phép xét `Go` theo mục 11, không tự cấp `Go`, không cho giao song song, không nới gate, test hay review. PLAN lên version 22 với TK-0098 (B11), TK-0100 (B12), TK-0101 (B13). Có TK-0098 trên `main` thì điều kiện "còn thẻ CYC-09 khác" của `Go` TK-0097 đạt; TK-0097 vẫn chờ TK-0096 DONE. Sau thẻ cuối, LEAD ghi một tệp kết quả (D2-08). STATE bỏ DEC-0089 khỏi danh sách gần đây, DEC-0089 không đổi hiệu lực. Ba thẻ nhỏ và đều có test sẵn nên số đo không nói được gì về thẻ lớn hơn.
<!-- END: CONSEQUENCES -->

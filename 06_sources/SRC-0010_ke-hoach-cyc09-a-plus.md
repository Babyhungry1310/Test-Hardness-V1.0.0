---
schema: 1
id: SRC-0010
date: "2026-12-14"
title: "Kế hoạch đề xuất CYC-09 (Kaizen Đợt 2), phương án A+: định hướng, thứ tự, cổng và bằng chứng"
decided_by: OWNER
related: [SRC-0004, DEC-0076, DEC-0079, DEC-0080, DEC-0081, RSK-0004]
keywords: [kaizen, dot-2, cyc-09, plan, a-plus, evidence, proposal]
---
# KẾ HOẠCH ĐỀ XUẤT · CHƯA KÍCH HOẠT · KHÔNG PHẢI LỆNH GO

- Tài liệu này chỉ công bố **định hướng**. Merge tài liệu không mở CYC-09, không làm DEC nào có hiệu lực, không phát hành thẻ, không cho phép Run nào bắt đầu.
- Trạng thái vận hành vẫn theo `04_control/STATE.md` và các DEC đang ACTIVE. Khi tài liệu này khác một DEC đang ACTIVE, DEC thắng.
- Lịch batch có hiệu lực chỉ nằm ở neo `CYC_nn_BATCHES` của `01_plan/PLAN.md`. Các bảng thứ tự dưới đây là **dự kiến**, không phải lịch batch.
- **Người đọc:** OWNER và LEAD. Worker không nhận tài liệu này; prompt Worker chỉ gồm thẻ, đoạn neo được thẻ trỏ tới và lệnh `verify`.
- Mọi mã chưa có trên `main` (DEC-0082, DEC-0083, TK-0088…TK-0093) là **mã dự kiến**. LEAD kiểm lại khi cấp chính thức.
- Mốc soạn: `main` = `git:8915eec` (sau #237); `PHASE: CLOSE`, `CYCLE: CYC-08`; DEC cuối trên `main` là DEC-0081; TK cuối là TK-0087; SRC cuối là SRC-0009. scan: chạy trước khi thêm SRC theo LEAD luật 38 (kết quả ghi trong PR).
- Cập nhật 2026-12-14 (lần 2): ba quyết định OWNER (điều kiện mở GĐ2, mục tiêu "chỉ OWNER merge", DEC cổng giữa kỳ); thêm §9 tiếp quản; rút gọn theo review độc lập (bỏ bảng nguồn ngoài repo, phụ lục sửa bản thảo, bản chép D2).
- Cập nhật 2026-12-14 (lần 3) theo review bộ gói L1–L2: định nghĩa T (§7.3), danh sách Run khi chuyển B (§2.5), thứ tự kết luận cổng và điều kiện 5 (§7.1), chuyển giai đoạn theo kết luận (§4.1), ngưỡng BLOCKED (§4.2, §5.1), STATE làm con trỏ (§9.1), trạng thái P0 (§9.2). Các điểm đánh dấu [ĐX] chờ OWNER (lần 5 và lần 6 đã chốt một phần; xem hai dòng đó).
- Cập nhật 2026-12-14 (lần 4) theo review lần 2: chuyển B bằng DEC khắc phục (§2.5); đơn vị ngoại lệ gate là Run, tách khỏi chính sách chạy lại (§4.3); một bảng kết luận cổng, nhãn [QĐ]/[ĐX] tách đúng (§7.1); T kiểm node bắt buộc, M tách kết quả model rẻ khỏi kết quả tuyến (§7.3); kết thúc chu kỳ khi chưa có T (§4.1).
- Cập nhật 2026-12-14 (lần 5): ghi năm quyết định OWNER Q-A, Q-B, Q-C, Q3, Q17 thành [QĐ] và viết lại các câu liên quan (§2.5, §4.2, §4.3, §4.3a, §5.1, §7.1 điều 8, §7.3, §8, §9.2). Thứ tự xét kết luận cổng (§7.1) vẫn là [ĐX].
- Cập nhật 2026-12-14 (lần 6), xử lý K2 theo OWNER: giữ nguyên Q3, Q17; câu mở rộng ngoại lệ dùng đúng lời OWNER; tách hệ quả vận hành khỏi khối [QĐ Q3] (§4.3b); R2 không mặc định cần DEC riêng; không hợp thức hóa ngoại lệ hồi tố; đưa lệnh gate thay thế về đúng §4.3; đồng bộ §7.1 điều 8, §8.1, §9.2.
- Cập nhật 2026-12-15 (lần 7) theo review Grok bộ gói v5: tách khỏi khối [QĐ Q3] các câu OWNER chưa quyết (lệnh gate thay thế, phép kiểm bù, "mọi Run dùng `gate --task`") và gắn [ĐX]; §4.3b tách sự thật đã kiểm khỏi hệ quả, thêm cách đọc mốc hết hạn khi Run đang mở [ĐX]; §7.1 câu sau NO-GO [ĐX]; §4.1 gắn [ĐX] cho đường đóng khi chưa có T; §3.1 sửa câu tiền tố `--frozen`.
- Cập nhật 2026-12-15 (lần 8) theo nhận định review của Grok và Astra (phương án b): bỏ câu sau bảng kết luận cổng ở §7.1; không thêm đường REPLAN cho NO-GO mức 1–2; §2.5 ghi rõ REPLAN dùng cho BLOCKED lần hai và kết luận cổng mức 3, "xét chuyển B" chưa phải "đã chuyển B".
- Cập nhật 2026-12-15 (lần 9): OWNER xác nhận nguyên văn Q19 (cách đọc mốc hết hạn ngoại lệ, §4.3b) và Q20 (bỏ câu sau bảng kết luận cổng ở §7.1; gạch "Chuyển B khác REPLAN" ở §2.5); hai nội dung chuyển từ [ĐX] sang [QĐ], không đổi câu chữ. Theo review Grok bộ gói v7: thêm trỏ từ §4.3 tới §4.3b cho mốc hết hạn; viết lại câu [ĐX] "sau khi TK-0092 merge" ở §4.3b cho một nghĩa.
- Nhãn: **[QĐ]** quyết định OWNER đã ghi nhận · **[LUẬT]** quy tắc đang hiệu lực trên `main` · **[ĐÃ KIỂM]** quan sát có lệnh hoặc tệp làm căn cứ · **[ĐX]** đề xuất · **[GĐ]** giả định.

## Cách đọc

| Phần | Nội dung | Tầng |
| --- | --- | --- |
| 1 | Nguồn | — |
| 2 | Định hướng | L1 |
| 3 | Hiện trạng kỹ thuật: có sẵn và còn thiếu | L1 |
| 4 | Kế hoạch theo giai đoạn và thứ tự | L2 |
| 5 | Chiến lược sáu thẻ nền và D2 | L3a |
| 6 | Bằng chứng | L3a, L3b, L3c |
| 7 | Điều kiện mở, đóng; N, T, M | L1 |
| 8 | Rủi ro, quay lui, quyết định chờ OWNER | L1 |
| 9 | Tiếp quản từ repo; trạng thái các vấn đề P0 | — |

Quy ước tên để không nhầm:
- **Tầng** L1, L2, L3a, L3b, L3c chỉ loại thông tin.
- **Giai đoạn** GĐ1, GĐ2, GĐ3 chỉ thời gian triển khai.
- **PR chuẩn bị** đặt tên PT-1…PT-5; **lượt Run** trong giai đoạn 3 đặt tên Lượt-1…Lượt-6; hậu tố `R1` luôn là số Run **của một thẻ** (ví dụ TK-0089 R1).

<!-- ANCHOR: SOURCES -->
## 1. Nguồn
- Bản nền: Đề xuất Đợt 2 V3 của OWNER và bản mô tả U-01…U-14 (bản 7), cả hai ngoài repo; nội dung cần dùng đã hợp nhất vào đây.
- Trong repo tại `git:8915eec`: `harness/HARNESS.md` §5.3, luật vai LEAD và WORKER, `harness/MODEL_POLICY.md`, PLAN, STATE, SRC-0004, DEC-0076, DEC-0079, DEC-0080, DEC-0081, RSK-0004, RVW-CYC-08.
- Dự thảo DEC-0082 (gói PR B1 bản 2) và kết quả K4 bước 1 (bản đã che): ngoài repo, chưa có hiệu lực; K4 vào repo qua TK-0090.
- Bằng chứng K4 (a) gốc đã mất, chỉ còn ghi chú; không tái tạo.
<!-- END: SOURCES -->

<!-- ANCHOR: DIRECTION -->
## 2. Định hướng (L1)

### 2.1 Vấn đề từ CYC-08
1. Tác tử có quyền ghi repo và `main` không bắt buộc lượt duyệt, nên việc "OWNER giữ quyền merge" chỉ dựa vào tự giác [ĐÃ KIỂM trên bản xuất K4 đã che].
2. CI không chạy `tools/tests`; một PR `lead/` sửa catalog từng làm hỏng test mà CI vẫn xanh (#233, sửa ở #237) [ĐÃ KIỂM].
3. Test do Worker tự viết từng lọt lỗi (TK-0087, DEC-0076).
4. Lỗi môi trường Windows (`sh`, `PYTHONPATH`) bị tính như lỗi mã, làm đổi model sai.
5. `gate.py --task` chỉ đọc thẻ trong SRC-0003; thẻ đặt ở `02_work/tasks/` làm gate trả mã 2 (đã gặp ở TK-0049) [ĐÃ KIỂM].
6. `batch_check` không được công cụ nào gọi; lịch batch thật nằm rải ở SRC.
7. LEAD mất phiên nhiều lần; OWNER phải chép tay bối cảnh.

### 2.2 Mục tiêu
CYC-09 chứng minh được: **một thẻ nhỏ giao cho model rẻ được chấm đạt hoặc không đạt bằng máy, trên đúng SHA, với test do người khác viết; và không tác tử nào tự đưa được thay đổi vào `main`.**

### 2.3 Phạm vi
- **Trong:** bốn việc nền của bản mô tả (lịch batch một nguồn, sửa `luu_output`, preflight môi trường, K4 chỉ đọc); hai việc nền thêm (gate đọc thẻ từ `02_work/tasks`, CI chạy `tools/tests`); D2-01…D2-10 của SRC-0004; thử K5 trên 3 thẻ T0 trong W1–W4.
- **Bàn giao khi mất phiên:** giữ cách hiện hành (ref trên remote + tệp Run đã commit). U-14 lần 2 đạt trên repo thử, chưa kiểm vế PR; không thêm khối trạng thái mới.

### 2.4 Hoãn và ngoài phạm vi
- **Ngoài phạm vi CYC-09:** khối `TURN`, lease, nhịp tim, ngữ cảnh động, giám sát ngưỡng context, `trace`/`budget`/`state`, nhánh `batch/`, script tự xếp mức PR, chọn test theo đồ thị import, kho bài học, tự cải thiện, tái cấu trúc Git Tree, tự động dọn dữ liệu.
- **Không mở lại [QĐ]:** điểm dừng 15% (DEC-0079 B2).
- **Lịch điều tra nguyên nhân 15% [ĐX]:** hoãn sang Đợt 3 bằng một dòng DEC.
- **Hoãn:** giảm tỷ lệ review mức 2 (giữ 100% suốt CYC-09); xác minh mã model của reviewer ngoài (chuyển sang D2-06); đồng bộ X1/X2 của RVW-CYC-08 nếu không còn chỗ trong PR quyết định.
- **Tự học sau Kaizen:** chỉ giữ dữ liệu sẵn có trong Run, DEC cổng và RVW (loại lỗi, số lần sửa, model thực tế, lỗi lọt); chưa xây gì. Test thăm dò của Worker ở local, không là bằng chứng.

### 2.5 Phương án A+ và lý do chưa tách CYC-10
- **A+ [QĐ]:** một CYC-09, một cổng giữa kỳ. Trước cổng: một Run mở tại một thời điểm, chỉ Worker mạnh, OWNER đọc 100%. Sau cổng: mới giao song song và thử model rẻ.
- **Chưa tách CYC-10** vì: rủi ro trước cổng đã giới hạn bằng luật một Run và review 100%; tách chu kỳ thêm một lần đóng (gate, digest, RVW) mà không giảm rủi ro tương ứng.
- **Chuyển sang phương án B** (có thể tách CYC-10) khi: có thay đổi vào `main` không qua OWNER; một lần chấm đạt sai; điều kiện quyền ở cổng không đạt. OWNER tuyên bố bằng DEC.
- **Khi chuyển B [QĐ 2026-12-14, Q-B]:** dừng giao Run mới cho tới khi OWNER phê duyệt **DEC khắc phục**. DEC đó phải ghi: trạng thái thực tế tại lúc chuyển B; danh sách Run, PR và thao tác được phép; các phụ thuộc cần giữ để khắc phục; điều kiện thoát B và trở lại kế hoạch. TK-0090, TK-0092, TK-0093 chỉ là danh sách tham khảo cho người soạn DEC, **không** phải danh sách được mở sẵn (để đối chiếu: TK-0092 phụ thuộc TK-0089; TK-0090 phụ thuộc TK-0092; TK-0093 phụ thuộc TK-0090; đổi quyền còn cần PT-4 và O-1). Không tự mở rộng quyền, không bỏ phụ thuộc. [ĐX] Chưa có đường thực hiện an toàn thì giữ NO-GO.
- **Chuyển B khác REPLAN [QĐ 2026-12-15, Q20]:** NO-GO mức 1–2 (§7.1) dẫn tới **xét** chuyển B; chỉ **đã chuyển B** khi OWNER phê duyệt DEC khắc phục, và điều kiện thoát B chỉ nằm ở mục này. REPLAN là một DEC khác, dùng khi `BLOCKED` lần hai (§4.3a) hoặc khi kết luận cổng ở mức 3 (§7.1); không dùng REPLAN thay cho DEC khắc phục ở NO-GO mức 1–2. Cả hai không lấy ba mã tham khảo ra mở sẵn.

### 2.6 Giả định
- [GĐ] OWNER có tối đa 90 phút mỗi ngày. Không lập lịch theo ngày khi chưa có số đo phút OWNER của CYC-08.
- [GĐ] D2-03…D2-10 không trùng phạm vi ghi đến mức chặn song song; kiểm lại khi lập bảng D2 → TK.
<!-- END: DIRECTION -->

<!-- ANCHOR: CAPABILITY -->
## 3. Hiện trạng kỹ thuật: có sẵn và còn thiếu

### 3.1 Gate (`tools/gate.py` v5)
| Kiểm | Có sẵn [ĐÃ KIỂM tại `git:8915eec`] | Thiếu hoặc yếu |
| --- | --- | --- |
| Nguồn thẻ (`--task`) | Đọc khối YAML trong SRC-0003 tại base | Không đọc `02_work/tasks/`; thẻ CYC-09 sẽ trả mã 2 |
| G1 phạm vi | Đếm path trong `write_scope`, trần mặc định 5; tệp `02_work/runs/TK-nnnn_Rn_*.md` và `03_output/CYC-nn/checks/*` (thư mục phẳng) được phép ngoài phạm vi | Tệp test khóa đi trong PR Run phải nằm trong `write_scope` và bị tính path (chọn cách này ở §5.1) |
| G6 `--frozen PATH=HASH` | So tiền tố SHA-256 của tệp tại head | Tiền tố rỗng luôn PASS; tiền tố ngắn hơn 12 hex vẫn được nhận nếu khớp đầu chuỗi (1 ký tự sai thì FAIL, đã chạy lại 2026-12-15) |
| G7 `--run-verify` | Chạy `verify` của thẻ | Không có thẻ (dùng `--scope`) thì chỉ WARN, gate vẫn ĐẠT |
| G9 tệp Run | Kiểm có tệp Run khi có `--task` | Bị bỏ qua khi dùng `--scope` |
| G11 `--run-tools-tests` | Chạy `tools/tests` ở base và head, chấm chênh lệch | Chỉ chạy khi người nhớ thêm cờ |

### 3.2 CI (`.github/workflows/verify.yml`)
- Có: chạy khi có `pull_request`, `windows-latest`, checkout đúng SHA head của PR; chạy `test_hooks_secret.py`, `run_checks`, `validate`, `drift_check` [ĐÃ KIỂM].
- Thiếu: không chạy `tools/tests`; không chạy khi có thay đổi trên `main` sau merge.

### 3.3 Bản ghi Run
- `run.schema.json` không cho khóa lạ; C13 kiểm khóa lạ [ĐÃ KIỂM]. Trường `loops` cho phép thêm cặp `khóa=giá trị`. Tệp Run ≤ 45 dòng (C7).
- Log đầy đủ theo HARNESS §5.3 ở `<project>.local/logs/`, thử trung gian ở `<project>.local/scratch/` (WORKER luật 4).

### 3.4 Quyền GitHub (K4 bước 1, bản đã che)
- Báo cáo `github_audit.py`: **7 PASS, 1 FAIL (dòng 3), 1 UNKNOWN (dòng 4)**, mã thoát 1.
- Phán đoán rủi ro, tách khỏi đầu ra máy: dòng 4 theo tham số thực là 0 lượt duyệt bắt buộc và không bắt CODEOWNERS duyệt; cùng vai `write` của tác tử, tác tử có thể merge PR của mình. Dòng 3: ruleset `main` cho OWNER bypass luôn, lệch quy tắc 3 của MAIN_PROTECTION.
- Ruleset `main` hiện có ba luật: cấm xóa, cấm đẩy không fast-forward, bắt buộc PR với 0 lượt duyệt. **Không có luật bắt buộc CI đạt** (required status checks) [ĐÃ KIỂM trên bản xuất]. Repo công khai, chủ là tài khoản cá nhân; tác tử là collaborator vai `write`.
- Ruleset thẻ `cycle/*` đã dùng luật `update` (Restrict updates) với ngoại lệ là đúng tài khoản OWNER [ĐÃ KIỂM trên bản xuất]: loại luật này và kiểu ngoại lệ theo tài khoản đã hoạt động trên repo này.
- B4: token OWNER từng nằm trong kho thông tin xác thực dùng chung trên máy chạy tác tử; đã gỡ. Bằng chứng trước khi gỡ (a) chỉ còn ghi chú.
- `KHOP 9/9` của `k4_tool.py verify` chỉ chứng minh báo cáo **tái lập** được từ bản xuất, không chứng minh cấu hình an toàn.

### 3.5 Số nền B11 tại `git:8915eec` [ĐÃ KIỂM theo hồ sơ]
- Linux: `tools/tests` 678 passed, 1 skipped, khoảng 141 giây.
- Windows (không có `sh` trên PATH): 676 passed, 1 failed (`test_hooks.py::test_pre_push_reject_and_allow`, lỗi môi trường), 2 skipped, khoảng 615 giây; có `sh` thì node đó đạt.
- Chạy `pytest` dưới `python -I` làm `test_preflight_main.py` lỗi thu thập; không dùng `-I` cho `verify` [ĐÃ KIỂM].
<!-- END: CAPABILITY -->

<!-- ANCHOR: SCHEDULE -->
## 4. Kế hoạch theo giai đoạn (L2)

### 4.1 Ba giai đoạn
| Giai đoạn | Sản phẩm | Điều kiện bắt đầu |
| --- | --- | --- |
| GĐ1 Công bố định hướng | Tài liệu này | Đang làm; xong khi PR tài liệu merge, rồi "GĐ1 hoàn thành, chờ OWNER GO GĐ2" |
| GĐ2 Chuẩn bị framework | DEC mở chu kỳ, thẻ, sửa gate/CI/preflight, K4 vào repo, các việc nền | Đủ sáu điều kiện dưới đây và GO GĐ2; merge tài liệu này **không** đủ |
| GĐ3 Vận hành | Giao Worker, batch D2, thử K5, kết luận N/T/M | DEC giữa kỳ kết luận GO (§7.1). Kết thúc: [QĐ Q-A] `CYC-09_PASS` chỉ khi có N và T; hoặc [ĐX] đóng "nền xong, mục tiêu model rẻ chưa đánh giá" kèm DEC hoãn khi chưa có T (§7.3) |

GĐ2 và GĐ3 nối nhau trong cùng CYC-09; ranh giới là cổng giữa kỳ. Theo kết luận DEC giữa kỳ [ĐX]: **GO** chuyển GĐ3; **REPLAN** ở lại GĐ2; **NO-GO** dừng giao Run mới và chờ OWNER.

**Điều kiện mở GĐ2 [QĐ 2026-12-14]** — đủ cả sáu:
1. PR tài liệu này đã merge và đã có review độc lập (reviewer khác dòng với người soạn).
2. Các vấn đề P0 của kế hoạch đã xử lý trong tài liệu (§9.2).
3. Tài liệu có đủ định hướng, thứ tự, phụ thuộc, chiến lược test và tiêu chí nghiệm thu.
4. Một phiên LLM mới tiếp quản được kế hoạch chỉ từ repo, không cần lịch sử chat (§9.1).
5. LEAD xác nhận lại SHA nền và hiện trạng (`main`, PR đang mở, mã DEC/TK/SRC còn trống).
6. OWNER phát lệnh **GO GĐ2** rõ ràng. [ĐX] Lệnh được lưu kèm SHA `main` tại lúc phát; DEC-0082 ghi nhận sau.

GO GĐ2 không thay thế `Go` từng Run, không thay phê duyệt vùng 🔒 và không thay quyền merge của OWNER.

### 4.2 Thứ tự dự kiến
Luật chung đề xuất: **một Run mở tại một thời điểm cho tới khi toàn bộ cổng giữa kỳ đạt**. PR `lead/` được soạn song song nhưng mở theo luật LEAD hiện hành (một phiên `lead/` mở).

| Bước | Loại | Nội dung | Phụ thuộc | Vai | Điều kiện xong | Khi trượt |
| --- | --- | --- | --- | --- | --- | --- |
| PT-1 | PR `lead/`, mức 3 | DEC mở CYC-09 (dự kiến DEC-0082), PLAN, `CYC-09.md`, STATE, thẻ TK-0089 | OWNER giao GĐ2; reviewer khác dòng | LEAD, reviewer, OWNER | Merge; bộ kiểm `lead/` đạt | Sửa theo review; không mở Run |
| Lượt-1 | Run | TK-0089 R1, preflight `--env` (ngoại lệ gate cho Run này, §4.3) | PT-1 | Worker mạnh; reviewer khác dòng | Merge | Chính sách chạy lại (§4.3a) |
| PT-2 | PR `lead/` | Thẻ TK-0092 (gate) + TK-0090 (K4) | PT-1 | LEAD | Merge | Tách thành 2 PR nếu vượt 5 path |
| Lượt-2 | Run | TK-0092 R1 (ngoại lệ gate cho Run này, §4.3) | PT-2, Lượt-1 merge | Worker mạnh; reviewer khác dòng | Merge; `gate --task` chạy được với thẻ trong `02_work/tasks` | Chính sách chạy lại (§4.3a); lần chạy lại không kế thừa ngoại lệ (§4.3, §4.3b) |
| PT-3 | PR `lead/` | Thẻ TK-0093 (CI) + TK-0088 (`luu_output`) | PT-1 | LEAD | Merge | Như PT-2 |
| Lượt-3 | Run | TK-0090 R1, đưa K4 đã che vào repo | PT-2, Lượt-2 merge | Worker mạnh; reviewer khác dòng | `verify` tái lập 9/9; quét riêng tư sạch | Lộ dữ liệu → dừng mọi việc, OWNER xử lý |
| PT-4 | PR `lead/`, mức 3 | DEC sau K4 (dự kiến DEC-0083), RSK-0004, STATE | Lượt-3 merge | LEAD, reviewer, OWNER | DEC ACTIVE với lựa chọn của OWNER về quyền merge | Chưa chọn được → RSK mở, chặn cổng |
| O-1 | OWNER | Áp cấu hình theo DEC sau K4 (nếu OWNER chọn), rồi lấy bằng chứng quyền §7.2 | PT-4 | OWNER; LEAD ghi | Đủ bằng chứng §7.2 | RSK mở, chặn cổng |
| Lượt-4 | Run | TK-0093 R1 (`.github/`, 🔒) | PT-3, Lượt-3 merge | Worker mạnh; reviewer khác dòng | Các ca §5.2 đạt trước merge | Ca thử sai không đỏ → không mở cổng |
| PT-5 | PR `lead/` | Thẻ TK-0091 (`batch_check`) | PT-1 | LEAD | Merge | — |
| Lượt-5 | Run | TK-0088 R1 | PT-3, Lượt-4 merge | Worker mạnh; reviewer khác dòng | 4 ca nghiệm thu; đối chứng đúng | — |
| Lượt-6 | Run | TK-0091 R1 | PT-5, Lượt-5 merge | Worker mạnh; reviewer khác dòng | Ca `WAIT_EXTRA`, thẻ thiếu lịch; test đọc PLAN vẫn xanh | — |
| CỔNG-GK | Quyết định | §7.1 | Lượt-1…6, O-1 | LEAD lập, OWNER quyết | Đủ 8 điều kiện | Trượt điều quyền → phương án B |
| GĐ3 | PR + Run | Bảng D2 → TK vào PLAN; D2-01…D2-10; thử K5 | CỔNG-GK | Theo SRC-0004 A4 | Mức T (§7.3) | Điều kiện dừng của thử K5 |
| Đóng | `lead/` + `review/` | Cổng PASS, digest, RVW-CYC-09 | Tất cả | LEAD, reviewer khác dòng, OWNER | RVW PASS, có N và T | — |

Bằng chứng của mỗi Run nằm ở `03_output/CYC-09/checks/TK-nnnn_*` (§6). PR `lead/` của bước kế tiếp được soạn trong lúc Run trước chạy.

Lý do thứ tự:
- TK-0092 lên Lượt-2: sớm nhất có thể mà không phải soạn lại thẻ TK-0089 đã nằm trong PT-1.
- TK-0090 sau TK-0092 để dùng `gate --task`.
- TK-0093 trước TK-0088 và TK-0091 để hai Run mức 3 này được CI kiểm thêm.
- O-1 chạy song song với Lượt-4…6; nó chỉ chặn cổng.

### 4.3 Ngoại lệ gate trước khi TK-0092 merge [QĐ 2026-12-14, Q3]
- **Đơn vị ngoại lệ là Run.** Ngoại lệ `--scope` chỉ áp dụng cho đúng **TK-0089 R1** và **TK-0092 R1**. Nhiều lần gọi gate trong cùng Run chỉ tính là một Run được cấp ngoại lệ. (Mốc hết hạn khi Run đang mở: §4.3b, Q19.)
- **Thời hạn:** 7 ngày kể từ ngày DEC-0082 ACTIVE; hết hiệu lực sớm hơn khi TK-0092 merge. Không tự gia hạn.
- **Run mới không kế thừa ngoại lệ.** Mọi mở rộng ngoại lệ cần OWNER duyệt DEC mới, đồng thời xử lý tiêu chí ngoại lệ tương ứng tại cổng giữa kỳ.
- [QĐ 2026-12-14, xử lý K2] Không hợp thức hóa ngoại lệ hồi tố: DEC mở rộng phải được OWNER phê duyệt **trước** khi Run dùng ngoại lệ.

#### Cách chạy khi dùng ngoại lệ [ĐX, OWNER chưa quyết; không thuộc Q3]
- Lệnh gate thay thế: `--scope <đúng write_scope>`, không dùng `--run-verify`; giữ `--run-tools-tests` và `--frozen` nếu thẻ có. Mức `--timeout` trên Windows thuộc Q4, chưa chốt.
- Ba phép kiểm bù do **LEAD** chạy khi review, không đưa vào prompt Worker: chạy `verify` của thẻ và lưu đầu ra `pytest -rf`; đối chứng theo §5.1; xác nhận đúng một tệp Run trong diff. Kết quả ghi trong thân PR Run và dòng thẻ ở `CYC-09.md`.

### 4.3a Chính sách chạy lại trước cổng giữa kỳ [QĐ 2026-12-14, Q17]
Áp dụng cho mọi Run trước cổng giữa kỳ.
- `FAIL` trong Run: xử lý theo `max_loops` hiện hành; chưa phải `BLOCKED`.
- `BLOCKED` lần đầu: dừng giao Run khác. LEAD phân tích nguyên nhân, đề xuất sửa thẻ hoặc đổi Worker, và chạy lại **cùng task tối đa một lần** bằng Run mới. Run mới cần `Go` theo quy định hiện hành.
- Quyền chạy lại không đồng nghĩa với quyền dùng ngoại lệ gate (§4.3).
- `BLOCKED` lần hai của cùng task: dừng và REPLAN bằng DEC.
- Giữ một Run mở tại một thời điểm.

### 4.3b Hệ quả vận hành của Q3 và Q17 (không mở lại Q3, Q17)
- [QĐ 2026-12-14, xử lý K2] Run chạy lại (R2) **không mặc định cần DEC riêng**. R2 dùng gate chuẩn thì chạy theo §4.3a với `Go` tương ứng. R2 cần ngoại lệ thì phải có DEC mới được OWNER phê duyệt trước khi áp dụng; quyết định này có thể gộp vào DEC khắc phục (§2.5) hoặc DEC REPLAN phù hợp.
- [ĐÃ KIỂM] Tại `git:8915eec`, `gate --task` chỉ đọc thẻ trong SRC-0003; không thấy thẻ thì trả mã 2 (§3.1). Thẻ CYC-09 nằm ở `02_work/tasks/`, nên trước khi TK-0092 merge gate chuẩn không chạy được với thẻ CYC-09.
- Hệ quả: R2 của TK-0089 hoặc TK-0092 chạy trước khi TK-0092 merge thực tế cần ngoại lệ, tức cần DEC mới như gạch đầu; R2 chạy sau khi TK-0092 merge dùng gate chuẩn.
- [ĐX] Ngoại lệ Q3 hết khi TK-0092 merge; Run sau đó không dùng `--scope`, trừ khi có DEC mở rộng đã duyệt.
- [QĐ 2026-12-15, Q19: cách đọc mốc thời hạn của Q3] Hết 7 ngày, hoặc khi TK-0092 đã merge, thì dừng mọi `--scope`, kể cả Run đang mở. Lần gọi gate sau mốc đó không thuộc ngoại lệ đã cấp, dù cùng Run. Muốn tiếp tục thì cần DEC đã được duyệt trước.
- Phụ thuộc giữ nguyên trong mọi trường hợp: không chờ TK-0092 merge để bỏ phụ thuộc "Lượt-2 phụ thuộc Lượt-1" (Q-B).
- [ĐX] Nội dung DEC mở rộng ngoại lệ: ghi mã Run, lý do, thời hạn, lệnh gate thay thế, ngày OWNER phê duyệt. **Giữ nguyên** điều kiện 1–7 và các phần khác của điều kiện 8 (đạt sai, sự cố quyền, bằng chứng §6.4, bảng lỗi lọt). **Chỉ điều chỉnh** danh sách Run được dùng ngoại lệ trong điều kiện 8; DEC giữa kỳ đối chiếu theo danh sách đã điều chỉnh. Đề xuất này không đổi phạm vi điều kiện 8; nếu OWNER muốn đổi thực chất điều kiện 8 thì quyết riêng.

### 4.4 Giới hạn kỹ thuật phải tính khi soạn GĐ2
| Giới hạn | Ảnh hưởng | Cách xử lý |
| --- | --- | --- |
| G1 ≤ 5 path | PR thẻ có 3 path cố định (PLAN, `CYC-09.md`, STATE) → tối đa 2 thẻ mỗi PR | Ghép cặp như bảng 4.2 |
| C7 PLAN ≤ 120 dòng | Dự thảo PT-1 đưa PLAN về 108; đủ thẻ và batch CYC-09 có thể lên khoảng 130 | Quy tắc: thẻ DONE trong neo `CYC_09` gom về một dòng ở PR thẻ kế tiếp |
| C7 STATE ≤ 40 dòng | Dự thảo PT-1 làm STATE 40/40 | Mỗi PR chạm STATE thay dòng, không thêm; so mục 4 base và head từng việc |
| C6 danh sách DEC gần đây | Thêm DEC phải bỏ DEC cũ nhất | Ghi dòng bỏ trong thân PR |
| `test_batch_check` đọc PLAN thật | Chu kỳ mất neo `CYC_nn_BATCHES` bị coi là tuần tự → test FAIL | Không xóa, không gộp neo batch; PR chạm PLAN chạy toàn bộ `tools/tests` |
| C13 | Không thêm khóa vào YAML Run hoặc thẻ | Dùng `loops` và tệp bằng chứng (§6) |
<!-- END: SCHEDULE -->

<!-- ANCHOR: TEST_STRATEGY -->
## 5. Chiến lược sáu thẻ nền và D2 (L3a, chưa phải phiếu chạy)

### 5.1 Nguyên tắc
- **Thẻ nhỏ:** một hành vi quan sát được; `write_scope` ≤ 3 path; đúng một `verify`; ≤ 2 `done_when`; khoảng ≤ 150 dòng Worker sửa; một phiên.
- **Ai viết test nghiệm thu:** LEAD hoặc model mạnh. Model rẻ không viết, không sửa test nghiệm thu.
- **Cách đưa test khóa vào repo (một cách duy nhất):** LEAD giao tệp test kèm thẻ; Worker commit đúng byte trong PR Run; path test nằm trong `write_scope` và tính vào trần G1; gate chạy `--frozen <path>=<12 hex>`. Không đưa test vào `main` trước Run, vì test tái hiện lỗi sẽ làm `main` đỏ tới khi có bản sửa. Worker được thêm test nội bộ ở local, không commit nếu thẻ không liệt kê.
- **Thời điểm:** sửa lỗi thì test tái hiện lỗi trước; refactor thì test đặc tả hành vi cũ xanh trước khi sửa; hạ tầng kiểm làm ở nửa đầu chu kỳ; DEC, PLAN, tài liệu dùng kiểm meta (`validate`, `batch_check`, test đọc PLAN).
- **Unit test** bắt buộc khi thẻ nêu tên một hàm thuần; còn lại dùng test tích hợp chạy CLI trên repo tạm.
- **Đối chứng:** thẻ ghi node id **và** đoạn lý do (hoặc assertion ổn định) phải xuất hiện trong dòng `FAILED` của `pytest -rf`; số test thu thập bằng số đã chốt; lần chạy không thuộc loại không hợp lệ (thiếu pytest, 0 test, mã pytest 2–5).
- **Chạy test đích ngay sau mỗi đơn vị hành vi:** hướng dẫn trong prompt Worker; không đưa vào điều kiện hoàn thành vì máy không kiểm được.
- **Khi Run trượt:** một lần `FAIL` loại `MA` thì Worker sửa trong `max_loops`; trượt hết `max_loops` thì `BLOCKED`, áp chính sách chạy lại (§4.3a). Không nới tiêu chí trong cùng Run.
- **Lỗi môi trường:** không đổi test cũ thành skip/xfail; G11 so base với head. Test mới cần `sh` được `skipif` có lý do và phải chạy thật ở ít nhất một nơi có `sh`.
- **Thẻ không có unit test:** ghi lý do, phép kiểm thay thế và người chấp nhận trong `constraints`.

### 5.2 Sáu thẻ nền theo thứ tự dự kiến
| Thẻ (dự kiến) | Hành vi | Loại test | Người viết test | Thời điểm | Đối chứng | Phạm vi dự kiến | Nơi lưu | Người kiểm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TK-0089 | `preflight_main --env`: 4 lỗi môi trường trả mã 2; HEAD tách rời báo rõ | Tích hợp (giả lập `os.name`, `shutil.which`) | Worker mạnh, tên 6 test chốt trước trong thẻ | Cùng Run | Bỏ kiểm `PYTHONPATH` → FAIL đúng node | `tools/preflight_main.py`, test, README | Run + checks; JSON Windows | Reviewer khác dòng |
| TK-0092 | `gate --task` đọc thẻ từ `02_work/tasks/`, SRC-0003 là dự phòng; `--frozen` bắt buộc 12 hex | Tích hợp trên repo tạm | Worker mạnh, kỳ vọng ghi trong thẻ | Cùng Run | Bỏ nhánh tìm mới → FAIL đúng node | `tools/gate.py`, test | Run + checks | Reviewer khác dòng |
| TK-0090 | Đưa K4 đã che vào repo; `verify` tái lập báo cáo | Kiểm bằng chứng | LEAD (lệnh `verify`) | Trước Run | Không áp dụng; ghi lý do | ≤ 3 tệp `03_output/CYC-09/checks/TK-0090_*` | Repo | LEAD; quét riêng tư |
| TK-0093 | CI chạy `tools/tests` khi PR chạm `tools/` hoặc catalog; in SHA | E2E trên PR nháp | Worker mạnh | Trước merge | Các ca dưới bảng | `.github/workflows/verify.yml` | Log CI theo SHA, tóm tắt trong checks | Reviewer khác dòng; OWNER (🔒) |
| TK-0088 | `luu_output` ghi hỏng giữa chừng → mã 125 kèm dấu chưa đủ | Tích hợp | LEAD/model mạnh; tái hiện lỗi trước; khóa `--frozen` | Trước Run | Bản làm hỏng `write()` bị bắt đúng node | `tools/luu_output.py`, test khóa (`tools/tests/test_luu_output.py`) | Run + checks; Windows | Reviewer khác dòng |
| TK-0091 | `batch_check` đọc lịch PLAN, báo thẻ thiếu lịch, `WAIT_EXTRA`; `validate` gọi `batch_check` | Unit + kiểm meta PLAN thật | Worker mạnh, kỳ vọng trong thẻ | Cùng Run | Bỏ kiểm ngược → FAIL đúng node | `tools/batch_check.py`, `tools/validate.py`, test | Run + checks | Reviewer khác dòng |

**Các ca bắt buộc của TK-0092** (chỉ coi là PASS khi đã chạy): số path thực tế 5 đạt, 6 trượt; `--frozen` đúng hash đạt, sai hash trượt, tiền tố rỗng trượt, tiền tố ngắn hơn 12 trượt; tệp ngoài phạm vi trượt; tệp Run và checks không bị tính path.

**Các ca của TK-0093:** mỗi ca là một head mà diff so với base **chỉ** chứa thay đổi của ca đó (hoàn hết ca trước rồi mới thêm ca sau).
1. Thay đổi hợp lệ trong `tools/` → job chạy, xanh.
2. Làm hỏng một hàm trong `tools/` không sửa test → đỏ đúng node.
3. Làm hỏng con trỏ catalog như #233 → đỏ đúng `test_model_check.py::test_live_catalog_passes`.
4. Chỉ sửa văn bản ngoài `tools/` → job `tools/tests` bỏ qua.

Mỗi ca chờ kết quả của chính SHA đó, ghi SHA head, SHA được checkout và tên job để chứng minh workflow mới thực sự chạy. Phần chạy khi có thay đổi trên `main` chỉ kiểm được **sau** merge; không dùng làm điều kiện trước merge của cùng PR, mà là một điều kiện của cổng.

### 5.3 D2
Nguồn D2-01…D2-10 là SRC-0004 Phần A. Sau cổng giữa kỳ, LEAD lập bảng D2 → TK trong PLAN. Ràng buộc đã biết: D2-01 đi sau DEC sau K4; D2-05, D2-06, D2-07 xong trước D2-08 (thử K5). Tài liệu này không tạo thẻ mới.
<!-- END: TEST_STRATEGY -->

<!-- ANCHOR: EVIDENCE -->
## 6. Bằng chứng (L3a, L3b, L3c)

### 6.1 Ba loại
| Loại | Gồm | Nơi | Ai ghi |
| --- | --- | --- | --- |
| L3a hợp đồng | Thẻ, test nghiệm thu, kỳ vọng đối chứng | `02_work/tasks/`; test qua PR Run, khóa `--frozen` | LEAD (test: LEAD hoặc model mạnh) |
| L3b thử nghiệm | Debug, test thăm dò, log đầy đủ | `<project>.local/scratch/`, `<project>.local/logs/` | Worker |
| L3c bền vững | Mã, test, tệp Run, tệp bằng chứng | `write_scope`, `02_work/runs/`, `03_output/CYC-09/checks/` | Worker |

### 6.2 Theo thời điểm [ĐX D1]
| Thời điểm | Lưu | Lên repo |
| --- | --- | --- |
| Sau mỗi lần chạy test | Log đầy đủ ở local | Không |
| Sau mỗi Run | Một tệp bằng chứng cho mỗi loop theo §6.4 | Có, cùng PR Run |
| Sau mỗi batch | Không tạo tệp mới; dòng của thẻ trong `02_work/cycles/CYC-09.md` + kết quả CI trên `main` | Có, PR đồng bộ `lead/` |
| Cổng giữa kỳ | DEC mở GĐ3 liệt kê 8 điều kiện, mỗi điều trỏ bằng chứng | Có (§6.5) |
| Đóng chu kỳ | `04_control/gates/CYC-09_PASS.md`, digest, RVW | Có |

Không chờ hết batch mới bảo toàn bằng chứng: mỗi Run tự mang bằng chứng của nó.

### 6.3 Tái tạo được và không tái tạo được [ĐX D3]
- **Tái tạo được** (chạy lại `verify` trên SHA đã ghi): repo giữ tóm tắt và SHA-256 của log local.
- **Không tái tạo được** (đo thời gian Windows, xuất cấu hình GitHub, usage model, phiên đã chết): repo giữ **nội dung đã che**, không chỉ hash.
- Không đưa vào repo: log thô chưa che, dữ liệu Zone 2, token, email, đường dẫn máy, tin nhắn cá nhân, gói triển khai.

### 6.4 Nội dung tối thiểu
Không thêm khóa YAML. Tệp Run ≤ 45 dòng nên mỗi loop chỉ một dòng:
- Front matter Run: `task`, `run`, `model` (model thực tế từ nhật ký công cụ), `branch`.
- `loops`: `Lnn | PASS|FAIL | loai=<MA|MOI_TRUONG> sha=<7 ký tự>`. Số lần sửa = số loop `FAIL` loại `MA`; lỗi môi trường đếm riêng.
- Tệp bằng chứng `03_output/CYC-09/checks/TK-nnnn_Rn_Lnn_verify.txt`, đầu tệp đúng sáu trường, mỗi trường một dòng; dòng `env` thêm khi loop là `MOI_TRUONG`:

```text
base: <SHA đầy đủ>
tested: <SHA đầy đủ>
cmd: <lệnh verify đúng như thẻ>
exit: <mã>
collected: <n>
FAILED <node id> - <đoạn lý do>    (đối chứng; ghi "none" khi loop đạt)
---
<đầu ra pytest -rf đã che, tối đa 200 dòng>
```

Phần còn lại (log đầy đủ, môi trường chi tiết) ở local theo HARNESS §5.3. Lần chạy thiếu pytest hoặc thu thập 0 test là không hợp lệ, không phải ca đạt.

### 6.5 Nơi ghi bền vững cho cổng và kết quả cuối batch [ĐX D4]
- Thân PR chỉ dẫn đường, không là nơi lưu duy nhất (có thể sửa, có thể không có PR kế tiếp).
- **Cổng giữa kỳ [QĐ]:** DEC mở chu kỳ (dự kiến DEC-0082) quy định 8 điều kiện. Một **DEC giữa kỳ** riêng (LEAD soạn, OWNER quyết) ghi: kết quả thực tế từng điều kiện, SHA, con trỏ bằng chứng (không chép log), bảng lỗi lọt, các ngoại lệ đã dùng, phạm vi được mở và quyết định OWNER. DEC là sổ chỉ chèn đầu (C5), đúng vai LEAD. Không tạo schema, công cụ hay sổ riêng.
- **Kết quả cuối batch:** dòng của từng thẻ trong `02_work/cycles/CYC-09.md` (LEAD) và tệp bằng chứng của từng Run (Worker). Kiểm tích hợp trên `main` cần CI chạy khi có thay đổi trên `main` (TK-0093).
- **Batch cuối:** gom vào `04_control/gates/CYC-09_PASS.md` khi đóng.
- **Cần giải ở GĐ2:** xác nhận `validate` chấp nhận DEC kiểu này và định dạng dòng thẻ trong `CYC-09.md`; nếu không, chọn nơi khác bằng DEC.

<!-- END: EVIDENCE -->

<!-- ANCHOR: GATES -->
## 7. Điều kiện mở và đóng

### 7.1 Cổng giữa kỳ: 8 điều kiện
| # | Điều kiện | Bằng chứng | Người xác nhận |
| --- | --- | --- | --- |
| 1 | TK-0089 DONE trên `main` | Tệp Run, checks | LEAD |
| 2 | TK-0092 DONE; các ca §5.2 đã chạy và đạt | Run, checks; `gate --task` với một thẻ CYC-09 | LEAD, reviewer |
| 3 | TK-0090 DONE; báo cáo K4 tái lập 9/9, quét riêng tư sạch | `03_output/CYC-09/checks/TK-0090_*` | LEAD |
| 4 | DEC sau K4 ACTIVE **và** bằng chứng quyền §7.2 đủ | DEC, ghi nhận O-1 | OWNER |
| 5 | TK-0093 DONE; 4 ca trước merge đạt; job `tools/tests` trên `main` sau merge **đạt** trên đúng SHA merge (bỏ qua hoặc đỏ là chưa đạt) | Log CI theo SHA | LEAD, reviewer |
| 6 | TK-0088 DONE (gỡ DEC-0076 B2) | Run, Windows | LEAD, reviewer |
| 7 | TK-0091 DONE | Run, CI | LEAD, reviewer |
| 8 | Chưa có lần chấm đạt sai; không có sự cố quyền chưa ghi; ngoại lệ gate chỉ dùng cho đúng TK-0089 R1 và TK-0092 R1 (§4.3); mọi mở rộng ngoại lệ cần OWNER duyệt DEC mới, đồng thời xử lý tiêu chí ngoại lệ tương ứng tại cổng giữa kỳ; mọi Run có tệp bằng chứng theo §6.4; có bảng lỗi lọt (có thể rỗng) | Tổng hợp trong DEC cổng | LEAD lập, OWNER quyết |

Trước thử K5 cần thêm: D2-05, D2-06, D2-07 DONE (SRC-0004).

**Kết luận của DEC giữa kỳ.** Ba tên GO, NO-GO, REPLAN và "chỉ GO khi đủ 8" là [QĐ]. Thứ tự xét dưới đây là [ĐX], chờ OWNER. Xét từ trên xuống; dòng đầu khớp quyết định kết luận:

| Ưu tiên | Khi nào | Kết luận | Hệ quả |
| --- | --- | --- | --- |
| 1 | Có thay đổi vào `main` không qua OWNER, hoặc có lần chấm đạt sai | NO-GO | Không mở GĐ3; dừng giao Run mới; xét phương án B (§2.5) |
| 2 | Trượt điều kiện 4 (quyền), kể cả khi trượt cùng điều kiện khác | NO-GO | Như trên |
| 3 | Trượt điều kiện khác (ví dụ chỉ thiếu CI), có hướng sửa | REPLAN | Ở lại GĐ2; LEAD lập lại thứ tự bằng DEC; vẫn một Run |
| 4 | Đủ 8 điều kiện, không còn sự cố chưa ghi | GO | Mở GĐ3 trong phạm vi DEC ghi |

Không có GO một phần.

### 7.2 Quyền merge (điều kiện 4)

**Mục tiêu bắt buộc [QĐ]:** chỉ OWNER được đưa thay đổi vào `main`. Không giữ bypass `always` trong vận hành bình thường. OWNER giữ quyền quản trị để xử lý khẩn cấp có ghi nhận, khôi phục cấu hình và audit lại. CODEOWNERS chỉ bổ trợ, không đủ làm bằng chứng cho mục tiêu này. Không đổi cài đặt GitHub trước khi TK-0090 merge **và** DEC sau K4 được OWNER phê duyệt.

**Phương án ưu tiên: hai ruleset độc lập [ĐX]**
| Ruleset | Luật | Ngoại lệ |
| --- | --- | --- |
| Chất lượng `main` | Bắt buộc PR; bắt buộc CI `Verify` đạt; cấm đẩy không fast-forward; cấm xóa `main` | **Không ai** (kể cả OWNER) |
| Quyền cập nhật `main` | Restrict updates (luật `update`) | Chỉ tài khoản OWNER, chế độ **For pull requests only** (`bypass_mode: pull_request`) |

- Cách hoạt động dự kiến: tác tử (vai `write`) vẫn đẩy nhánh `task/`, `lead/` và mở PR, nhưng không cập nhật được `main`, kể cả qua nút merge. OWNER merge được qua PR, không đẩy thẳng được; khi merge, OWNER vẫn phải qua ruleset chất lượng vì ruleset đó không có ngoại lệ.
- Tách hai ruleset để ngoại lệ của OWNER ở ruleset quyền không kéo theo bỏ qua luật chất lượng.

**Khả thi với repo hiện tại**
| Điểm | Trạng thái |
| --- | --- |
| Repo công khai, chủ tài khoản cá nhân, ruleset đang hoạt động | [ĐÃ KIỂM bản xuất K4] |
| Ngoại lệ theo đúng một tài khoản (`actor_type: User`) | [ĐÃ KIỂM]: hai ruleset hiện có đều dùng |
| Luật `update` (Restrict updates) | [ĐÃ KIỂM]: đang dùng ở ruleset thẻ |
| `bypass_mode: pull_request` cho tài khoản OWNER trên luật `update` của nhánh, và việc merge PR qua giao diện được tính là "qua PR" | [GĐ] **chưa kiểm** trên repo này; Advisor không truy cập được GitHub API. Kiểm ở GĐ2 bằng tài liệu chính thức và bản xuất sau khi áp |
| Bắt buộc CI đạt mà không ai bypass: OWNER không merge được khi CI đỏ vì lỗi môi trường | [GĐ] Chấp nhận; xử lý bằng sửa CI qua PR, hoặc quy trình khẩn cấp có ghi nhận |
| `github_audit.py` dòng 3 hiện báo FAIL với mọi bypass, kể cả `pull_request` | [ĐÃ KIỂM]; DEC sau K4 phải sửa quy tắc 3 của MAIN_PROTECTION và công cụ (thẻ riêng ở GĐ2) để dòng 3 phản ánh đúng thiết kế mới |

**Bằng chứng sau khi áp (không thử merge thật)**
| Lớp | Bằng chứng |
| --- | --- |
| Cấu hình | Bản xuất mới: hai ruleset, luật và ngoại lệ đúng bảng trên; không còn `always` |
| Danh tính | Xuất ruleset **bằng token của tác tử**: `current_user_can_bypass` là `never` ở cả hai ruleset; tác tử vai `write`, không `admin`/`maintain`; kiểm từng máy chạy tác tử không còn thông tin xác thực của OWNER |
| Quyền merge thực tế | Bảng ai được duyệt, merge, bypass do OWNER xác nhận trong DEC sau K4 |

Một PR chưa duyệt báo `BLOCKED` có thể vì lý do khác (CI, xung đột), nên không dùng làm bằng chứng duy nhất.

**Phương án dự phòng [ĐX]:** nếu không bảo đảm được mục tiêu bằng ruleset, tác tử làm việc qua fork hoặc local, **không** có quyền ghi repo gốc; OWNER đưa PR từ fork vào. Ảnh hưởng cần xử lý ở GĐ2: bàn giao khi mất phiên (B6) tra ref trên fork thay vì `origin`; các bước tra nhánh `task/` của LEAD và tác tử đổi remote; CI của PR từ fork chạy với quyền đọc.

Nếu chưa xác lập được mục tiêu, RSK-0004 giữ OPEN và DEC giữa kỳ không thể GO.

### 7.3 Ba mức hoàn thành
| Mức | Định nghĩa | Kết luận được phép |
| --- | --- | --- |
| N — Nền xong | DEC giữa kỳ kết luận GO | "Hạ tầng đủ để thử model rẻ" |
| T — Đã có kết quả thử K5 hợp lệ [QĐ, Q-A] | Có **ít nhất một lần chấm K5 hợp lệ**: đúng thẻ, đúng SHA, đúng test đích; test bắt buộc thực sự được thực thi; có kết quả máy và bằng chứng. PASS, hoặc FAIL do lỗi mã có đối chứng, đều tính | "Đã có số đo"; không nói mục tiêu model rẻ đạt |
| M — Đề nghị mở rộng [QĐ, Q-C] | Theo số đo tách bốn nhóm: task model rẻ tự hoàn thành; task phải đổi model; task hoàn thành sau đổi model; tổng chi phí nghiệm thu gồm các lần sửa và hỗ trợ. Thêm: 0 đạt sai; so với nền tương đương hoặc phương pháp đo thay thế đã chốt trước khi thử | Không có dữ liệu so sánh hợp lệ thì chưa kết luận M; mở rộng tuyến model rẻ vẫn cần DEC riêng |

- [QĐ, Q-A] CYC-09 chỉ được PASS đầy đủ khi đạt N và T.
- [QĐ, Q-A] Không tính là T: lỗi môi trường, thiếu pytest, không thu thập được test, bỏ qua test bắt buộc, mất phiên trước khi có kết quả. Khi đó ghi "đã thử, chưa đánh giá". [ĐX] Chu kỳ có N mà chưa có T được đóng với kết luận "nền xong, mục tiêu model rẻ chưa đánh giá" kèm DEC hoãn, không ghi PASS đầy đủ.
- [QĐ, Q-C] Không có số nền CYC-08 tương đương thì phải chốt phương pháp đo thay thế **trước khi thử K5**. Tài liệu GĐ1 không định sẵn công thức đo. [ĐX] Nếu các thẻ chỉ đạt sau khi đổi sang model mạnh, ghi đúng như vậy; không dùng tỷ lệ hoàn thành của cả tuyến để suy ra mở rộng.
<!-- END: GATES -->

<!-- ANCHOR: RISKS -->
## 8. Rủi ro, quay lui và quyết định chờ OWNER

### 8.1 Rủi ro
| Rủi ro | Tác động | Cách dừng | Quay lui | Dữ liệu còn thiếu |
| --- | --- | --- | --- | --- |
| Tác tử merge được (RSK-0004) | Mọi review chỉ là tự giác | Một Run tại một thời điểm, OWNER đọc 100% tới cổng | PR revert có DEC; không ghi đè lịch sử `main` | Bằng chứng §7.2 |
| Gate không đọc thẻ CYC-09 | Mỗi Run cần ngoại lệ | Ngoại lệ chỉ TK-0089 R1, TK-0092 R1, 7 ngày (§4.3) | Lần chạy lại cần ngoại lệ thì cần DEC mới (§4.3b); BLOCKED lần hai thì REPLAN | Kết quả Lượt-2 |
| CI không bắt lỗi | Lặp lại #233 | G11 bắt buộc cho PR chạm `tools/` hoặc catalog tới khi TK-0093 xong | — | Thời gian chạy trên runner thật |
| Chấm đạt sai với model rẻ | Kết luận K5 sai | Dừng mở rộng, loại thẻ lên mức 3 | Revert | — |
| Lộ dữ liệu | Vi phạm Zone 2/3 | Dừng mọi việc | OWNER xử lý | — |
| Bằng chứng K4 (a) đã mất | Không chứng minh được trạng thái trước gỡ | Ghi "chỉ còn ghi chú" | Không tái tạo | — |
| Vượt 90 phút/ngày | Chậm | Lùi theo thứ tự: gom lịch review → thử K5 | — | Phút OWNER thật CYC-08 |

### 8.2 Quyết định OWNER đã chốt (2026-12-14) và còn chờ
- Đã chốt: điều kiện mở GĐ2 (§4.1); mục tiêu "chỉ OWNER merge", ưu tiên hai ruleset, dự phòng fork (§7.2); cổng giữa kỳ ghi bằng DEC với GO/NO-GO/REPLAN (§6.5, §7.1); T (Q-A, §7.3); chuyển B bằng DEC khắc phục (Q-B, §2.5); phép đo thay thế cho M (Q-C, §7.3); ngoại lệ gate theo Run (Q3, §4.3); chính sách chạy lại (Q17, §4.3a); xử lý K2: R2 không mặc định cần DEC riêng, không hợp thức hóa ngoại lệ hồi tố (§4.3, §4.3b); ngày 2026-12-15: Q19 cách đọc mốc hết hạn ngoại lệ khi Run đang mở (§4.3b), Q20 bỏ câu sau bảng kết luận cổng và tách chuyển B khỏi REPLAN (§7.1, §2.5).
- Còn [ĐX]: thứ tự xét kết luận cổng (§7.1); nội dung chi tiết DEC mở rộng ngoại lệ (§4.3b). Còn chờ, ở GĐ2: phê duyệt DEC sau K4 (cấu hình cụ thể, sửa quy tắc 3 MAIN_PROTECTION); lệnh GO GĐ2.
<!-- END: RISKS -->

<!-- ANCHOR: HANDOFF -->
## 9. Tiếp quản từ repo và trạng thái P0

### 9.1 Phiên mới tiếp quản
Không cần lịch sử chat. Đọc theo thứ tự:
1. `04_control/STATE.md`: pha, chu kỳ, việc tiếp theo. [ĐX] Sau khi tài liệu này merge, STATE là con trỏ: ghi SHA `main` đã kiểm, pha, và đường dẫn tài liệu này.
2. Tài liệu này: §2 (vì sao), §4 (thứ tự), §5.1 (luật test), §7 (điều kiện), §9.2 (P0).
3. DEC đang ACTIVE liên quan (DEC-0076, DEC-0079, DEC-0080, DEC-0081) và RSK-0004.
4. SRC-0004 phần D2 khi tới GĐ3.

Rồi kiểm hiện trạng:
- `git fetch origin`; ghi `git rev-parse origin/main` đầy đủ; so với mốc soạn `git:8915eec`.
- Liệt kê PR đang mở (trang PR hoặc `gh pr list`) và nhánh `lead/`, `task/` (`git ls-remote origin`); bản clone không cho biết PR đang mở.
- Kiểm mã còn trống: DEC sau DEC-0081, TK từ TK-0088, SRC sau SRC-0010.
- Nếu `main` đã có DEC mở CYC-09: DEC đó thắng tài liệu này.

Phiên mới không tự mở GĐ2; chỉ báo hiện trạng và chờ GO GĐ2. Các gói phụ lục chi tiết (ngoài repo) không cần cho tiếp quản; khi một mục ở đây thiếu câu trả lời, bổ sung đúng đoạn đó vào tài liệu này.

### 9.2 Trạng thái các vấn đề P0 của kế hoạch
| P0 | Vấn đề | Xử lý trong kế hoạch | Còn lại cho GĐ2 |
| --- | --- | --- | --- |
| P0-1 | Tác tử merge được vào `main` | §7.2: mục tiêu, hai ruleset, dự phòng fork, bằng chứng; cổng không GO nếu chưa đạt | DEC sau K4, áp cấu hình, bằng chứng |
| P0-2 | `gate --task` không đọc thẻ CYC-09 | TK-0092 ở Lượt-2; [QĐ Q3] ngoại lệ tính theo Run, chỉ TK-0089 R1 và TK-0092 R1, 7 ngày từ DEC-0082 ACTIVE hoặc tới khi TK-0092 merge; Run mới không kế thừa; mở rộng cần DEC mới được OWNER duyệt trước khi áp dụng, xử lý tiêu chí ngoại lệ tại cổng (§4.3, §4.3b, §7.1 điều 8) | DEC-0082 ghi đúng nội dung §4.3 |
| P0-3 | Bypass `always` lệch MAIN_PROTECTION quy tắc 3 | §7.2: bỏ `always`; sửa quy tắc 3 và `github_audit.py` | DEC sau K4, thẻ công cụ |
| P1 | Ruleset không bắt buộc CI đạt | §7.2: ruleset chất lượng bắt buộc `Verify` | DEC sau K4 |
| P0-4 | T có thể đạt mà chưa có lần chấm hợp lệ | §7.3: [QĐ Q-A] T cần một lần chấm K5 hợp lệ; liệt kê các trường hợp không tính | Đã chốt định nghĩa; DEC-0082 ghi lại |
| P0-5 | Chuyển B cấm luôn Run sửa nền, hoặc danh sách cố định bị chặn bởi phụ thuộc | §2.5: [QĐ Q-B] dừng giao Run mới tới khi OWNER phê duyệt DEC khắc phục; ba mã chỉ tham khảo, không danh sách mặc định | Quy tắc DEC khắc phục; soạn khi phát sinh |
| P0-6 | Điều kiện 5 chấp nhận CI "đã chạy" mà đỏ | §7.1: phải đạt trên đúng SHA | — |
| P0-7 | Kết luận cổng chưa có thứ tự; REPLAN và giai đoạn lệch | §4.1, §7.1: một bảng ưu tiên NO-GO → REPLAN → GO | OWNER chốt thứ tự |
| P0-8 | Ngưỡng BLOCKED mâu thuẫn ("hai lần" với "bị chặn thì dừng") | §4.3a: [QĐ Q17] BLOCKED lần đầu chạy lại một lần bằng Run mới có `Go`, không kèm ngoại lệ gate; lần hai REPLAN bằng DEC | DEC-0082 ghi lại |

Điều kiện mở GĐ2 số 2 do reviewer khác dòng đối chiếu từng dòng bảng này với đoạn tương ứng; mục lục không thay được bảng.
<!-- END: HANDOFF -->

---
schema: 1
id: DEC-0099
date: "2026-12-25"
title: "CYC-09: phần tools/tests của G11 lấy từ CI trên đúng SHA thay cho chạy trên máy"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-09
origin: "DEC-0072#RATIONALE"
supersedes: ""
cancels: []
waives: []
affects: [DEC-0036, DEC-0072, DEC-0082, DEC-0098, TK-0098, TK-0100, TK-0101, CYC-09, 01_plan/PLAN.md, 04_control/STATE.md]
keywords: [cyc-09, gate, g11, ci, verify, timeout]
---
## Status (newest first)
- 2026-12-25 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
- G11 (`gate.py --run-tools-tests`) chạy trọn `tools/tests` ở head rồi ở base và chấm theo test hỏng mới của head. Với TK-0096, hai lượt mất khoảng 1692 và 1666 giây, sát hạn 1800; hai lần gate trước đó trượt vì hết giờ (`CYC-09.md`).
- DEC-0072 loại cách bỏ `--run-tools-tests` vì khi đó là bỏ một phép kiểm. Lúc mở CYC-09, CI chưa chạy `tools/tests` (DEC-0082). SRC-0010 §8.1 đòi G11 "tới khi TK-0093 xong"; TK-0093 đã đưa bộ test vào CI (PR #257).
- Đã đọc workflow tại `git:b6e909b`:
  - Check bắt buộc `verify` checkout đúng SHA head của PR, không phải bản gộp với `main`; chạy trên `windows-latest`, Python 3.12.
  - Bước `tools-tests` trong `verify` chỉ chạy khi diff chạm `tools/` hoặc `04_control/MODEL_CATALOG.md`. PR khác vẫn có `verify` xanh dù bước này `skipped`, như PR #278.
  - Workflow `test` (tên check là `tools-tests`) chạy khi có push lên `main`, cùng loại máy. Cả 18 commit trên `main` từ PR #257 đến #278 đều có lượt chạy: 3 commit đầu đỏ, 15 commit sau xanh. `test` không có nút chạy tay.
  - Quy tắc nhánh đòi `verify` nhưng không đòi PR cập nhật theo `main` mới nhất.
- Mẫu: PR #277, head `eb4be49`, `verify` run 51776559875: bước `tools-tests` 737 passed, 2 skipped, 625 giây.
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- Giữ G11 trên máy, tăng `--timeout`: hết trượt giả nhưng vẫn tốn khoảng một giờ mỗi lần gate.
- Sửa `gate.py` để bỏ lượt base khi head xanh, hoặc chạy test song song: cần thẻ riêng, vẫn làm được sau.
- Lấy kết quả CI trên đúng SHA (chọn): không sửa code, không bớt test; đổi lại, lỗi ở công cụ khác lộ sau khi mở PR.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
Trong DEC này, "check `verify`" là job CI; "`verify` của thẻ" là lệnh trong thẻ.

1. Phạm vi: TK-0098, TK-0100, TK-0101 và thẻ lập sau có dẫn DEC này. TK-0097 giữ nguyên thẻ và gate trên máy.
2. Trước khi đẩy, Worker chạy gate không có `--run-tools-tests`. G11 hiện `WARN`, để mở tới khi mục 3 đạt. Mọi phép kiểm khác, kể cả cách xử lý `WARN` khác, giữ nguyên: G1–G10 (gồm `--run-verify`, `--frozen`), strict, `run_checks`, `scan`, đối chứng, review độc lập.
3. Phần `tools/tests` của G11 đạt khi đủ cả năm điều:

| Mã | Điều kiện |
| --- | --- |
| H1 | SHA head đầy đủ của PR, `head_sha` của lượt chạy và SHA do bước `checkout-sha` in ra là một |
| H2 | Lượt mới nhất của `.github/workflows/verify.yml` trên SHA đó kết luận `success`, và riêng bước `tools-tests` là `success`, không phải `skipped`. Có lần chạy trước trên cùng SHA thì reviewer đọc cả lần đó và xử lý theo mục 5 |
| H3 | Base là SHA đã đưa vào `gate --base`, nằm trên `main` và bằng `git merge-base origin/main <head>` |
| H4 | Lượt mới nhất của `.github/workflows/test.yml` trên SHA base kết luận `success`, `checkout-sha` in đúng SHA đó |
| H5 | Diff không chạm `.github/`. Số test (passed cộng skipped) ở head không ít hơn base và số skipped không tăng; có lệch thì reviewer phải chỉ ra lý do trong diff |

4. Ai kiểm và ghi ở đâu:
   - Reviewer độc lập kiểm H1–H5 ngay trước verdict và ghi khối `CI_G11` trong nhận xét PR. Worker không tự xác nhận mục này. Tệp Run không ghi kết quả CI, vì thêm commit là đổi SHA.
   - LEAD đối chiếu lại H1, H2 ngay trước khi xuất `MERGE` và ghi SHA head đầy đủ trong đó. Head đổi thì khối `CI_G11`, verdict và `MERGE` cũ hết giá trị, phải kiểm lại.
   - Sau merge, LEAD ghi vào dòng kết quả ở `CYC-09.md`: SHA ngắn và mã lượt chạy của head, base, dòng tổng của pytest, số comment. Phải chép dòng tổng vì log CI có hạn lưu.

```text
CI_G11
pr: #<số> · TK-nnnn Rn
head: <SHA 40 ký tự> · verify run <mã> lần <n>: <kết luận> · bước tools-tests: <kết luận>
head_checkout: <SHA in ở checkout-sha> · <dòng tổng pytest>
base: <SHA 40 ký tự> · test run <mã> lần <n>: <kết luận>
base_checkout: <SHA in ở checkout-sha> · <dòng tổng pytest>
diff .github/: không · lệch số test: <không, hoặc lý do>
ket_luan: DAT | KHONG_DAT · reviewer: <tham chiếu phiên> · <giờ>
```

5. Khi CI không xanh:

| Tình huống | Xử lý |
| --- | --- |
| Check `verify` đỏ do test hoặc bước kiểm | KHÔNG ĐẠT. LEAD chỉ chuyển log lỗi. Worker sửa trong cùng PR, nếu còn loop và còn trong 60 phút (mục 9): sửa mã rồi chạy lại `verify` của thẻ là một loop mới. Hết loop thì `BLOCKED`. Head mới phải kiểm lại từ đầu |
| Đỏ do hạ tầng (mất máy chạy, lỗi mạng khi checkout hoặc cài gói), không có test hay bước kiểm nào báo hỏng | LEAD được chạy lại một lần trên cùng SHA, ghi cả hai lần. Vẫn đỏ thì dừng, báo OWNER |
| Test hỏng rồi xanh khi chạy lại cùng SHA | Không tự coi là đạt; LEAD báo OWNER |
| Đang chờ hoặc đang chạy | Chờ, chưa có verdict. Quá 60 phút thì LEAD tìm nguyên nhân (PR xung đột, dấu bỏ qua CI trong commit, hàng đợi) |
| Bị hủy, `skipped`, `neutral` hoặc không có lượt chạy | Như chưa có kết quả; không bao giờ tính đạt. Hủy do hạ tầng thì chạy lại một lần như trên |
| Base sai H3 | Lấy đúng base, chạy lại gate rồi kiểm lại từ đầu |
| `test` trên base đang chạy | Chờ |
| `test` trên base đỏ | Không `Go` Run mới, trừ thẻ sửa `main`; thẻ đó dùng G11 trên máy. Run đang mở thì dừng, báo LEAD; sửa `main` trước |
| `test` trên base thiếu hoặc bị hủy | Chạy lại lượt đã có một lần; không có lượt nào để chạy lại thì dùng G11 trên máy |

6. G11 trên máy (`--run-tools-tests`) vẫn bắt buộc khi: base không có lượt `test` dùng được; thẻ sửa `main` lúc base đỏ; diff chạm `.github/`; bước `tools-tests` bị bỏ qua dù diff chạm `tools/` hoặc `MODEL_CATALOG.md`; thẻ hay DEC đòi riêng; hoặc LEAD hay reviewer thấy thay đổi phụ thuộc máy làm việc (Python khác 3.12, PATH, `sh`, mã hóa khi không có `-X utf8`). Lượt này theo DEC-0072 B3 và DEC-0082 Đ4: `--timeout 1800` mỗi lượt, hết giờ là FAIL. Nó không thay được check `verify`, vốn vẫn bắt buộc để merge.
7. Luật cũ bị thay, chỉ trong phạm vi mục 1. Các DEC này vẫn ACTIVE:

| Luật | Phần bị thay | Phần còn lại |
| --- | --- | --- |
| DEC-0036 A12 | `--run-tools-tests` trong lệnh gate chuẩn | Phần khác của lệnh |
| DEC-0072 B3 | Bắt buộc giữ `--run-tools-tests` | Áp cho mọi lượt ở mục 6 |
| DEC-0072 B4 | Đo base và head trên máy và trong Run, rồi chọn một trong ba cách | Câu "không bỏ hay nới phép kiểm" |
| DEC-0082 Đ4 | Đo và ghi riêng thời gian head, base cho mỗi Run | Toàn bộ, khi chạy theo mục 6; `--timeout 1800` vẫn áp cho `verify` của thẻ |
| Thẻ TK-0098, 0100, 0101 | Cờ `--run-tools-tests` trước khi đẩy | Mọi điều kiện khác |

8. Đây là câu trả lời cho việc DEC-0072 B4 còn nợ; LEAD chưa tìm thấy DEC nào trước đó trả lời. Cách chọn nằm ngoài ba cách B4 nêu (đổi hạn mặc định, tách hạn cho G11, tăng tốc test), nên OWNER cần duyệt rõ điểm này. Mặc định 600 giây và `gate.py` không đổi; tăng tốc `gate.py` hoặc bộ test là việc riêng, không còn là nợ của B4.
9. Với DEC-0098: thời gian chờ CI không tính vào 60 phút, như thời gian gate; thời gian sửa sau khi CI đỏ thì tính. Các định nghĩa ở DEC-0098 mục 5 không đổi.
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
Hiệu lực khi OWNER merge, không hồi tố, không cấp `Go`. PLAN lên version 23, không thêm thẻ. STATE bỏ DEC-0090 khỏi danh sách gần đây, DEC-0090 không đổi hiệu lực.

CI không tương đương hoàn toàn với G11 trên máy. Rủi ro còn lại:
- Lỗi ở công cụ khác lộ sau khi đẩy nhánh, không phải trước. `main` vẫn được chặn bởi check `verify`.
- CI là máy sạch, Python 3.12, chạy pytest với `-X utf8`. Lỗi chỉ có trên máy làm việc có thể lọt; mục 6 và `verify` của thẻ chỉ bắt được một phần.
- `verify` không kiểm bản gộp với `main` mới nhất. G11 trên máy cũng vậy; `test` sau merge mới bắt được, khi lỗi đã ở `main`.
- CI chạy bộ test và workflow theo nội dung của PR. Sửa test cho dễ đạt thì cả CI lẫn G11 đều không tự thấy; chỗ dựa là E20, `--frozen`, H5 và reviewer.
- GitHub chỉ đòi `verify` xanh, không đòi bước `tools-tests` đã chạy hay base xanh. Hai điều này dựa vào người kiểm.
- GitHub Actions ngừng thì không merge được; G11 trên máy không gỡ được điều đó.

Đổi lại, trên head CI chấm chặt hơn G11: mọi test hỏng đều đỏ, kể cả lỗi có sẵn ở base.
<!-- END: CONSEQUENCES -->

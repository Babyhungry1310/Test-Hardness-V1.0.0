# Bảng đối chiếu LEAD.md — TK-0049 (bản chốt vòng 2)

Base: `main` `git:d584543`, `harness/rules/LEAD.md` 2045 từ, 46 luật. Bản chốt: 1287 từ (`split()`), 47 luật, mỗi luật ≤ 40 từ (đếm bỏ số thứ tự). LEAD chốt vòng 2; OWNER duyệt khi merge PR thẻ.

## 1. Số luật

| Luật cũ | Luật mới | Ghi chú |
|---|---|---|
| 1–29, 32–35 | cùng số | Giữ nghĩa; rút gọn câu chữ |
| 30 | 30, 31 | Chọn model, REVIEWER độc lập, thiếu REVIEWER → `QUESTION` ở 30; vòng `FAIL` chuyển sang đầu 31 |
| 31 | 31 | Nhánh `PASS`, sau nhánh `FAIL` |
| 33 | 33, 40 | Câu "không xóa nhánh, worktree ngoài danh sách OWNER duyệt" chuyển sang 40 |
| 36–46 | 36–40 | Gom phần gọi script (bảng 2) |
| — | 41–47 | Luật mới (bảng 3) |

Tham chiếu ngoài vẫn đúng: `harness/tools/INTEGRATION.md` (9–14, 17–19, 27), `tools/README.md` (21), `harness/extensions/example-skill/README.md` (2), `harness/tools/BUILD_TASKS.md` (21–22), tài liệu lịch sử (13, 17, 21, 26, 27, 28, 30, 34). Không tài liệu nào trỏ tới luật cũ 36–46.

## 2. Ánh xạ từng luật cũ 36–46

| Luật cũ | Nội dung | Luật mới | Phần "Chưa có" |
|---|---|---|---|
| 36 | `doctor` | 36 | `harness/tools/README.md` 2.1 Manual fallback |
| 37 | `context` | 36 | 2.9 Manual fallback |
| 38 | `get` | 36 | 2.3 Manual fallback |
| 39 | `ledger`, cấp mã | 36 | 2.4 Manual fallback; cảnh báo hơn 10 `DEC`: README dòng "Báo khi một chủ đề có hơn 10 `DEC`" |
| 40 | `discuss` | 36 | 2.5 Manual fallback |
| 41 | `state` | 36 | 2.8 Manual fallback; sinh khung digest, topics, `CORE.md`: README bảng phân việc |
| 42 | `validate` | 37 | 2.2 Manual fallback; C6, C11 giữ trong luật 37 |
| 43 | `scan` | 38 | 2.10 Manual fallback |
| 44 | `loop`, `trace` | 39 | 2.7, 2.6 Manual fallback; tính số run: README mục `trace` |
| 45 | `budget` | 36 | 2.12 Manual fallback |
| 46 | `clean` | 40 | 2.13 Manual fallback |

## 3. Luật mới

| Luật | Nội dung | Nguồn |
|---|---|---|
| 41 | Thứ tự nạp giữa các phiên | H3-2 |
| 42 | Đọc qua frontmatter; không chép file lớn vào prompt vai khác | E28 |
| 43 | Vai con ghi kết quả ra file, trả một dòng | E27 |
| 44 | Ba lý do tách hoặc bỏ việc | E31 |
| 45 | Dừng ở ranh giới batch, checkpoint kiểu continue-here | E30 |
| 46 | Tự kiểm thẻ: `write_scope`, tệp đóng băng, hằng số hex | SRC-0003 điểm (1)(2); DEC-0068 B5 |
| 47 | Quét mẫu và SHA, hex (kể cả 12 ký tự); ghi hit kế thừa | SRC-0003 điểm (3)(4)(5); DEC-0069 B4 |

## 4. Chi tiết chuyển sang con trỏ (không mất)

| Luật | Chi tiết | Tệp đích |
|---|---|---|
| 10 | Cú pháp dòng trạng thái | `harness/templates/` |
| 11 | Trạng thái `DEC`, `RSK`, `REQ` | `harness/schemas/STATUS_GRAMMAR.md` |
| 12 | Tên ba thư mục kho lạnh | `harness/HARNESS.md` |
| 17 | Cú pháp dòng sự kiện, `TYPE` | `harness/templates/discussion.md` |
| 21 | Cú pháp dòng task, batch; tên neo | `harness/templates/plan.md` |
| 22 | `max_loops` riêng | `harness/rules/WORKER.md` luật 7, mẫu task |
| 23 | 8 câu cổng PLAN | `harness/templates/plan_go.md` |
| 26 | Zero-overlap, điều kiện batch sau | `harness/HARNESS.md#BATCH_RULES` |
| 30 | Chưa xác minh, `ROUTE_CHECKS`, `ASSIGNMENTS`, cùng gốc coi là cùng; thời điểm "mọi task đã khép" | `harness/MODEL_POLICY.md` (ROLE_ORDER, ROUTE_CHECKS, mục 4, bảng ghi hồ sơ); bảng phase `harness/HARNESS.md` |
| 31 | Thành phần `CYC-nn_PASS.md` | `harness/templates/cycle_pass.md` |
| 34 | `scan` trước khi đọc | luật 38 |
| 35 | Quy ước chat; khung `CONFIRM`, `MERGE`, `QUESTION` | `harness/CHAT_UX.md`, `harness/templates/BLOCKS.md` |

## 5. Bỏ hẳn (LEAD chốt vòng 2)

Ba câu mô tả công cụ (luật cũ 39, 41, 44): đã có trong `harness/tools/README.md` (bảng 2). Điều kiện "REVIEWER đáp ứng `DEC` đang `ACTIVE`" **giữ** ở luật 30.

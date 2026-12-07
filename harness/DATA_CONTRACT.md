# DATA_CONTRACT — Muc 8 cua HARNESS

Nguon: muc 8 (Hop dong du lieu) cua harness/HARNESS.md, chuyen nguyen van.

### 8.1. Schema

- Mỗi loại bản ghi có một JSON Schema trong `harness/schemas/` và một mẫu trong `harness/templates/` [THY-24].
- Schema phủ YAML đầu file; ngữ pháp mục 6.2 phủ dòng trạng thái; mục 7.3 phủ dòng log.
- Bản ghi có trường `schema`. Trong một phiên bản MAJOR của khung chỉ được thêm trường tùy chọn. Bản ghi cũ được nâng đời lúc đọc; file gốc không bị viết lại [THY-41].

### 8.2. Ba kết quả kiểm tra

| Kết quả | Khi nào | Hệ quả |
|---|---|---|
| `PASS` | Khớp schema và ngữ pháp | Cho qua |
| `REJECT` | Thiếu trường bắt buộc, có khóa ngoài schema, sai mã, con trỏ gãy, sai giá trị liệt kê | Trả danh sách trường lỗi; không cho commit |
| `AUTOFIX` | Lỗi định dạng nhỏ: kiểu số/chuỗi, khoảng trắng, chữ hoa/thường của giá trị liệt kê, dạng ngày | Sửa và báo lại đã sửa gì. Không bao giờ sửa nội dung |

Schema chặn lỗi định dạng; nó không phát hiện được nội dung sai. Nội dung do REVIEWER và OWNER kiểm.

### 8.3. Các kiểm tra trên mỗi PR

Kiểm theo **nội dung file thay đổi**, không theo tên nhánh hay lời khai [THY-35]. Bộ kiểm tra luôn lấy từ nhánh chính [THY-49]. Khi chưa có script, LEAD rà tay danh sách này và ghi kết quả vào khối `MERGE`.

| # | Kiểm tra |
|---|---|
| C1 | `runs/` chỉ thêm file; tên đúng mẫu; số run = 1 + lớn nhất; không có run mới cho task đã khép; số loop của mỗi run không vượt `max_loops`; số `RVW` của chu kỳ không vượt 3 |
| C2 | Run `DONE`: mọi điều kiện `done_when` của task có bằng chứng tồn tại; `unverified` rỗng; loop cuối trong `loops` là `PASS`. Mọi run: không quá `max_loops` loop; run có đủ `max_loops` loop `FAIL` phải là `BLOCKED` với `escalate: yes` |
| C3 | PR có run mới chỉ chạm file trong `write_scope` của task, run đó, và không chạm file ✍ |
| C4 | PR chạm vùng 🔒 hoặc ✍ được đánh dấu "OWNER cần đọc kỹ" kèm danh sách file |
| C5 | Sổ đã có: không dòng nào bị sửa hay xóa; dòng thêm nằm ngay dưới `## Status`; chuyển kho lạnh đúng điều kiện |
| C6 | `STATE.md`: `PHASE` và `CYCLE` khớp dấu hiệu file; mục 2, 3, 5 khớp bản gốc |
| C7 | Giới hạn số dòng của từng loại file |
| C8 | Quét bí mật; chặn đuôi file dữ liệu thật. Tên file và tên biến bí mật so khớp không phân biệt hoa thường (`casefold`) |
| C9 | Mọi con trỏ trong task tra được; `origin` của task là một `DEC` đang `ACTIVE` hoặc một mục chu kỳ của `PLAN.md`; mọi `DEC` trong `constraints` và trong `based_on` của plan còn `ACTIVE` |
| C10 | Mọi `DEC` có `origin` là `DSC…#Ex` thì `DSC` đó có dòng `Ex ACCEPTED → DEC` tương ứng |
| C11 | File cổng `PLAN_GO.md` đủ 8 câu, không câu nào `FAIL`; câu `CONDITIONAL` trỏ `RSK` có thật |
| C12 | `harness/VERSION` khớp phiên bản ghi trong `harness/HARNESS.md` |
| C13 | Không ghi chú (mục 8.4): bản ghi không có khóa hay mục ngoài mẫu; file sản phẩm thay đổi không có dòng ghi chú ngoài danh sách ngoại lệ |
| C14 | Dự án code: PR xóa test hoặc nới điều kiện test được đánh dấu cho LEAD và OWNER |

### 8.4. Quy tắc không ghi chú

Model không thêm ghi chú, chú thích, lời giải thích vào bất kỳ đầu ra nào [THY-51].

| Loại đầu ra | Cấm | Được phép |
|---|---|---|
| Bản ghi (task, run, DEC, RSK, REQ, DSC, RVW) | Khóa ngoài schema; mục ngoài mẫu; chú thích YAML; câu văn giải thích ngoài các trường quy định | Đúng các trường và mục của mẫu; neo |
| Dữ liệu bàn giao (JSON, CSV, YAML, bảng) | Trường kiểu `note`, `comment`, `_comment`; dòng giải thích; chú thích trong file | Đúng các trường của đặc tả |
| Code bàn giao | Dòng ghi chú, docstring, `TODO`, `FIXME`, code bị vô hiệu hóa bằng ghi chú | Dòng mà công cụ bắt buộc phải có: khai báo trình thông dịch, mã hóa, chỉ thị cho trình biên dịch, kiểm kiểu, kiểm lỗi. Phần mô tả giao diện công khai, hoặc tiêu đề bản quyền, chỉ khi `done_when` của task yêu cầu |
| Thông điệp cuối phiên | Lời dẫn, xã giao, giải thích ngoài các phần quy định | Phần `SUMMARY`, các khối `QUESTION`, rồi đúng một khối kết thúc ở mục 3.4 (mục 3.6) |

Ý nghĩa của code nằm ở tên gọi và test. Điều cần giải thích có đúng bốn chỗ để ghi:

| Cần ghi | Ghi vào |
|---|---|
| Vì sao chọn cách này | Neo `RATIONALE` của `DEC` |
| Yêu cầu và ràng buộc kỹ thuật | `01_plan/SPEC_<MODULE>.md` |
| Điều làm khác task, điều tự giả định, điều chưa kiểm | `deviations` của run |
| Bế tắc cần OWNER hoặc LEAD xử lý | `escalation` của run |

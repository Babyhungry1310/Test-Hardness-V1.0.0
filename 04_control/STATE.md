PHASE: EXECUTE
CYCLE: CYC-08
PROFILE: SHORT

## Handover board (updated: 2026-11-29, base đã kiểm @ 9899902)
### 1. Progress
- CYC-01…CYC-07 | PASS | chi tiết theo thẻ cycle và RVW tương ứng
- CYC-08 | BUILD | Kaizen Đợt 1 | Bước 1, Bước 2 DONE; cửa sổ trước Bước 3 DONE: TK-0062…TK-0066, F24, F58 (#111–#119); ghi nhận ở DEC-0036; O3.6 (#121), TK-0061 (#122), TK-0042 (#124), DEC-0039 (#125) DONE
### 2. Open risks
- RSK-0004 | OPEN | HIGH | owner: OWNER | E14=tách; chờ đóng
- RSK-0005 | OPEN | MEDIUM | owner: LEAD
- RSK-0006 | OPEN | MEDIUM | owner: LEAD
- RSK-0001 | OPEN | MEDIUM | owner: LEAD
### 3. Recent decisions
- DEC-0044 | ACTIVE | TK-0043 R2 L06; TK-0067 fixes TK-0043 trước Đ5-C
- DEC-0043 | ACTIVE | Soát thẻ: mỗi done_when có phép kiểm đối chiếu được (V1–V2), từ TK-0044
- DEC-0042 | ACTIVE | TK-0043: max_loops 3, L05 trong R2 chỉ sửa E40; PR lead/ mở cùng #130
- DEC-0041 | ACTIVE | TK-0055 R1 DONE (#127); mở lại TK-0043 sau R1 BLOCKED (#128)
- DEC-0040 | ACTIVE | Ghi nhận TK-0042 (D-T42), B9 thay câu WARN của DEC-0033, CYC-08
- DEC-0039 | ACTIVE | Gói bằng chứng, manifest, ngoại lệ model Đợt 1
- DEC-0038 | ACTIVE | Ghi nhận TK-0061: phân vai D-T61, G5 D-T61b, sửa công cụ còn treo
- DEC-0037 | ACTIVE | O3.6: thẻ Bước 3; chốt E5/E7/E16/E18; nguồn TK-0056
- DEC-0036 | ACTIVE | Ghi nhận cửa sổ trước Bước 3 và chuẩn bị O3.6
- Danh sách DEC ACTIVE đầy đủ: `04_control/decisions/`.
### 4. Next action
- TK-0043 R2 DONE (#130). Kế tiếp: Luna soát thẻ TK-0044 theo DEC-0043, Terra kiểm base mới trước L01. TK-0067 xử lý SAME_MODEL trước Đ5-C.
- Task sửa harness/ (TK-0055, TK-0046) và TK-0045 (.github/, O3.1) cần lệnh OWNER 🔒 trước khi mở PR.
- Chuỗi Bước 3–5: TK-0055 → TK-0043 → TK-0044 → TK-0045 → TK-0056 → TK-0046 → TK-0047 → Bước 4, 5; đồ thị SRC-0003 mục 2
- Câu mở DEC-0036 C1, C2: chờ OWNER
- Gate chuẩn: tools/gate.py v5 từ checkout origin/main, với --run-verify --run-tools-tests
### 5. Never do
- Không xuất PDF.
- Không dùng tên học viên thật trong dữ liệu thử.
- Không sửa `harness/` trong các chu kỳ thử khung; không chọn phương án của RFC-0001.
- Không sửa sản phẩm và bằng chứng của CYC-01, CYC-02.
- Không tuyên bố `scan` chặn được mọi prompt injection.

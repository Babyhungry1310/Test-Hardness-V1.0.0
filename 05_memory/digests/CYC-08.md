---
schema: 1
cycle: CYC-08
date: 2026-12-12
keywords: [kaizen, dot-1, validate, hook, gate, l5-1, kaizen-2, grok-4.6-build]
---
<!-- ANCHOR: RESULTS -->
## Results
- TK-0036 | DONE R2 | - | model ghi: xai/grok-4.5
- TK-0037 | DONE R1 | - | model ghi: xai/grok-4.5
- TK-0038 | DONE lead | -
- TK-0053 | DONE lead | -
- TK-0057 | DONE lead | -
- TK-0058 | DONE lead | -
- TK-0060 | DONE lead | -
- TK-0059 | DONE R1 | - | model ghi: codex/gpt-6-luna
- TK-0039 | DONE R1 | - | model ghi: codex/gpt-6-luna
- TK-0040 | DONE R1 | - | model ghi: GPT-6.2
- TK-0041 | DONE R4 | - | model ghi: gpt-6-luna
- TK-0062 | DONE R2 | - | model ghi: codex/gpt-6-luna
- TK-0063 | DONE R1 | - | model ghi: xai/grok-4.5
- TK-0064 | DONE R1 | - | model ghi: xai/grok-4.5
- TK-0065 | DONE R1 | - | model ghi: xai/grok-4.5
- TK-0066 | DONE R1 | - | model ghi: xai/grok-4.5
- TK-0061 | DONE R1 | - | model ghi: UNKNOWN
- TK-0042 | DONE R1 | PR #124 @ a47f692 | model ghi: UNKNOWN
- TK-0055 | DONE R1 | PR #127 @ 1441681 | model ghi: UNKNOWN
- TK-0043 | DONE R2 | PR #130 @ 9899902 | model ghi: UNKNOWN
- TK-0044 | DONE R1 | PR #134 @ 771838b | model ghi: UNKNOWN
- TK-0068 | DONE R1 | PR #137 @ 97d0a2a | model ghi: UNKNOWN
- TK-0045 | DONE R1 | PR #138 @ 8c84d2a | model ghi: UNKNOWN
- TK-0069 | DONE R2 | PR #146 @ ccc3040 | model ghi: UNKNOWN
- TK-0070 | DONE R1 | PR #149 @ 95ce01f | model ghi: UNKNOWN
- TK-0071 | DONE R1 | PR #153 @ fd94bce | model ghi: UNKNOWN
- TK-0072 | DONE R1 | PR #155 @ 4fe9c2f | model ghi: UNKNOWN
- TK-0073 | DONE R1 | PR #157 @ 9b372ef | model ghi: UNKNOWN
- TK-0074 | DONE R1 | PR #158 @ 91eb773 | model ghi: UNKNOWN
- TK-0046 | DONE R1 | PR #162 @ 5f96465 | model ghi: UNKNOWN
- TK-0047 | DONE R2 | PR #168 @ 10fd24d | model ghi: grok-4.5
- TK-0075 | DONE R1 | PR #176 @ 92bf45b | model ghi: claude-haiku-5-5
- TK-0076 | DONE R1 | PR #179 @ 86366e1 | model ghi: claude-haiku-5-5
- TK-0067 | DONE R1 | PR #180 @ df0de94 | model ghi: claude-opus-5-5
- TK-0048 | CANCELLED lead | -
- TK-0079 | DONE R2 | PR #194 @ 27a9a64 | model ghi: claude-haiku-5-5
- TK-0077 | DONE R2 | PR #198 @ d39ed19 | model ghi: claude-haiku-5-5
- TK-0080 | DONE R2 | PR #202 @ 90f74a1 | model ghi: claude-haiku-5-5
- TK-0081 | DONE R1 | PR #203 @ f2cb02c | model ghi: claude-haiku-5-5
- TK-0083 | DONE lead | PR #207 @ bf0b17f
- TK-0084 | DONE R1 | PR #210 @ ad2f586 | model ghi: claude-haiku-5-5
- TK-0082 | DONE R1 | PR #213 @ d584543 | model ghi: gpt-6-luna
- TK-0049 | DONE R1 | PR #216 @ faf31af | model ghi: solar-mini-4-5
- TK-0050 | DONE R1 | PR #220 @ fdc8529 | model ghi: gpt-6-luna
- TK-0086 | DONE lead | PR #223 @ 67cbb8e
- TK-0087 | DONE R1 | PR #224 @ eb5286e | model ghi: gpt-6-luna
- TK-0051 | DONE lead | PR #228 @ bfb967a
- TK-0052 | DONE lead | PR #231 @ 6fade76
<!-- END: RESULTS -->
<!-- ANCHOR: DECISIONS -->
## Decisions
- DEC-0031 | Kaizen Dot1 Bước 0: E14 tách tài khoản, E15 chuyển repo mẹ, 5 quyết định chặn
- DEC-0032 | Kaizen Dot1 P6d — E27–E43, Q-A…Q-I, supersedes thứ tự batch
- DEC-0033 | Cửa sổ trước Bước 2 — E44 linh hoạt model/review, V-RESP, quy tắc vận hành Đợt 1
- DEC-0035 | Cửa sổ trước Bước 3 — ngoại lệ gate G1 cho TK-0062/TK-0063
- DEC-0036 | Ghi nhận kết thúc cửa sổ trước Bước 3 và chuẩn bị O3.6
- DEC-0037 | O3.6 — thẻ Bước 3: chốt E5/E7/E16/E18, nguồn TK-0056, cách làm PR P3b
- DEC-0038 | Ghi nhận TK-0061 (B3a0): phân vai, G5, model UNKNOWN, việc sửa công cụ còn treo
- DEC-0039 | Quy tắc vận hành Đợt 1: gói bằng chứng, manifest, ngoại lệ bằng chứng model
- DEC-0040 | Ghi nhận TK-0042 và kết quả DEC-0039; cập nhật CYC-08
- DEC-0041 | Mở lại TK-0043 sau R1 BLOCKED
- DEC-0042 | TK-0043: nâng max_loops lên 3 để sửa E40 trong R2, không mở R3
- DEC-0043 | Soát thẻ: mỗi done_when có phép kiểm đối chiếu được trước khi giao
- DEC-0044 | Cấp L06 để sửa E20 và C1 trong TK-0043 R2
- DEC-0045 | TK-0044 L03: strict drift verify và đối chứng V2
- DEC-0046 | Cấp L03 và chấp nhận một phát hiện G5 cho TK-0045
- DEC-0047 | Cấp L04 cho TK-0045 R1; sửa hai test cũ trái yêu cầu mới
- DEC-0048 | TK-0045 R1: sửa tương thích stdin trong Git sh
- DEC-0049 | Sửa hai fixture TK-0045 sau merge
- DEC-0050 | Thẻ TK-0069 dạng khối cho gate; R1 BLOCKED, mở R2
- DEC-0051 | TK-0070: toàn vẹn phép quét hook trước O3.4; C16 tách riêng
- DEC-0052 | TK-0070 R1: trần 8 lượt và xác minh patch test ở L04
- DEC-0053 | Task 2: xử lý finding Hex bằng sửa nội dung, chưa cấp ngoại lệ
- DEC-0054 | TK-0072: fixture scan integrity and evidence conventions
- DEC-0055 | Tách TK-0056 thành TK-0073 và TK-0074; CI A′ không baseline; tách O3.4
- DEC-0056 | TK-0047: quy tắc neo TASKS, cycle liên quan và ngày lập; R1 BLOCKED, mở R2
- DEC-0057 | TK-0047 R2: cấp L05 sửa luật R3 khi Status ghi lùi ngày
- DEC-0058 | Ghi nhận TK-0047 R2, khép kế hoạch Avoid Blocked, chuyển việc còn mở
- DEC-0059 | Cho phép khảo sát A/B hook pre-push song song TK-0048
- DEC-0060 | Mở vòng 2 khảo sát A/B hook pre-push bằng gói 2.3 có canh gác
- DEC-0061 | Đóng khảo sát A/B hook pre-push ở CHƯA KẾT LUẬN, giữ baseline
- DEC-0062 | TK-0075: hook pre-push trả về trong hạn tổng khi lệnh con quá hạn (RSK-0007)
- DEC-0063 | Đưa thẻ TK-0076 (G11 Windows) và TK-0067 vào SRC-0003
- DEC-0064 | Ghi nhận phân loại finding O3.4 chạy lại trên Windows và điều kiện bật; O3.4 vẫn tắt
- DEC-0065 | Tách HARNESS.md: TK-0048 (phụ lục A–D → RATIONALE.md) và TK-0077 (mục 8 → DATA_CONTRACT.md)
- DEC-0066 | TK-0048: ghi nhận R1 và R2 BLOCKED, sửa thẻ TK-0048 và TK-0077, cho phép R3 là lượt cuối
- DEC-0067 | TK-0048: ghi nhận R3 BLOCKED, hủy TK-0048, lập thẻ TK-0079 không sửa tệp đóng băng, TK-0077 đổi depends_on
- DEC-0068 | TK-0079: ghi nhận R1 BLOCKED, sửa thẻ TK-0079 và TK-0077 (không hằng số hex dài), R2 là lượt cuối
- DEC-0069 | TK-0077: ghi nhận R1 BLOCKED (hằng số SHA bị hook báo), sửa thẻ TK-0077, R2 là lượt cuối
- DEC-0070 | Cập nhật con trỏ mục 8.x sau TK-0077 và luật WORKER: ba thẻ TK-0080..TK-0082, phần LEAD.md gộp vào TK-0049
- DEC-0071 | Nhập ap_dung_goi 0.7 vào tools/ (TK-0083) và chấp nhận kết quả Phiếu 2/3
- DEC-0072 | Follow-up TK-0083: ghi CYC-08, mục tools/README.md cho ap_dung_goi.py, xem lại timeout 600 giây của gate (TK-0084)
- DEC-0073 | Ngoại lệ một lần cho model solar-mini-4-5 trong TK-0049 R1
- DEC-0074 | TK-0050: pham vi C5, C7, C12, C13 Dot 1; tach noi CI (TK-0086) va H3-7 (TK-0087)
- DEC-0075 | TK-0087: nen output H3-7 bang tools/luu_output.py; nhanh task/ T2
- DEC-0076 | Chap nhan TK-0087 R1 kem loi da biet; chua dung luu_output.py lam bang chung; sua o the sau
- DEC-0077 | Buoc 5: the TK-0051 (16 dong L5.1), co dinh SHA va cap model L5.1, ghi huy TK-0048, hoan TK-0088
- DEC-0078 | Buoc 5: O5.1 YES cho bang L5.1, Q11 thu cong, Q12 diem do L5.1; the TK-0052
- DEC-0079 | Cong D5-C: goi Kaizen 2, diem dung 15%, verify main va nhom E rao may
- DEC-0080 | Kết thúc ngoại lệ Đ5-C và chuẩn bị RVW-CYC-08
<!-- END: DECISIONS -->
<!-- ANCHOR: RISKS -->
## Risks carried over
- RSK-0004 | Tác tử có shell trên máy OWNER có thể tự đẩy thẻ git hoặc merge; HIGH; DEC-0019 và PREFLIGHT chưa đồng bộ với E14
- RSK-0001 | Ngân hàng câu hỏi thật có thể chứa tên học viên; MEDIUM
- RSK-0005 | Kết quả PROVISIONAL bị hiểu là nghiệm thu; MEDIUM; hạn 2026-12-12 cần xét lại
- RSK-0006 | LEAD tự chọn model; MEDIUM; hạn 2026-12-12 cần xét lại
- X1–X5 thẩm định Kaizen 2: E40 schema, DEC-0019/DEC-0020 còn ACTIVE, hook thiếu khi push, đếm loop
<!-- END: RISKS -->
<!-- ANCHOR: LESSONS -->
## Lessons
- Điểm dừng 15% kích hoạt sau L5.1 (DEC-0079 B2): dừng hướng tách ngữ cảnh động, điều tra nguyên nhân ở Đợt 2
- L5.1: tổng prompt LEAD 697.546 → 663.273 (−4,9%), lượt A và B trái chiều; CS2 chưa thu thập được
- Ngoại lệ bằng chứng model (DEC-0039 B3) để lại 17 Run UNKNOWN; sau Đ5-C ghi model thực tế từ nhật ký công cụ
- Nhãn model trong Run phải là mã catalog, không chứa dấu gạch chéo; tên chọn khác actual (grok-4.6 → grok-4.6-build)
- Validator chỉ xét model của Run thêm trong PR; RVW dùng danh sách worker_models chuẩn hóa
- done_when đối chiếu tại commit merge của task; số đo tip chỉ tham khảo
- Test hook cần sh trong PATH trên Windows; lỗi môi trường tách khỏi lỗi sản phẩm
- Nhánh lead/ không thêm tệp run; G10 chỉ nhận nhánh task/
- Gói mã do Claude 2 soạn cần phép thử bắt được mã sai (TK-0087: hai lỗi lọt qua 13 test)
- Thẻ cycle/CYC-08 do OWNER đặt sau merge PR cổng
<!-- END: LESSONS -->

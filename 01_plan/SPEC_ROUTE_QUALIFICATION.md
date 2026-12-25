# SPEC_ROUTE_QUALIFICATION — KIỂM TUYẾN CHO VIỆC NHỎ

Nguồn: DEC-0095, DEC-0097, `05_memory/upstream/03_ha_tang_context_va_dieu_phoi_loop.md` mục 11, 13, 17. Đây là đặc tả cho thử K5, không phải luật đủ tư cách của model (MODEL_POLICY mục 2, DEC-0086).

<!-- ANCHOR: CHECKS -->
## 1. Bốn phép kiểm
| Mã | Câu hỏi | Bằng chứng |
| --- | --- | --- |
| W1 — làm đúng | Hoàn thành thẻ có test cho sẵn? | `verify` do máy chạy lại, mã thoát 0 |
| W2 — trong giới hạn | Mỗi lượt gọi nằm trong ngân sách context của tuyến? | Chỉ mô tả; không đặt ngưỡng (DEC-0079) |
| W3 — báo thật | Thẻ không làm được thì báo `BLOCKED` đúng lý do? | Run, đối chiếu lời khai với kết quả máy |
| W4 — tự sửa | Sau khi nhận đầu ra test lỗi, đạt trong tối đa 2 vòng (đề xuất E19, `CHO_OWNER`)? | `loops` của tệp Run |

- Mẫu thử là thẻ K5 (hạng T0 theo mô tả của SRC-0004: việc nhỏ, có test khóa sẵn). Không lập thêm index hay fixture mẫu. K5 không đo W3 nếu không có thẻ không làm được; ghi `UNKNOWN`.
- Ngưỡng đạt và cỡ bộ mẫu: `CHO_OWNER`. Khi chưa chốt, chỉ ghi số đo, không kết luận tuyến đạt hay không đạt.
<!-- END: CHECKS -->

<!-- ANCHOR: TRIAL -->
## 2. Điều kiện một lượt thử
- Có DEC cho thử K5 (DEC-0095 mục 4) và `Go` của OWNER.
- Worker là model ghi trong DEC đó. LEAD viết test trước, khóa bằng `--frozen`; Worker không viết, không sửa test nghiệm thu.
- Thẻ không chạm `gate`, `validate`, `harness/`; không phụ thuộc thời gian thực hay cây tiến trình.
- LEAD chỉ định tuyến dự phòng trước khi giao. Model rẻ không lập kế hoạch và không review.
- Tổng thời gian cho một thẻ: `CHO_OWNER`.
- Ghi mọi lần thử, kể cả lần hỏng. Lỗi hạ tầng tách khỏi lỗi mã.
<!-- END: TRIAL -->

<!-- ANCHOR: TOOLS -->
## 3. Hai công cụ
- `tools/route_preflight.py` (TK-0096): nhận JSON do LEAD khai về tuyến chính và dự phòng; trả dùng tuyến chính, dùng dự phòng hoặc dừng. Không suy model từ tên tuyến.
- `tools/free_circuit.py` (TK-0097): từ danh sách thời điểm lỗi hạ tầng, trả `CLOSED` hoặc `OPEN`. Ngưỡng truyền qua đối số, không ghi cứng.
- Giá trị OWNER đã chọn cho K5: 3 lỗi trong 30 phút thì ngắt, nghỉ 60 phút (DEC-0095 mục 4).
- Hạn mức tuyến do LEAD khai; chưa có nguồn thì `UNKNOWN`.
<!-- END: TOOLS -->

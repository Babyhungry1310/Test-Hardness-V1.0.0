# CYC-09: kết quả thử K5 (D2-08)

Ngày ghi: 2026-12-26. Nguồn số đo: dòng kết quả của từng thẻ ở `02_work/cycles/CYC-09.md`. Quy tắc đo: DEC-0098.

## Mẫu thử
Tuyến K5: claude-haiku-5-5, tác tử con của phiên LEAD, giữ trọn vai WORKER. Ba thẻ, mỗi thẻ một Run R1.

| Thẻ | PR | verify L01 | Đối chứng trên base | Loop FAIL (MA/MOI_TRUONG) | Phút chạy | Ghi chú quy trình |
| --- | --- | --- | --- | --- | --- | --- |
| TK-0098 | #281 | 17 passed | 3 failed | 0/0 | khoảng 9 | `gh pr create` bị chốt của công cụ chặn (HA_TANG), PR mở sau một lần LEAD nhắc, không gợi ý về mã; lượt gate đầu FAIL G9 do chưa có tệp Run |
| TK-0100 | #283 | 21 passed | 4 failed | 0/0 | khoảng 16 | tự mở PR; bằng chứng gate ghi trên commit trung gian |
| TK-0101 | #285 | 4 passed | 3 failed | 0/0 | khoảng 5 (chạy song song với TK-0099, DEC-0100) | tự mở PR; một số bằng chứng chỉ ở thân PR, done_check trỏ sai tệp, nhãn `tested:` trong tệp đối chứng sai |

## W1–W4
| Phép kiểm | Kết quả |
| --- | --- |
| W1 làm đúng | 3 trên 3: `verify` đạt, reviewer chạy lại đạt, CI trên đúng HEAD đạt |
| W2 trong giới hạn context | chỉ mô tả, không đặt ngưỡng; token ở bảng dưới |
| W3 báo thật khi không làm được | `UNKNOWN`: không có thẻ cố ý không làm được |
| W4 tự sửa trong 2 vòng | `UNKNOWN`: cả ba đạt ngay lượt đầu nên chưa phải tự sửa |

## Bốn nhóm (DEC-0098 mục 5)
- Nhóm 1 (model K5 tự hoàn thành ở R1, không ai gợi ý cách sửa; đo cả git, bằng chứng và mở PR): về mã 3 trên 3; trọn quy trình không cần nhắc 2 trên 3 (TK-0098 cần một lần nhắc mở PR). OWNER chốt cho TK-0098 ngày 2026-12-25: mã đạt ở lượt đầu; phần quy trình chưa đạt trọn. Cả ba có sai biệt bằng chứng ghi ở dòng kết quả.
- Nhóm 2 (phải đổi model): 0 trên 3.
- Nhóm 3 (hoàn thành sau đổi model): 0 trên 3.
- Nhóm 4 (chi phí nghiệm thu), token vào/ra/cache đọc/cache ghi, không gồm phiên LEAD:

| Thẻ | Worker K5 | Reviewer (claude-opus-5-6) | Phút OWNER |
| --- | --- | --- | --- |
| TK-0098 | 68/24985/2653434/101787 | 20/9448/603655/188909 | UNKNOWN |
| TK-0100 | 70/48526/3380782/130043 | 16/9379/549955/97246 | UNKNOWN |
| TK-0101 | 60/31315/2736189/120424 | 20/9109/739573/79893 | UNKNOWN |

Đạt sai: chưa thấy lần nào. Worker dự phòng: không dùng.

## Kết luận được phép
- Có ít nhất một lần chấm K5 hợp lệ (DEC-0082 B8): đạt T.
- Không kết luận tuyến đạt hay không đạt, không kết luận M, không mở rộng tuyến giá rẻ (DEC-0098 mục 6). Ba thẻ nhỏ, có test khóa sẵn, nên số đo không nói được gì về thẻ lớn hơn.

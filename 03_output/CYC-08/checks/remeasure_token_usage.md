# L5.1 — Bảng đối chứng usage

- Khung cũ: git:7ad7aa6; khung mới: git:561d7ef.
- Điểm đo: relay Orca/session và 9Router; usage lấy từ metadata `usageHistory` theo các khoảng đo.
- Tuyến yêu cầu nhất quán cho 12 lượt: LEAD `cx/gpt-6.1-sol`; WORKER `cx/gpt-6-luna`. Model thực tế từ metadata `model`.
- Không so trực tiếp với L1.1 (DEC-0033).

| khung | phien | lan | vai | tuyen | actual | prompt_tokens | cached_tokens | completion_tokens | CS1 | CS2 | CS3 | CS4 |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| khung-cu | 1 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 41022 | 15872 | 172 | 0.004193 | n/a | n/a | 25012 |
| khung-cu | 2 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 204184 | 143488 | 970 | 0.004751 | n/a | n/a | 44536 |
| khung-cu | 3 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 89161 | 63872 | 221 | 0.002479 | n/a | n/a | 25015 |
| khung-cu | 3 | A | WORKER | cx/gpt-6-luna | gpt-6-luna | 34012 | 15232 | 176 | 0.005175 | n/a | 4 | 18636 |
| khung-cu | 1 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 41019 | 15872 | 168 | 0.004096 | n/a | n/a | 25009 |
| khung-cu | 2 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 232313 | 183296 | 1087 | 0.004679 | n/a | n/a | 48974 |
| khung-cu | 3 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 89847 | 64256 | 218 | 0.002426 | n/a | n/a | 25271 |
| khung-cu | 3 | B | WORKER | cx/gpt-6-luna | gpt-6-luna | 33981 | 15232 | 145 | 0.004267 | n/a | 4 | 18605 |
| khung-moi | 1 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 114340 | 102656 | 452 | 0.003953 | n/a | n/a | 26136 |
| khung-moi | 2 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 187320 | 150144 | 839 | 0.004479 | n/a | n/a | 51894 |
| khung-moi | 3 | A | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 82525 | 59264 | 182 | 0.002205 | n/a | n/a | 22866 |
| khung-moi | 3 | A | WORKER | cx/gpt-6-luna | gpt-6-luna | 34523 | 15104 | 183 | 0.005301 | n/a | 12 | 19177 |
| khung-moi | 1 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 67129 | 39168 | 335 | 0.004990 | n/a | n/a | 27751 |
| khung-moi | 2 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 129407 | 99840 | 690 | 0.005332 | n/a | n/a | 44347 |
| khung-moi | 3 | B | LEAD | cx/gpt-6.1-sol | gpt-6.1-sol | 82552 | 74240 | 213 | 0.002580 | n/a | n/a | 22883 |
| khung-moi | 3 | B | WORKER | cx/gpt-6-luna | gpt-6-luna | 34576 | 15232 | 219 | 0.006334 | n/a | 12 | 19221 |

## Tổng hợp CS1–CS4

| phien | vai | khung | CS1 TB | CS1 lệch | CS2 TB | CS3 TB | CS4 max(A,B) |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: |
| 1 | LEAD | khung-cu | 0.004144 | 0.000097 | n/a | n/a | 25012 |
| 2 | LEAD | khung-cu | 0.004715 | 0.000072 | n/a | n/a | 48974 |
| 3 | LEAD | khung-cu | 0.002453 | 0.000052 | n/a | n/a | 25271 |
| 3 | WORKER | khung-cu | 0.004721 | 0.000908 | n/a | 4.000000 | 18636 |
| 1 | LEAD | khung-moi | 0.004472 | 0.001037 | n/a | n/a | 27751 |
| 2 | LEAD | khung-moi | 0.004905 | 0.000853 | n/a | n/a | 51894 |
| 3 | LEAD | khung-moi | 0.002393 | 0.000375 | n/a | n/a | 22883 |
| 3 | WORKER | khung-moi | 0.005817 | 0.001033 | n/a | 12.000000 | 19221 |

## Ghi chú

- CS1: tổng completion_tokens chia tổng prompt_tokens; prompt_tokens đã gồm cached_tokens, được báo riêng.
- CS1 TB: trung bình hai tỷ lệ A/B; CS1 lệch: trị tuyệt đối hiệu A/B. CS4: giá trị prompt_tokens lớn nhất của một event; tổng hợp lấy max(A,B).
- CS2 n/a vì chưa có log số lần đọc toàn bộ file; không ước lượng. CS3 n/a với LEAD vì chỉ đo số dòng phản hồi cuối của WORKER.
- Giới hạn context của hai model chưa được xác minh; CS4 chỉ ghi đỉnh đo được. Phiên 3 tách số đo LEAD và WORKER.
- 19 event điều phối không thuộc phiên đo đã được loại; còn 57 event hợp lệ trong 12 khoảng đo.

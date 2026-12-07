---
schema: 1
id: DEC-0065
date: "2026-12-06"
title: "Tách HARNESS.md: TK-0048 (phụ lục A–D → RATIONALE.md) và TK-0077 (mục 8 → DATA_CONTRACT.md)"
proposed_by: LEAD
decided_by: OWNER
cycle: CYC-08
origin: "DEC-0031"
supersedes: ""
cancels: []
waives: []
affects: [TK-0048, TK-0077, TK-0049, "06_sources/SRC-0003_kaizen-chi-tiet-dot1.md", "04_control/STATE.md"]
keywords: [harness, tach-file, rationale, data-contract, buoc-4]
---
## Status (newest first)
- 2026-12-06 | ACTIVE
<!-- ANCHOR: CONTEXT -->
## Context
| Mã | Dữ kiện | Nguồn |
| --- | --- | --- |
| A1 | Thẻ P5 TK-0048 gộp phụ lục A–D và mục 8 trong một thẻ; verify dùng `--checks C9` (không tồn tại); số dòng ghi 916, nay là 1104. | SRC-0003 @ `7ad7aa6`; main `3c93761` |
| A2 | `gate.py --task TK-0048` thoát 2 vì thẻ YAML Bước 4 chưa có trong SRC-0003 (Q-E). | main |
| A3 | Con trỏ `harness/HARNESS.md#CONCEPTS` (6) và `#THEORIES` (2) nằm ở README.md, GLOSSARY.md, extensions, LEAD.md, SPEC, và bản ghi lịch sử không được sửa. "mục 8.x" được nhắc ở 13 file ngoài HARNESS (`git grep 'mục 8\.[0-9]'` trên main). | `git grep` trên main |
| A4 | Năm thẻ loại nâng cấp trước đây (#109, #124, #127, #137, #162) chạy ở nhánh `task/`, có run record và nâng VERSION. HARNESS mục 11 ghi "`upgrade/<version>` kèm DEC". | git log |
| A5 | `c9` không đọc HARNESS.md; `anchored()` đếm cả neo nằm trong khối rào. | `tools/validate.py` |
| A6 | POINTER_GRAMMAR mục 3 giới hạn neo theo bảng; HARNESS.md có `CONCEPTS`, `THEORIES`. | `harness/schemas/POINTER_GRAMMAR.md` |
| A7 | Khối chuyển tại main `3c93761` (`harness/HARNESS.md`, LF, mỗi dòng có xuống dòng cuối): phụ lục A–D dòng 730–1104 `sha256:fd87c424a3ea9aaafa963df8a9d0cbbfdf283bd53ab634db16f6ffa71ceb0542`; mục 8 dòng 601–659 `sha256:db33eb55068a1f4bf58f1bcca797fbb0d9b91dae98d6fdc657e20f69c9eec4c8`. | `git show 3c93761:harness/HARNESS.md` |
<!-- END: CONTEXT -->
<!-- ANCHOR: OPTIONS -->
## Options considered
- A (chọn): hai thẻ, chuyển nguyên văn theo dải dòng, giữ neo và tiêu đề chuyển hướng trong HARNESS.md, giữ tên RATIONALE.md.
- B: một thẻ như P5. Không chọn: một Run quá lớn cho WORKER; lỗi neo phụ lục kéo theo mục 8.
- C: đổi tên RATIONALE.md thành APPENDICES.md. Không chọn: lệch 4 tài liệu kế hoạch; rủi ro trùng neo xử lý được bằng test.
- D: sửa mọi con trỏ cũ sang file mới. Không chọn: chạm file ngoài write_scope và bản ghi lịch sử.
<!-- END: OPTIONS -->
<!-- ANCHOR: RATIONALE -->
## Decision and rationale
| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| B1 | Thay thẻ P5 TK-0048 bằng hai thẻ trong SRC-0003: TK-0048 (phụ lục A–D → `harness/RATIONALE.md`) và TK-0077 (mục 8 → `harness/DATA_CONTRACT.md`, `depends_on [TK-0048]`). | OWNER chốt 2026-12-06 |
| B2 | Chuyển nguyên văn theo dải dòng ở base lúc giao. HARNESS.md giữ neo `CONCEPTS`, `THEORIES` và tiêu đề `## 8` làm điểm chuyển hướng. Không sửa con trỏ cũ ở file khác. | OWNER chốt 2026-12-06 |
| B3 | Hai Run chạy ở nhánh `task/TK-nnnn-R1` theo tiền lệ ở A4; DEC này là DEC đi kèm việc nâng cấp khung. Sửa câu chữ HARNESS mục 11 cho khớp thực tế là việc của thẻ khác. | OWNER chốt 2026-12-06 |
| B4 | Mỗi thẻ nâng VERSION một mức PATCH, tính từ VERSION ở base lúc giao (HARNESS mục 11: PATCH là sửa câu chữ, làm rõ; chuyển nguyên văn không đổi cơ chế). | OWNER chốt 2026-12-06 |
| B5 | TK-0049 đổi thành `depends_on [TK-0048, TK-0077]`; Đ4-A nghiệm thu sau khi cả hai thẻ merge; O4.1 đổi thành "4 merge TK-0048, TK-0077, TK-0049, TK-0050". | OWNER chốt 2026-12-06 |
| B6 | E28 (frontmatter đủ để ra quyết định) chuyển sang TK-0049; TK-0048 chỉ giữ yêu cầu dòng đầu của file mới nêu mục đích. Lý do: chuyển nguyên văn không làm được E28. | OWNER chốt 2026-12-06 |
| B7 | Mỗi Run cần lệnh 🔒 riêng của OWNER cho các file `harness/` trong write_scope. `max_loops: 3`. | OWNER chốt 2026-12-06 |
| B8 | `BATCH_RULES` không có trong bảng neo của POINTER_GRAMMAR mục 3: ghi nhận, xử lý ở thẻ khác. | OWNER chốt 2026-12-06 |
| B9 | Batch nối tiếp B4a (TK-0048) rồi B4a2 (TK-0077); không chạy song song vì write_scope giao nhau. | OWNER chốt 2026-12-06 |
| B10 | Mỗi thẻ được đổi dòng "Phiên bản" của HARNESS.md cùng số với `harness/VERSION` (C12); đây là ngoại lệ duy nhất cho ràng buộc "không đổi dòng nào khác". | OWNER chốt 2026-12-06 |
<!-- END: RATIONALE -->
<!-- ANCHOR: CONSEQUENCES -->
## Consequences
- Bước 4 có 4 Run: TK-0048, TK-0077, TK-0049, TK-0050, theo thứ tự.
- PR này mở trên main `3c93761`, sau khi #180 (TK-0067) và #181 (DEC-0064, O3.4) đã merge.
- VERSION ở base là 1.1.1; dự kiến 1.1.2 sau TK-0048, 1.1.3 sau TK-0077 (nếu không có PR nào khác nâng VERSION xen vào).
<!-- END: CONSEQUENCES -->

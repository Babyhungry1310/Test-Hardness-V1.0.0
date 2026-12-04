# NOTICE — tools/injection_scan.py

`tools/injection_scan.py` là bản viết lại bằng Python, phái sinh từ mã nguồn của Open GSD Core, phát hành theo giấy phép MIT.

- Repo nguồn: https://github.com/open-gsd/gsd-core
- Nguồn ghim:
commit 663f9ad90d31b09b457253bcff0d622c98d6b10f
- `scripts/prompt-injection-scan.sh`: blob git:3b8e6adbcbc84bfe77ff988cf4c4a64d31225852
- `scripts/base64-scan.sh`: blob git:8f99db627e10172194f4bf6aeabd3a19dc563e91
- `LICENSE`: blob git:d47f8ea21c0c46de01da7f0f61f92d4bee44631b
- Quyết định: DEC-0037 (A2, B5), DEC-0055.

## Phần phái sinh
- Bộ mẫu: 34 phần tử `PATTERNS` (P01…P34) và 18 phần tử `DECODED_PATTERNS` (D01…D18), giữ thứ tự nguồn, chuyển sang Python `re` với IGNORECASE; `[[:space:]]` thành lớp khoảng trắng ASCII; biên trái `(^|[^[:alnum:]])` thành `(?<![A-Za-z0-9])`.
- Ngưỡng base64: chuỗi `[A-Za-z0-9+/]{40,}={0,3}`, tối đa 1000 chuỗi mỗi file, giải mã kiểm chặt, cần ít nhất 70% ký tự in được; chỉ bỏ qua payload data URI (nguồn bỏ cả dòng), ranh giới payload mơ hồ thì báo quét một phần.
- Khác nguồn: chỉ quét `.md` khi dùng `--diff` và `--dir`; mức cảnh báo mặc định; giới hạn file 2 MiB, dòng 1 MiB; bỏ qua file nhị phân; không dùng file ignore; allowlist đường dẫn riêng của repo này; `--diff` đọc tên file qua `git diff -z`; chạy từ gốc repo.

## Giấy phép nguồn (nguyên văn)

MIT License

Copyright (c) 2026 Open GSD

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

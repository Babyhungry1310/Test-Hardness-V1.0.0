# MODEL POLICY — GHI NHẬN MODEL

Model metadata chỉ phục vụ ghi nhận. Không dùng model, catalog, tên model hay việc so sánh model làm điều kiện giao việc, kiểm định, gate hoặc nghiệm thu. Không rõ thì ghi UNKNOWN; không suy actual từ nguồn trong catalog, route, requested model, tên agent hay cấu hình.

Catalog và matrix, nếu được duy trì, là dữ liệu tham khảo; không cấp quyền và không quyết định pass/fail.

## 1. Dữ liệu catalog
<!-- ANCHOR: CATALOG_FIELDS -->
Các trường model, nguồn, tuyến và khả dụng là metadata tùy chọn; không dùng để chặn việc.
<!-- END: CATALOG_FIELDS -->
<!-- ANCHOR: ROUTE_CHECKS -->
Probe có thể lưu làm dữ liệu lịch sử; không khẳng định model của phiên khác.
<!-- END: ROUTE_CHECKS -->
## 2. Eligibility
<!-- ANCHOR: ELIGIBILITY -->
Không có điều kiện đủ tư cách dựa trên model hoặc catalog. LEAD phân công theo yêu cầu công việc và nguồn lực sẵn có.
<!-- END: ELIGIBILITY -->
## 3. Phân công
<!-- ANCHOR: ROLE_ORDER -->
LEAD ghi yêu cầu phân công khi hữu ích; trường chưa biết ghi `UNKNOWN`. DEC chỉ điều chỉnh phạm vi khi có hiệu lực hợp lệ.
<!-- END: ROLE_ORDER -->
## 4. Độc lập REVIEWER
### 4.1. Metadata model
<!-- ANCHOR: SAME_MODEL -->
Model metadata, kể cả `UNKNOWN`, không xác lập hoặc phủ định tính độc lập và không là điều kiện pass/fail.
<!-- END: SAME_MODEL -->
### 4.2. Kiểm định độc lập
<!-- ANCHOR: REVIEWER_INDEPENDENCE -->
REVIEWER làm việc trong phiên độc lập, không tham gia tạo nội dung được kiểm, và tự kiểm toàn bộ diff cùng bằng chứng, tiêu chí nghiệm thu và các kiểm tra kỹ thuật, bảo mật, quyền áp dụng. Không tự kiểm phần mình tạo.
<!-- END: REVIEWER_INDEPENDENCE -->
## 5. Ghi nhận
<!-- ANCHOR: REQUESTED_ACTUAL -->
Có thể ghi model yêu cầu và model hiển thị; nếu không có nguồn phù hợp thì ghi `UNKNOWN`. Việc ghi nhận không quyết định kết quả.
<!-- END: REQUESTED_ACTUAL -->
## 6. Thiếu metadata
<!-- ANCHOR: NO_MODEL -->
Thiếu hoặc `UNKNOWN` model metadata không tự dừng công việc; áp dụng các điều kiện kỹ thuật, bảo mật, quyền và review độc lập hiện hành.
<!-- END: NO_MODEL -->

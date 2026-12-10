# Báo cáo đối chiếu Gold · Nhóm Day24

Nguồn: bảng Coach chiếu ở T8, so với bộ snapshot v1 `r2_L<n>_K2.csv` đã khóa ở commit `<mốc commit v1>`. Gold không nằm trong fork; tệp này chỉ ghi lại số từ bảng chiếu.

## 1. F1 theo lớp (cặp đúng lớp, BEV-IoU ≥ 0,50)

| Lớp | Số hộp Gold | Số hộp nhóm | Cặp khớp | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | | | | | | |
| Truck | | | | | | |
| Bus | | | | | | |
| Pedestrian | | | | | | |
| Cyclist | | | | | | |
| **F1 có trọng số** (theo số hộp Gold) | | | | | | |

## 2. Hình học

| Chỉ số | Giá trị | Ngưỡng rubric |
| --- | ---: | --- |
| Số ca ngược đầu (lệch > 90°) | | 0 ca = 4 điểm, 1 = 3, 2 = 1, ≥ 3 = 0 |
| Sai số đáy trung bình (m) | | ≤ 0,20 m |
| Sai số kích thước trung bình (lớn nhất trong l, w, h) | | ≤ 15% |
| Số cặp E7 (BEV-IoU 0,50–0,70) | | |

## 3. Chuyển tiếp qua các lượt (Coach so cặp lượt)

| Cặp lượt | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) |
| --- | ---: | ---: | ---: |
| T → K1 | | | |
| K1 → K2 | | | |

## 4. Ca các lượt giữ nguyên nhưng Gold cho thấy vẫn sai

| Frame | Box | Lớp | Lỗi theo Gold | Bằng chứng trong snapshot/audit |
| --- | --- | --- | --- | --- |
| | | | | |

## 5. Ba nhận xét có số
1. Lỗi còn sót sau v1: <mã lỗi, số ca / tổng, phần việc>.
2. Thao tác kiểm gây thêm lỗi và cách phòng tránh: <số ca đúng → sai, thao tác, biện pháp>.
3. Pre-label sai mà cả nhóm không sửa: <số ca, lớp, khoảng cách>.

## 6. Hiệu suất (mục 9.3, không chấm điểm)

| Chỉ số | Giá trị |
| --- | ---: |
| Số cuboid trong v1 | |
| Tổng số phút gán và kiểm ở hai vòng | |
| Cuboid / giờ | |
| Số hộp trong 30 m: v0 → v1 | |

# Quyết định QC 5 · Nhóm Day24

## Phạm vi lô
- Lô: toàn bộ 4 phần việc L1–L4 (24 frame), bản nhãn v1 = `r2_L1_K2.csv` … `r2_L4_K2.csv`, khóa ở commit `9a6b3cc`.
- Guideline áp dụng: `guideline_v1.md` (ĐX-01…ĐX-04, gồm Đơn A). Lịch: `schedule_r2.csv`.
- Mẫu cuboid: `qc5.csv`, 60 hộp duy nhất trong 50 m, bốc bằng `qc5_sample.py` với seed `20261210`. Phân bố: L1 17, L2 16, L3 12, L4 15. Có 3 Truck và 21 hộp ở dải 30–50 m.
- Mẫu quét frame: `qc5-frames.csv`, mỗi phần việc 1 frame thưa hộp nhất: `s03f34`, `s03f25`, `s05f54`, `s01f32`.

## Cách kiểm
- 3 hộp xác minh từ bằng chứng có sẵn: 2 lỗi E2 đã ghi trong `audit_log_r1.csv` (lượt 2, kèm số đo mặt đường) mà hộp giữ nguyên trong v1, và hộp trùng `s02f06` box `2451` (BEV-IoU 0,907 với box `2440`).
- Quét frame E5 bằng LiDAR: tìm cụm điểm cao hơn mặt đường 0,3–4 m, không nằm trong hộp nào của v1, rồi lọc cụm ≤ 30 m có kích thước giống xe hoặc người đi xe (≥ 60 điểm). Các cụm mỏng hoặc cao 3–4 m (cây, tường, hàng rào) bị loại.
- 57 hộp còn lại kiểm bằng số đo trên point cloud, **chưa đối chiếu ảnh camera**:
  - đáy hộp so với mặt đường, đo theo 2 cách (nền vòng 4 m và nền vòng 1,5 m sát hộp); ghi lỗi E2 khi cả hai cùng lệch quá 0,3 m;
  - kích thước so với Bảng 4.3 nới ±15%; ghi lỗi E3 khi vượt dải này;
  - cờ `checks.py`.
- Hộp chỉ có thể kết luận bằng camera (hướng đầu, lớp, vật thưa điểm) hoặc có hai số đo không thống nhất được để **chưa xác minh**, không tính đúng hay sai.

## Kết quả

| Mục | Số |
| --- | ---: |
| Hộp trong mẫu | 60 |
| Hộp đã kết luận | 45 (37 đúng, 8 sai) |
| Hộp chưa xác minh (cần camera) | 15 |
| Hộp ở frame khó do Coach chỉ định | 0 / 6 (chưa có danh sách) |
| Lỗi nặng đã xác minh | 0 |
| Lỗi chính đã xác minh | 8 |
| Tỷ lệ lỗi chính | 8 / 45 = 17,8% (tối thiểu 8 / 60 = 13,3% nếu 15 hộp còn lại đều đúng) |
| Frame đã quét / đã chốt | 4 / 4 (quét LiDAR, chưa đối chiếu camera) |
| Ứng viên E5 ≤ 30 m chờ xác minh | 12 (`qc5-frames.csv`, F01–F12) |
| E5 đã xác minh | 0 |

Tám lỗi chính:

| QC | Phần việc | Frame | Box | Lớp | Lỗi | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| Q037 | L3 | `s02f06` | `2451` | Car | E6 | Hộp trùng, BEV-IoU 0,907 với box `2440` |
| Q044 | L3 | `s05f39` | `2480` | Car | E2 | Đáy thấp hơn nền khoảng 1,0 m (audit vòng 1) |
| Q045 | L3 | `s05f39` | `2483` | Car | E2 | Đáy cao hơn mặt đường khoảng 1,7 m (audit vòng 1) |
| Q041 | L3 | `s02f24` | `2466` | Car | E2 | Đáy cao +0,37 m / +0,32 m |
| Q047 | L4 | `s01f54` | `26590` | Cyclist | E2 | Đáy chìm −0,47 m / −0,66 m |
| Q051 | L4 | `s03f05` | `26604` | Cyclist | E3 | l 1,17 m, h 1,00 m |
| Q060 | L4 | `s05f44` | `26625` | Cyclist | E3 | l 1,34 m, h 0,78 m; kèm đáy cao +0,65 m |
| Q048 | L4 | `s01f54` | `26601` | Car | E3 | h 2,55 m, w 2,11 m; nghi Truck/van |

## Áp luật theo thứ tự (mục 8.5)
1. Lỗi nặng trong mẫu hoặc E5 nặng đã xác minh: chưa có.
2. Số liệu mâu thuẫn, dòng ngoài phạm vi, thiếu thông tin bắt buộc: không có mâu thuẫn trong các hộp đã kết luận.
3. Hạn ngạch: còn 15 hộp chưa xác minh và chưa có 6 hộp frame khó. Theo thứ tự luật, bước này cho **Hold**.
4. Lỗi chính > 5% số cuboid đã kiểm: 8/45 = 17,8%. Kể cả khi 15 hộp còn lại đều đúng, tỷ lệ vẫn là 8/60 = 13,3% > 5% (ngưỡng là 3/60).

## Quyết định: **Rework**

Căn cứ: phần còn thiếu (15 hộp chưa xác minh, hộp frame khó, 12 ứng viên E5 chờ camera) chỉ có thể thêm lỗi, không thể đưa tỷ lệ lỗi chính xuống ≤ 5%. Nếu một ứng viên E5 ≤ 30 m được xác minh là vật thật bị sót thì đó là lỗi nặng, cũng dẫn tới Rework. Vì vậy nhóm không giữ Hold mà ghi Rework.

Việc cần làm khi Rework:
1. L3 (tác giả Gia): xóa hộp trùng `2451`, kiểm camera ở vị trí cũ (6,27; 13,07) xem có thiếu xe; hạ hoặc nâng đáy `2480`, `2483`, `2466`.
2. L4 (tác giả Trinh): sửa đáy `26590`, kích thước `26604`, `26625`, kiểm lại lớp và kích thước `26601`.
3. Rà các phần việc theo cờ `checks.py` (`R_DAY`, `R_SIZE`) còn lại trong bảng cổng QC, đối chiếu camera với 15 hộp chưa xác minh và 12 ứng viên E5, rồi bốc mẫu lại.

## Ký
- Người lập: Nguyễn Mạnh Đức (`Duc`, điều phối) · 10/12/2026
- QA lead xác nhận: Ngọ Đức Trinh (`Trinh`) · chờ ký

# Quyết định QC 5 · Nhóm Day24

## Phạm vi lô
- Lô: toàn bộ 4 phần việc L1–L4 (24 frame), bản nhãn v1 = `r2_L1_K2.csv` … `r2_L4_K2.csv`, khóa ở commit `9a6b3cc`.
- Guideline áp dụng: `guideline_v1.md` (ĐX-01…ĐX-04, gồm Đơn A). Lịch: `schedule_r2.csv`.
- Mẫu cuboid: `qc5.csv`, 60 hộp duy nhất trong 50 m, bốc bằng `qc5_sample.py` với seed `20261210`. Phân bố: L1 17, L2 16, L3 12, L4 15. Có 3 Truck và 21 hộp ở dải 30–50 m.
- Mẫu quét frame: `qc5-frames.csv`, mỗi phần việc 1 frame thưa hộp nhất: `s03f34`, `s03f25`, `s05f54`, `s01f32`.

## Cách kiểm
- 3 hộp xác minh từ bằng chứng có sẵn: 2 lỗi E2 đã ghi trong `audit_log_r1.csv` (lượt 2, kèm số đo mặt đường) mà hộp giữ nguyên trong v1, và hộp trùng `s02f06` box `2451` (BEV-IoU 0,907 với box `2440`).
- 57 hộp còn lại kiểm bằng số đo point cloud: đáy so với mặt đường theo 2 cách (nền vòng 4 m và vòng 1,5 m), chỉ ghi E2 khi cả hai cùng lệch quá 0,3 m; kích thước so với Bảng 4.3 nới ±15%; cờ `checks.py`.
- 15 hộp không kết luận được bằng số đo được đối chiếu **ảnh camera** (Coach đồng ý cho xem, ảnh chỉ cắt cục bộ trên máy, không đưa vào repo): chiếu hộp lên camera bằng `calib.json`, xem đầu/đuôi xe so với mặt +X của hộp và vật có thật không. Hướng được kiểm lại bằng tính toán: góc giữa +X của hộp và hướng tới camera.
- Quét frame E5: tìm cụm điểm LiDAR cao hơn mặt đường 0,3–4 m không thuộc hộp nào của v1, lọc 12 cụm ≤ 30 m có kích thước giống xe hoặc người đi xe (F01–F12), rồi đối chiếu ảnh camera.

## Kết quả

| Mục | Số |
| --- | ---: |
| Hộp trong mẫu | 60 |
| Hộp đã kết luận | 53 (42 đúng, 11 sai) |
| Hộp chưa xác minh được | 7 (ảnh tối, bị che hoặc hộp nằm sau bụi cây) |
| Hộp ở frame khó do Coach chỉ định | 0 / 6 (chưa có danh sách) |
| **Lỗi nặng đã xác minh** | **2** (E1 ngược đầu) |
| Lỗi chính đã xác minh | 9 |
| Tỷ lệ lỗi chính | 9 / 53 = 17,0% |
| Frame đã quét / đã chốt | 4 / 4 |
| Ứng viên E5: không phải lỗi / không xác minh được | 8 / 4 (bị xe ngay cạnh camera che) |
| E5 đã xác minh | 0 |

Các lỗi đã xác minh:

| QC | Phần việc | Frame | Box | Lớp | Lỗi | Mức | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q004 | L1 | `s03f07` | `24755` | Car | E1 | **nặng** | Camera sau thấy đầu xe hướng về camera; +X của hộp (yaw 91°) hướng ra xa |
| Q021 | L2 | `s01f55` | `3650` | Car | E1 | **nặng** | Camera trước thấy đuôi xe (đèn hậu, biển số); +X của hộp (yaw 93°) hướng về camera |
| Q002 | L1 | `s02f15` | `24894` | Cyclist | E6 | chính | Hộp đặt lên hàng xe máy dựng sau hàng rào, không có người lái |
| Q037 | L3 | `s02f06` | `2451` | Car | E6 | chính | Hộp trùng, BEV-IoU 0,907 với box `2440` |
| Q044 | L3 | `s05f39` | `2480` | Car | E2 | chính | Đáy thấp hơn nền khoảng 1,0 m (audit vòng 1) |
| Q045 | L3 | `s05f39` | `2483` | Car | E2 | chính | Đáy cao hơn mặt đường khoảng 1,7 m (audit vòng 1) |
| Q041 | L3 | `s02f24` | `2466` | Car | E2 | chính | Đáy cao +0,37 m / +0,32 m |
| Q047 | L4 | `s01f54` | `26590` | Cyclist | E2 | chính | Đáy chìm −0,47 m / −0,66 m |
| Q051 | L4 | `s03f05` | `26604` | Cyclist | E3 | chính | l 1,17 m, h 1,00 m |
| Q060 | L4 | `s05f44` | `26625` | Cyclist | E3 | chính | l 1,34 m, h 0,78 m; kèm đáy cao +0,65 m |
| Q048 | L4 | `s01f54` | `26601` | Car | E3 | chính | h 2,55 m, w 2,11 m; nghi Truck/van |

## Áp luật theo thứ tự (mục 8.5)
1. Lỗi nặng trong mẫu: **có 2** (E1 ngược đầu ở L1 `24755` và L2 `3650`) → **Rework**.
2. Các bước sau không cần xét để ra quyết định. Ghi để tham khảo: lỗi chính 9/53 = 17,0% (tối thiểu 9/60 = 15,0%), vượt ngưỡng 5%; còn 7 hộp chưa xác minh, chưa có hộp frame khó và 4 ứng viên E5 không xác minh được.

## Quyết định: **Rework**

Căn cứ: có 2 lỗi nặng đã xác minh trong mẫu cuboid. Tỷ lệ lỗi chính cũng vượt 5%.

Việc cần làm khi Rework:
1. Xoay lại 180° hộp `s03f07` box `24755` (L1) và `s01f55` box `3650` (L2), rồi rà hướng mọi hộp còn cờ `R_NGUOCDAU`/`R_HUONG`.
2. L1: xóa các hộp Cyclist đặt lên xe máy dựng không người ở `s02f15` (bắt đầu từ `24894`), đối chiếu camera từng hộp Cyclist trong frame này.
3. L3 (tác giả Gia): xóa hộp trùng `2451`, kiểm camera ở vị trí cũ (6,27; 13,07); sửa đáy `2480`, `2483`, `2466`.
4. L4 (tác giả Trinh): sửa đáy `26590`, kích thước `26604`, `26625`, kiểm lại lớp và kích thước `26601`.
5. Đối chiếu camera với 7 hộp chưa xác minh, nhận danh sách frame khó từ Coach, rồi bốc mẫu lại.

## Ký
- Người lập: Nguyễn Mạnh Đức (`Duc`, điều phối) · 10/12/2026
- QA lead xác nhận: Ngọ Đức Trinh (`Trinh`) · chờ ký

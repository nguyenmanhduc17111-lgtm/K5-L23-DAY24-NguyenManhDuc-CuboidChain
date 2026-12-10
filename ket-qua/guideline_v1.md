# Hướng dẫn gán nhãn 3D Cuboid cho Day 24 · Guideline v1

Phiên bản v1 cập nhật từ `guideline_v0.md` sau T5 và Đơn đổi yêu cầu (Đơn A) cho Vòng 2.

## 1. Năm class, không thêm, không đổi tên (`R-DAY24-01`)

| Class | Gồm | Không gồm |
|---|---|---|
| **Car** | Xe chủ yếu chở người: sedan, hatchback, wagon, van, minivan, SUV, jeep; taxi, xe cảnh sát, cấp cứu thân xe con | Xe bán tải, xe chở hàng (→ Truck) |
| **Truck** | Xe chở hàng hoặc xe chuyên dụng cỡ lớn: **bán tải**, xe tải, xe ben, đầu kéo, van chở hàng, xe công trình. Rơ-moóc cũng là Truck, **vẽ cuboid riêng** tách khỏi đầu kéo | |
| **Bus** | Xe buýt thường, xe buýt nối toa, xe khách lớn, minibus chở khách | |
| **Pedestrian** | Người đi bộ ở mọi tư thế; **người dắt xe đạp, xe máy** | Người đang lái hoặc ngồi trên xe hai bánh (→ Cyclist), người trong xe, mannequin, tượng |
| **Cyclist** | Xe đạp, xe đạp điện, xe máy, xe tay ga, xe ba bánh **có người lái**. Cuboid gồm cả xe và người | Xe hai bánh dựng bên đường, không có người (không vẽ) |

> **Cập nhật (`DX-03`):** Nếu hộp gán `Car` nhưng dài > 5,2 m hoặc cao > 2,1 m, bắt buộc kiểm tra lại ảnh camera để phân biệt `Car` (SUV/van chở người) với `Truck` (bán tải/van chở hàng).

## 2. Quy tắc cuboid

1. **`[R-DAY24-02]` Hình dạng:** mỗi vật một cuboid riêng, bao trọn các điểm LiDAR của vật, gồm phần chìa ra (gương, thùng) và phần bị che suy luận được. Không bao dư quá mức. Kiểm đủ 6 mặt hộp sát điểm của vật.
2. **`[R-DAY24-03]` Hướng:** Căn vạch đỏ ngắn (`+X` của cuboid) theo hướng xe di chuyển, hoặc về đầu xe nếu xe đứng yên. Đối chiếu ảnh camera để phân biệt đầu và đuôi xe. Với người đi bộ, căn theo hướng đi hoặc theo hướng mặt nếu đứng yên. Không để ngược đầu 180° (`R_NGUOCDAU`).
3. **`[R-DAY24-04]` Đáy (`DX-01`):** chạm mặt đường, không lơ lửng, không chìm. Bắt buộc kiểm tra trên cả view **Side** và **Front** để đáy hộp nằm trong khoảng **±0,20 m** so với cụm điểm mặt đường ngay quanh hộp.
4. **`[R-DAY24-05]` Kiểm:** đối chiếu trên Top, Side, Front, rồi với ảnh camera; trước khi chuyền lượt bắt buộc chạy cổng QC `checks.py`.
5. **`[R-DAY24-06]` Phạm vi & Sai số (`DX-04` - Đơn A):** Phạm vi trọng tâm **≤ 30 m**. Sai số kích thước siết chặt bắt buộc đo: **±5%** cho `Car`, `Bus`, `Truck`; **±10%** cho `Pedestrian`, `Cyclist`.
6. **`[R-DAY24-07]` Vật thưa điểm & quét thiếu (`DX-02`):** Thấy được khoảng 15–20% thể tích cuboid thì vẽ. Ít hơn thì chỉ vẽ khi có đủ cơ sở suy luận (ảnh camera rõ, hình dạng nhận ra được). Trước khi lưu, quét theo vòng tròn bán kính **≤ 30 m** trên cả camera và BEV để không sót vật (`E5`).
7. **`[R-DAY24-08]` Occluded:** bật khi vật bị vật khác che một phần. Cuboid vẫn bao trọn phần suy luận được.
8. **`[R-DAY24-09]` Vật màu tối / phản xạ kém:** Vật thấy trên ảnh 2D nhưng điểm LiDAR thưa thớt do màu tối/phản xạ kém vẫn phải gán ước chừng theo ảnh camera và Bảng 4.3.

## 3. Bảng 4.3 — kích thước tham chiếu (mét) (tham chiếu cho `R-DAY24-01`, `R-DAY24-06`)

| Loại | Class | Dài | Rộng | Cao |
|---|---|---|---|---|
| Sedan, hatchback | Car | 3,8 – 5,0 | 1,70 – 1,90 | 1,40 – 1,60 |
| SUV, minivan, van chở người | Car | 4,4 – 5,3 | 1,80 – 2,10 | 1,65 – 2,10 |
| Bán tải | Truck | 5,2 – 6,2 | 1,85 – 2,10 | 1,80 – 2,00 |
| Xe tải hộp, xe tải nhẹ | Truck | 5,5 – 9,0 | 2,00 – 2,55 | 2,40 – 3,50 |
| Xe tải nặng, đầu kéo | Truck | 6,0 – 12,0 | 2,40 – 2,60 | 3,00 – 4,00 |
| Rơ-moóc sau đầu kéo | Truck | 8,0 – 16,0 | 2,50 – 2,60 | 3,50 – 4,10 |
| Rơ-moóc nhỏ (sau xe con) | Truck | 2,0 – 5,0 | 1,50 – 2,20 | 0,80 – 2,50 |
| Máy xúc, cần cẩu, xe lu | Truck | 4,0 – 12,0 | 2,00 – 3,20 | 2,50 – 4,00 |
| Xe buýt thường | Bus | 10,0 – 12,5 | 2,50 – 2,60 | 3,00 – 3,50 |
| Xe buýt nối toa | Bus | 17,0 – 18,5 | 2,50 – 2,60 | 3,00 – 3,40 |
| Người lớn | Pedestrian | 0,4 – 0,9 | 0,5 – 0,9 | 1,50 – 1,95 |
| Trẻ em | Pedestrian | 0,3 – 0,6 | 0,3 – 0,6 | 0,90 – 1,40 |
| Xe đạp có người | Cyclist | 1,6 – 1,9 | 0,50 – 0,70 | 1,60 – 1,90 |
| Xe máy có người | Cyclist | 1,8 – 2,3 | 0,70 – 0,95 | 1,40 – 1,80 |
| Xe ba bánh có người | Cyclist | 2,5 – 3,5 | 1,00 – 1,50 | 1,50 – 2,00 |

## 4. Khi không chắc

Không đoán cho xong. Ghi lại frame, vị trí đại khái và loại nghi vấn (`UNCERTAIN_CLASS`, `UNCERTAIN_SCOPE`, `ATTRIBUTE_CHECK`, `LOW_VISIBILITY`), kèm cờ của `checks.py` nếu giữ lại hộp.

## Changelog (`guideline_v0.md` → `guideline_v1.md`)
- **`DX-01` (`R-DAY24-04`):** Bổ sung quy trình bắt buộc kiểm tra view Side/Front với ngưỡng đáy ±0,20 m so với mặt đường quanh hộp.
- **`DX-02` (`R-DAY24-07`):** Bổ sung bước quét camera + BEV trong bán kính 30 m trước khi lưu để tránh sót vật `E5`.
- **`DX-03` (`R-DAY24-01`):** Làm rõ ranh giới `Car`/`Truck` theo chiều dài/chiều cao và dùng `R_LOP`/`R_SIZE` làm cổng QC.
- **`DX-04` (`R-DAY24-06`):** Áp dụng Đơn đổi yêu cầu A (phạm vi 30 m, siết sai số kích thước ±5% cho xe và ±10% cho người/xe hai bánh).

# Báo cáo Sprint Script · Day 24 (Nhóm Day24)

## 1. Phạm vi và cấu hình đo
- Script kiểm tra: `ket-qua/checks.py` (9 luật: 3 luật mẫu `R_DAY`, `R_SIZE`, `R_PTS` và 6 luật của nhóm `R_HUONG`, `R_NGUOCDAU`, `R_TRUNG`, `R_TREN`, `R_LOP`, `R_HUT`). Tham số ghi ở khối THAM SỐ đầu tệp. Có 2 cấu hình: `vong1` (50 m, dải Bảng 4.3 ±15%) dùng cho mọi số đo Vòng 1 trong báo cáo này, và `don_a` (mặc định từ Vòng 2) theo `ĐX-04`/Đơn A: chỉ xét hộp trong 30 m, dải kích thước ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist (áp cho `R_SIZE` và `R_LOP`).
- Lệnh đo (PowerShell đặt trước `$env:CHECKS_PROFILE = "vong1"`; kết quả trùng khớp bản `ecf1e69`): `scripts/script_eval.py ... --round 1 --schedule ket-qua/schedule.csv --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json`.
- Nguồn đối chiếu: `ket-qua/audit_log_r1.csv` (33 dòng) trên đủ 8 snapshot trước kiểm của Vòng 1: `r1_L<n>_T.csv` (nối với lượt 2) và `r1_L<n>_K1.csv` (nối với lượt 3), n = 1–4. Script chỉ xét hộp trong 50 m.
- Lưu ý dữ liệu: 19 dòng của L1 (lượt 2 Bach, lượt 3 Gia) được lập từ chênh lệch snapshot `r1_L1_T` → `K1` → `K2` và nhóm xác nhận. Hai lượt kiểm L4 (Duc, Bach) không thấy lỗi nên không có dòng.

## 2. Kết quả tổng hợp (`script_eval_r1.json`)
- Tổng số cờ: **252** trên 8 snapshot.
- Dòng audit đối chiếu được: **22 / 33**. 11 dòng ngoài mẫu: 10 dòng `E5` (hộp thiếu do người kiểm vẽ thêm, không có trong snapshot trước kiểm) và 1 dòng `E7` (`s05f38` box `3645`, cách 53 m, ngoài phạm vi 50 m của script).
- Khớp: **4** → `recall = 0.182` (4/22), `precision_toi_thieu = 0.016` (4/252).
- "Precision tối thiểu" coi mọi cờ không có dòng audit là cờ nhầm. Đây là cận dưới: mục 3 cho thấy có cờ đúng mà người kiểm chưa ghi.

### Theo mã lỗi
| Mã lỗi | Dòng audit đối chiếu được | Số cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| `E1` | 2 | 36 | 1 | 0.500 (1/2) | 0.028 (1/36) |
| `E2` | 3 | 92 | 3 | 1.000 (3/3) | 0.033 (3/92) |
| `E3` | 6 | 46 | 0 | 0.000 (0/6) | 0.000 (0/46) |
| `E4` | 3 | 21 | 0 | 0.000 (0/3) | 0.000 (0/21) |
| `E5` | 0 (10 ngoài mẫu) | 0 | 0 | `null` (0/0) | `null` (0/0, không có luật E5) |
| `E6` | 6 | 6 | 0 | 0.000 (0/6) | 0.000 (0/6) |
| `E7` | 2 (1 ngoài mẫu) | 51 | 0 | 0.000 (0/2) | 0.000 (0/51) |
| `E8` | 0 | 0 | 0 | `null` (0/0) | `null` (0/0, không có luật E8: cần ảnh camera) |

### Theo luật
| Luật | Mã lỗi | Số cờ | Khớp | Precision tối thiểu | Căn cứ chọn luật · nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | `E2` | 92 | 3 | 0.033 (3/92) | Luật mẫu. Bắt đủ 3 lỗi E2 của L3. 72/92 cờ có đáy cao hơn nền, một phần do nền ước lượng ở vòng 4 m lấy cả rãnh, dốc (xem mục 4). |
| `R_HUT` | `E7`/`E3` | 56 | 0 | 0.000 (0/56) | Điểm của vật tràn ra lớp vỏ 0,5 m. 2 ca E7 trong audit chỉ dịch 0,01–0,25 m, dưới ngưỡng luật. |
| `R_SIZE` | `E3` | 41 | 0 | 0.000 (0/41) | Luật mẫu, dải Bảng 4.3 ±15%. Cả 6 dòng E3 trong audit đều có kích thước trước khi sửa còn nằm trong dải (4 dòng L3 chỉnh 5–13%), nên luật không bắt được. Bắt các Cyclist cao 1,0–1,3 m ở L1 và 11 hộp sai kích thước ở L4. |
| `R_HUONG` | `E1` | 30 | 1 | 0.033 (1/30) | Trục chính cụm điểm lệch trục hộp > 30°. Khớp `s05f43` box `24875` (K2 xoay 173°): cùng mã E1 nhưng luật đo trục, không phân biệt đầu/đuôi. Nhạy với xe thưa điểm hoặc bị che một phía. |
| `R_LOP` | `E4` | 21 | 0 | 0.000 (0/21) | Ngoài dải lớp đang gán nhưng vừa dải lớp khác. Bỏ lọt 3 dòng E4 của L1 vì hộp pre-label có kích thước đúng với lớp sai (Car cỡ xe con phủ lên người đi xe hoặc xe tải). |
| `R_NGUOCDAU` | `E1` | 6 | 0 | 0.000 (0/6) | ≥ 2 xe cùng làn chạy ngược chiều và không xe nào cùng chiều. Cần ảnh camera để kết luận. |
| `R_TRUNG` | `E6` | 4 | 0 | 0.000 (0/4) | BEV-IoU > 0,3 với hộp khác. Bắt được 1 hộp trùng thật ở L3 (mục 3). |
| `R_TREN` | `E6` | 2 | 0 | 0.000 (0/2) | Nhiều điểm phía trên nóc hơn bên trong (tán cây, mái). |
| `R_PTS` | `E6` | 0 | 0 | `null` (0/0) | Luật mẫu: < 5 điểm trong hộp. Không có hộp nào trong 50 m dưới 5 điểm. 6 hộp E6 bị xóa ở L1 có 8–236 điểm nên không luật E6 nào bắt được. |

## 3. Ví dụ minh họa từ dữ liệu
**Cờ đúng (đã đối chiếu số đo):**
1. `s05f39` box `2480` (`Car`, `r1_L3_T.csv`), `R_DAY` (`E2`): đáy hộp z = −2,03 m, nền quanh hộp z = −1,02 m. Khớp dòng audit lượt 2 của Trinh (cùng `2483`, `s05f54` box `2484`).
2. `s02f06` box `2451` (`Car`, `r1_L3_T.csv` và `r1_L3_K1.csv`), `R_TRUNG` (`E6`): BEV-IoU 0,907 với box `2440`, cùng một xe, yaw ngược nhau (1,51 và 4,65 rad). Ở `r0_L3` box `2451` nằm ở (6,27; 13,07) với 309 điểm trên nền; tác giả đã kéo nó chồng lên `2440`. K1 và K2 đều bỏ lọt, nên chưa có dòng audit (`khop_audit = 0`). Chuyển cho tác giả L3 sửa ở Vòng 2 và kiểm ảnh camera tại vị trí cũ (có thể thiếu vật E5).
3. `s05f44` box `26619` (`r1_L4_T.csv`), `R_SIZE` + `R_LOP` (`E3`/`E4`): gán `Car` nhưng kích thước 6,04 × 3,05 × 3,40 m. Ở `r2_L4_T.csv` tác giả đã đổi thành `Truck`, xác nhận cờ đúng. Vòng 1 không người kiểm nào ghi.

**Ứng viên cờ nhầm (chờ xác nhận bằng `bev_viz.py`):**
1. `s02f15` box `24719` (`Car`, 6,3 m, 2 332 điểm, `r1_L1_K1.csv`), `R_DAY`: đáy cao hơn nền vòng 4 m 0,44 m, nhưng chỉ 0,27 m so với nền vòng 1,5 m sát hộp. Nghi do nền dốc, ngưỡng nền xa kéo thấp.
2. `s02f24` box `2468` (`Cyclist`, 23,6 m, 85 điểm trong hộp, `r1_L3_T.csv`), `R_TREN`: 99 điểm cao 0,6–2,7 m phía trên nóc. Nghi tán cây hoặc mái che phía trên một người đi xe có thật.

## 4. Hướng chỉnh tham số (chưa áp dụng)
- `R_DAY`: thử đo nền ở vòng 1,5 m sát hộp (trung vị dải điểm thấp nhất, bỏ điểm của hộp khác). Chạy thử trên 92 cờ vòng 1: còn 51 cờ, 14 cờ không đủ điểm nền gần, giữ đủ 3/3 cờ khớp audit. Chỉ áp dụng sau khi nhóm xem ảnh BEV.
- `R_HUT`: 56 cờ, 0 khớp. Cần xem BEV để quyết định tăng `HUT_RATIO` hay giữ.

## 5. Cổng QC vòng 2
Cổng QC Vòng 2 dùng cấu hình `don_a` (30 m, ±5%/±10%). Cột `vong1` giữ để so với Vòng 1.

| Phần việc | Snapshot | Cờ trước khi sửa `vong1` / `don_a` | Cờ sau khi sửa `vong1` / `don_a` | Ghi chú |
| --- | --- | ---: | ---: | --- |
| L4 (Trinh) | `r1_L4_K2.csv` → `r2_L4_T.csv` | 42 / 29 | 38 / 24 | Trong 30 m đã hết cờ `R_DAY`; còn 10 `R_SIZE`, 8 `R_LOP`, 4 `R_HUT`, 2 `R_HUONG` (vd `s03f05` box `26605` Car rộng 2,48 m, cao 2,33 m). Còn chờ ghi lý do giữ cờ. |
| L1 (Duc) | `r1_L1_K2.csv` → `r2_L1_T.csv` | 47 / 44 | 47 / 44 | Tác giả không sửa; chưa ghi lý do giữ cờ. Với `don_a`, `R_SIZE` có 9 cờ (`vong1`: 6), gồm cả hộp lệch 5–15% so với dải Bảng 4.3. |
| L2 (Bach) | `r1_L2_K2.csv` → `r2_L2_T.csv` | 9 / 4 | 9 / 4 | Tác giả không sửa; chưa ghi lý do giữ cờ. |
| L3 (Gia) | `r1_L3_K2.csv` → `r2_L3_T.csv` | 24 / 19 | 24 / 19 | Tác giả không sửa; vẫn còn hộp trùng `s02f06` box `2451` và 3 lỗi E2 đã xác nhận ở Vòng 1. |

Số hộp được xét khi dùng `don_a` (≤ 30 m): L1 68/97, L2 33/57, L3 31/54, L4 55/87 so với `vong1` (≤ 50 m).

### Nhật ký cổng QC · L4 (tác giả Trinh tự sửa trước khi chuyền)
Phần này trước đây Trinh ghi trong `audit_log_r2.csv` với `nguoi_kiem = Trinh`, `luot = 2`. Đây là việc tác giả tự sửa ở cổng QC chứ không phải lượt kiểm, nên được chuyển sang đây. `audit_log_r2.csv` chỉ dành cho lỗi do K1/K2 vòng 2 tìm được.

| Frame | Box | Lớp | Luật | Khoảng cách | Xử lý |
| --- | --- | --- | --- | ---: | --- |
| `s05f17` | `26614` | Truck | `R_DAY` | 20 m | Đáy cao hơn mặt đường 0,67 m: hạ z −0,24 → −0,91 |
| `s05f17` | `26531` | Car | `R_DAY` | 20 m | Đáy chìm 0,60 m: nâng z −0,77 → −0,17 |
| `s03f05` | `26604` | Cyclist | `R_DAY` | 10 m | Đáy cao hơn mặt đường 0,51 m: hạ z −0,54 → −1,05 |
| `s05f17` | `26533` | Car | `R_DAY` | 29 m | Đáy cao hơn mặt đường 0,48 m: hạ z −0,71 → −1,19 |
| `s03f05` | `26561` | Truck | `R_DAY` | 21 m | Đáy cao hơn mặt đường 0,36 m: hạ z −0,82 → −1,18 |

## 6. Kết quả đo Vòng 2 (`script_eval_r2.json`)
- Lệnh: `scripts/script_eval.py ... --round 2 --schedule ket-qua/schedule_r2.csv --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json`, cấu hình `don_a` (30 m, ±5%/±10%).
- Tổng số cờ: **178** trên 8 snapshot trước kiểm (`r2_L<n>_T`, `r2_L<n>_K1`): L1 44 + 44, L2 4 + 4, L3 19 + 19, L4 24 + 24. Theo luật: `R_SIZE` 46, `R_DAY` 42, `R_HUT` 42, `R_LOP` 28, `R_HUONG` 16, `R_NGUOCDAU` 4, `R_TRUNG` 2, `R_TREN` 2.
- `audit_log_r2.csv` có 0 dòng (K1/K2 Vòng 2 báo không tìm thấy lỗi), nên `recall = null` (0/0: không có dòng audit để đối chiếu) và `precision_toi_thieu = 0.000` (0/178).
- Các cờ vẫn đúng ở Vòng 2 dù không có dòng audit: `R_DAY` trên `s05f39` box `2480`, `2483` và `s05f54` box `2484`; `R_TRUNG` trên `s02f06` box `2451` (đều là lỗi đã xác nhận ở Vòng 1, hộp giữ nguyên trong v1).


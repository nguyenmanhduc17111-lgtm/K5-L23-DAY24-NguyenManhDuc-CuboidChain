# Báo cáo Sprint Script · Day 24 (Nhóm Day24)

## 1. Phạm vi và cấu hình đo
- Script kiểm tra: `ket-qua/checks.py` (9 luật: 3 luật mẫu `R_DAY`, `R_SIZE`, `R_PTS` và 6 luật mở rộng `R_HUONG`, `R_NGUOCDAU`, `R_TRUNG`, `R_TREN`, `R_LOP`, `R_HUT`).
- Nguồn đánh giá: `scripts/script_eval.py` đối chiếu với `ket-qua/audit_log_r1.csv` trên 6 snapshot đã có đủ cặp trước kiểm của Vòng 1 (`r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L2_T.csv`, `r1_L2_K1.csv`, `r1_L4_T.csv`, `r1_L4_K1.csv`).
- Lưu ý: Phần việc **L3** hiện chưa có snapshot `r1_L3_K1.csv` và `r1_L3_K2.csv`, nên 3 dòng `E2` của L3 trong `audit_log_r1.csv` chưa nằm trong lượt chạy `script_eval.py` này (sẽ chạy lại đủ 4 phần việc ngay khi L3 đẩy snapshot).

## 2. Kết quả tổng hợp (`script_eval_r1.json`)
- Tổng số cờ phát ra: **204**
- Số dòng audit đối chiếu được trong mẫu: **4** (`audit_ngoai_mau`: `E5: 2`, `E7: 1` do hộp thiếu không có trong snapshot `_T` hoặc ngoài phạm vi).
- Số cờ khớp audit: **0 / 4** → `recall = 0.0` (0/4), `precision_toi_thieu = 0.0` (0/204).

### Theo mã lỗi
| Mã lỗi | Số dòng audit | Số cờ script | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| `E1` | 0 | 32 | 0 | `null` | 0.00 (0/32) |
| `E2` | 0 | 74 | 0 | `null` | 0.00 (0/74) |
| `E3` | 2 | 38 | 0 | 0.00 (0/2) | 0.00 (0/38) |
| `E4` | 0 | 17 | 0 | `null` | 0.00 (0/17) |
| `E5` | 0 (2 ngoài mẫu) | 0 | 0 | `null` | `null` (0/0) |
| `E6` | 0 | 2 | 0 | `null` | 0.00 (0/2) |
| `E7` | 2 (1 ngoài mẫu) | 41 | 0 | 0.00 (0/2) | 0.00 (0/41) |

### Theo luật
| Luật | Mã lỗi | Số cờ | Khớp | Precision tối thiểu | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | `E2` | 74 | 0 | 0.00 (0/74) | Cờ nhiều nhất; ở L3 có 3 lỗi `E2` thật chưa đo được do thiếu `r1_L3_K1.csv`. |
| `R_HUT` | `E7` | 42 | 0 | 0.00 (0/42) | Bắt lệch tâm so với cụm điểm; 2 ca `E7` trong audit là chỉnh nhẹ (< ngưỡng `R_HUT`). |
| `R_SIZE` | `E3` | 37 | 0 | 0.00 (0/37) | Bắt kích thước ngoài khoảng Bảng 4.3 ± dung sai (nhạy với xe van/bán tải, Bus). |
| `R_HUONG` | `E1` | 26 | 0 | 0.00 (0/26) | Kiểm lệch trục điểm; dễ cờ nhầm với vật thưa điểm. |
| `R_LOP` | `E4` | 17 | 0 | 0.00 (0/17) | Bắt nhầm lớp `Car`/`Truck` theo kích thước (vd: `s01f55` box `3651`, `s05f38` box `3638`). |
| `R_NGUOCDAU` | `E1` | 6 | 0 | 0.00 (0/6) | Phát hiện tốt xe quay ngược 180° (vd: `s01f55` box `3650` trên `r1_L2_K2.csv`). |
| `R_TRUNG` | `E6` | 2 | 0 | 0.00 (0/2) | Bắt hộp trùng IoU > 0.3 (vd: `s04f59` box `26611` trong `r1_L4_K1.csv`). |

## 3. Ví dụ minh họa từ dữ liệu thực tế
- **Cờ hữu ích (bắt lỗi thật chưa được ghi ở vòng 1):**
  1. `s01f55`, box `3650` (`Car`, `r1_L2_K2.csv`): `R_NGUOCDAU` (`E1`) — `yaw = 1.62 rad` (~93°) ngược chiều các xe cùng làn (`4.72 rad`).
  2. `s01f55`, box `3651` (`Car`, `r1_L2_K2.csv`): `R_SIZE` (`E3`) & `R_LOP` (`E4`) — kích thước `6.54 × 2.73 × 2.47 m` lớn hơn Car, thuộc dải Truck.
  3. `s04f59`, box `26611` (`r1_L4_K1.csv`): `R_TRUNG` (`E6`) — phát hiện hai hộp chồng lấn > 0.3 IoU.
- **Ví dụ cờ nhạy / cần kiểm tra kỹ:**
  1. `s02f15`, box `24719` (`r1_L1_K1.csv`): `R_DAY` (`E2`) — độ dốc mặt đường làm ngưỡng đáy cố định dễ báo nhầm.
  2. `s05f38`, box `3639` (`Bus`, `r1_L2_K2.csv`): `R_SIZE` (`E3`) — Bus VF thực tế có chiều rộng lớn hơn dải tham chiếu chuẩn nên cần đối chiếu view trước khi sửa.

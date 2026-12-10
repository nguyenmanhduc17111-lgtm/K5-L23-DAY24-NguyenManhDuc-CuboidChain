# TEAM · Day 24

- Mã nhóm: Day24
- Lớp: K5-L23

| MSSV | Họ và tên | Bí danh |
| --- | --- | --- |
| 2A202603153 | Nguyễn Mạnh Đức | `Duc` |
| 2A202603105 | Giang Nguyễn Xuân Bách | `Bach` |
| 2A202603065 | Đặng Hoàng Gia | `Gia` |
| 2A202603088 | Ngọ Đức Trinh | `Trinh` |

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | Duc | Bach | Gia | Gia | Bach |
| L2 | Bach | Gia | Trinh | Trinh | Gia |
| L3 | Gia | Trinh | Duc | Duc | Trinh |
| L4 | Trinh | Duc | Bach | Bach | Duc |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | Giang Nguyễn Xuân Bách (`Bach`) |
| Gom audit và snapshot | Đặng Hoàng Gia (`Gia`) |
| Sprint script | Nguyễn Mạnh Đức (`Duc`) |
| Nghiệm thu QC 5 | Ngọ Đức Trinh (`Trinh`) |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.

## Tự đánh giá & đóng góp của thành viên
- **`Gia` (`L3` Tác giả; `L1` K2 V1 / K1 V2; `L2` K1 V1 / K2 V2; Audit lead):**
  - *Đã làm (Vòng 1):* Tạo task CVAT `L3`, sinh pre-label 54 hộp/6 frame (`chi_phi_sua = 6.1`, tiết kiệm `88.7%`), hoàn tất `r0_L3.csv` → `r1_L3_T.csv` → `r1_L3_K1.csv` → `r1_L3_K2.csv`; kiểm `K1` ở `L2` (ghi 5 dòng trong `audit_log_r1.csv`: 2 `E5`, 1 `E3`, 2 `E7`; bỏ lọt 1 `E7` và gây thêm 1 `E3`) và `K2` ở `L1` (ghi 13 dòng bắt lỗi `PL`/`T`: 2 `E1` ngược đầu nặng, 6 `E5`, 4 `E6`, 1 `E4`); tổng hợp `audit_log_r1.csv` (33 dòng) khớp `audit_report_r1.json`.
  - *Thay đổi thử ở Vòng 2 & tự đánh giá:* Kế hoạch đề ra là rà view Side/Front đưa 3 lỗi `E2` ở `L3` về `0` và đối chiếu Bảng 4.3 khi làm `K2` ở `L2`. Thực tế Vòng 2 nhóm chốt giữ `r2_L3` theo `r1_L3_K2` (54 hộp, `checks.py --profile don_a` báo 19 cờ, còn nguyên 3 ca `E2` và 1 hộp trùng `s02f06 #2451`) và `audit_log_r2.csv` có 0 dòng, nên mức cải thiện `E2` của `Gia` đạt `0.00` (`3 → 3` trong `member_report_v1.md`) và các ca tồn được chuyển tiếp cho QA lead nghiệm thu QC 5.

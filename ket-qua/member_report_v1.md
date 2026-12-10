# Báo cáo điểm yếu và cải thiện v1 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (33 dòng) và `audit_log_r2.csv` (0 dòng) · Thống kê từ `audit_report_r1.json` và `audit_report_r2.json` · Số hộp v1 lấy từ `r2_L<n>_K2.csv` · Cờ script từ `script_eval_r2.json` và `checks.py`.

Ở Vòng 2, các lượt K1 và K2 của cả 4 phần việc báo không tìm thấy lỗi nên không ghi dòng nào. Bản v1 của L1, L2, L3 giống hệt bản v0 (`r1_L<n>_K2`). L4 có 24/90 hộp được tác giả sửa ở cổng QC (6 hộp đổi Car → Truck, 5 hộp chỉnh đáy).

## Bảng 1 · Mã lỗi × Tác giả ở Vòng 2 (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v1 | Lỗi / 10 hộp | Vòng 1 (lỗi / 10 hộp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 0.00 | 0.78 (8/102) |
| `Bach` (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 66 | 0.00 | 0.91 (6/66) |
| `Gia` (L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54 | 0.00 | 0.93 (5/54) |
| `Trinh` (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 | 0.00 | 0.00 (0/90) |

Ghi chú: số 0 của Vòng 2 là số dòng audit, không chứng minh bản v1 hết lỗi. `r2_L3_K2` vẫn giữ nguyên 3 hộp đã xác nhận lỗi `E2` ở Vòng 1 (`s05f39` box `2480`, `2483`; `s05f54` box `2484`) và hộp trùng `s02f06` box `2451`; `checks.py` vẫn cờ cả 4 hộp.

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm ở Vòng 2 (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 (Vòng 2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Gia` (K1 ở L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Trinh` (K1 ở L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Duc` (K1 ở L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Bach` (K1 ở L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Ghi chú: K2 vòng 2 không ghi dòng nào, nên bảng này không đo được lỗi K1 bỏ lọt. Các lỗi đã biết ở L3 (Bảng 1) là ví dụ cả K1 (Duc) và K2 (Trinh) cùng bỏ lọt.

## Mức đạt mục tiêu cải thiện (7 điểm theo Rubric)

> Công thức: `Tỷ lệ đạt = clamp((số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1), 0, 1)`. Giữ nguyên, xấu đi hoặc thiếu số liệu tính 0. Điểm nhóm = `7 × trung bình tỷ lệ đạt của 4 thành viên`.
> Quy ước đo số vòng 2: lỗi ghi trong `audit_log_r2.csv` cộng với lỗi đã xác nhận ở Vòng 1 mà hộp vẫn giữ nguyên trong bản Vòng 2.

| Thành viên | Chỉ số & đơn vị (giữ nguyên giữa 2 vòng) | Số vòng 1 | Mục tiêu vòng 2 | Số vòng 2 | Tỷ lệ đạt [0–1] | Kết quả vòng 2 & hành động đã áp dụng |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Duc` | Số cờ `checks.py` (commit `ecf1e69`, tương đương `--profile vong1`) trên bản tác giả L1, hộp trong 50 m | 55 | ≤ 27 | 47 | 0.29 | `r2_L1_T` giữ nguyên bản v0; số cờ giảm 8 nhờ các sửa của K1/K2 Vòng 1, tác giả không sửa thêm ở cổng QC. |
| `Bach` | Lỗi tác giả (`nguon_loi = T`) / 10 hộp ở L2 | 0.91 | ≤ 0.30 | 0.00 (0/66) | 1.00 | Đạt theo định nghĩa: K1/K2 vòng 2 không ghi lỗi tác giả; 6 lỗi vòng 1 đã được K1/K2 sửa trong bản v0. Bản `r2_L2_T` không có thay đổi mới của tác giả. |
| `Gia` | Số lỗi `E2` tác giả ở L3 | 3 | 0 | 3 | 0.00 | 3 hộp lệch đáy 0.7–1.7 m vẫn giữ nguyên trong `r2_L3_T` và `r2_L3_K2`; `R_DAY` vẫn cờ cả 3. |
| `Trinh` | Tỷ lệ lỗi Trinh ghi ở vai K1 được sửa ngay (`da_sua = co`) | 0% (0/3) | 100% | không có số (0/0) | 0.00 | Ở vai K1 L2 vòng 2 không ghi dòng nào nên không có mẫu số; tính 0 theo rubric. Ở vai tác giả L4 đã sửa 24/90 hộp qua cổng QC. |

- **Trung bình tỷ lệ đạt mục tiêu của nhóm:** `(0.29 + 1.00 + 0.00 + 0.00) / 4 = 0.32` → **Điểm cải thiện dự kiến:** `2.25 / 7.00`
- **Ghi chú thay đổi vai & quy tắc giữa 2 vòng:** Vòng 2 giữ nguyên tác giả và frame, đảo chỗ `K1 ↔ K2` theo `schedule_r2.csv`. Trinh đổi từ K1 ở L3 sang K1 ở L2. Vòng 2 áp dụng `guideline_v1.md` (ĐX-01…ĐX-04, gồm Đơn A: phạm vi 30 m, sai số ±5%/±10%) và cổng QC `checks.py` cấu hình `don_a`. Số hộp v1 bằng v0 ở cả 4 phần việc (102, 66, 54, 90).

## Ba kết luận có số liệu
1. Vòng 2 không tạo thay đổi ở L1–L3: 222/222 hộp giữ nguyên so với v0, 0 dòng audit. Chỉ L4 có sửa (24/90 hộp, trong đó 6 hộp đổi lớp Car → Truck).
2. Cổng QC chưa được dùng để sửa: trên 8 snapshot trước kiểm Vòng 2 có 178 cờ (`don_a`); số cờ trước và sau cổng không đổi ở L1 (44), L2 (4), L3 (19); chỉ L4 giảm 29 → 24. Không có dòng audit nên recall Vòng 2 là `null` (0/0).
3. Đề xuất `ĐX-01` (đáy trong ±0,20 m) đã duyệt nhưng chưa tác động tới L3: 3/3 hộp lỗi `E2` vẫn lệch 0,7–1,7 m trong bản v1. Đơn A thu hẹp phạm vi: 187/295 hộp trong 50 m nằm trong 30 m.

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

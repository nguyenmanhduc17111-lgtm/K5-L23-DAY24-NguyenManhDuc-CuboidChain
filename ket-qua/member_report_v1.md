# Báo cáo điểm yếu và cải thiện v1 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (33 dòng) và `audit_log_r2.csv` (<tổng r2> dòng) · Thống kê từ `audit_report_r1.json` và `audit_report_r2.json` · Số hộp v1 lấy từ `r2_L<n>_K2.csv`.

## Bảng 1 · Mã lỗi × Tác giả ở Vòng 2 (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v1 | Lỗi / 10 hộp | Vòng 1 (lỗi / 10 hộp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | | | | | | | | | | | | 0.78 (8/102) |
| `Bach` (L2) | | | | | | | | | | | | 0.91 (6/66) |
| `Gia` (L3) | | | | | | | | | | | | 0.93 (5/54) |
| `Trinh` (L4) | | | | | | | | | | | | 0.00 (0/90) |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm ở Vòng 2 (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 (Vòng 2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Gia` (K1 ở L1) | | | | | | | | | | |
| `Trinh` (K1 ở L2) | | | | | | | | | | |
| `Duc` (K1 ở L3) | | | | | | | | | | |
| `Bach` (K1 ở L4) | | | | | | | | | | |

## Mức đạt mục tiêu cải thiện (7 điểm theo Rubric)

> Công thức: `Tỷ lệ đạt = clamp((số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1), 0, 1)`. Giữ nguyên, xấu đi hoặc thiếu số liệu tính 0. Điểm nhóm = `7 × trung bình tỷ lệ đạt của 4 thành viên`.

| Thành viên | Chỉ số & đơn vị (giữ nguyên giữa 2 vòng) | Số vòng 1 | Mục tiêu vòng 2 | Số vòng 2 | Tỷ lệ đạt [0–1] | Kết quả vòng 2 & hành động đã áp dụng |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Duc` | Số cờ `checks.py` (commit `ecf1e69`, tương đương `--profile vong1`) trên bản tác giả L1, hộp trong 50 m | 55 | ≤ 27 | | | |
| `Bach` | Lỗi tác giả (`nguon_loi = T`) / 10 hộp ở L2 | 0.91 | ≤ 0.30 | | | |
| `Gia` | Số lỗi `E2` tác giả ở L3 | 3 | 0 | | | |
| `Trinh` | Tỷ lệ lỗi Trinh ghi ở vai K1 được sửa ngay (`da_sua = co`) | 0% (0/3) | 100% | | | |

- **Trung bình tỷ lệ đạt mục tiêu của nhóm:** `<…>` → **Điểm cải thiện dự kiến:** `<…> / 7.00`
- **Ghi chú thay đổi vai & quy tắc giữa 2 vòng:** Vòng 2 giữ nguyên tác giả và frame, đảo chỗ `K1 ↔ K2` theo `schedule_r2.csv`. Trinh đổi từ K1 ở L3 sang K1 ở L2. Vòng 2 áp dụng `guideline_v1.md` (ĐX-01…ĐX-04, gồm Đơn A: phạm vi 30 m, sai số ±5%/±10%) và cổng QC `checks.py`. Số hộp mỗi phần việc ở v1 có thể khác v0; ghi số hộp v1 vào Bảng 1.

## Ba kết luận có số liệu
1. <Kết luận 1 về thay đổi tổng lỗi / 10 hộp giữa Vòng 1 và Vòng 2 kèm tử số, mẫu số>
2. <Kết luận 2 về hiệu quả cổng QC (`co_bi_script_co`) và số lỗi K1 bỏ lọt / gây thêm>
3. <Kết luận 3 về tác động của đề xuất đổi quy tắc đã duyệt và đơn đổi yêu cầu tới kết quả Vòng 2>

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

# Báo cáo điểm yếu và cải thiện v1 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (<tổng r1> dòng) và `audit_log_r2.csv` (<tổng r2> dòng) · Thống kê từ `audit_report_r1.json` & `audit_report_r2.json`

## Bảng 1 · Mã lỗi × Tác giả ở Vòng 2 (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v1 | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Bach` (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Gia` (L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Trinh` (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm ở Vòng 2 (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 (Vòng 2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Gia` (K1 ở L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Trinh` (K1 ở L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Duc` (K1 ở L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Bach` (K1 ở L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Mức đạt mục tiêu cải thiện (7 điểm theo Rubric)

> Công thức: `Tỷ lệ đạt = clamp((số vòng 2 - số vòng 1) / (mục tiêu - số vòng 1), 0, 1)`. Điểm nhóm = `7 × trung bình tỷ lệ đạt của 4 thành viên`.

| Thành viên | Chỉ số & đơn vị (giữ nguyên giữa 2 vòng) | Số vòng 1 | Mục tiêu vòng 2 | Số vòng 2 | Tỷ lệ đạt [0–1] | Kết quả vòng 2 & hành động đã áp dụng |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Duc` | <Cùng định nghĩa/đơn vị v0> | 0.00 | 0.00 | 0.00 | 0.00 | <Tóm tắt có số> |
| `Bach` | <Cùng định nghĩa/đơn vị v0> | 0.00 | 0.00 | 0.00 | 0.00 | <Tóm tắt có số> |
| `Gia` | <Cùng định nghĩa/đơn vị v0> | 0.00 | 0.00 | 0.00 | 0.00 | <Tóm tắt có số> |
| `Trinh` | <Cùng định nghĩa/đơn vị v0> | 0.00 | 0.00 | 0.00 | 0.00 | <Tóm tắt có số> |

- **Trung bình tỷ lệ đạt mục tiêu của nhóm:** `0.00` → **Điểm cải thiện dự kiến:** `0.00 / 7.00`
- **Ghi chú thay đổi vai & quy tắc giữa 2 vòng:** Vòng 2 giữ nguyên tác giả & frame, đảo chỗ `K1 ↔ K2` theo `schedule_r2.csv`; áp dụng `guideline_v1.md` và cổng QC `checks.py`.

## Ba kết luận có số liệu
1. <Kết luận 1 về thay đổi tổng lỗi / 10 hộp giữa Vòng 1 và Vòng 2 kèm tử số, mẫu số>
2. <Kết luận 2 về hiệu quả cổng QC (`co_bi_script_co`) và số lỗi K1 bỏ lọt / gây thêm>
3. <Kết luận 3 về tác động của đề xuất đổi quy tắc đã duyệt và đơn đổi yêu cầu tới kết quả Vòng 2>

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

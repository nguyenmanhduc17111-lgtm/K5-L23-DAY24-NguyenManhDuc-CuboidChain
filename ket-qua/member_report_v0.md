# Báo cáo điểm yếu v0 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (10 dòng: 7 dòng trên L2, 3 dòng trên L3) · Thống kê từ `audit_report_r1.json` và các snapshot v0 (`r1_L1_K2.csv`, `r1_L2_K2.csv`, `r1_L3_T.csv`, `r1_L4_K2.csv`).

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v0 | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 102 | 0.00 |
| `Bach` (L2) | 0 | 0 | 1 | 0 | 2 | 0 | 3 | 0 | 6 | 66 | 0.91 |
| `Gia` (L3) | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 54* | 0.56 |
| `Trinh` (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 | 0.00 |

\* *Ghi chú: L3 mới có `r1_L3_T.csv` (54 hộp) khi lập báo cáo, chưa có `r1_L3_K1.csv`/`r1_L3_K2.csv`.*

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Bach` (K1 ở L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Gia` (K1 ở L2) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| `Trinh` (K1 ở L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Duc` (K1 ở L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Mỗi người một điểm yếu, một hành động (chốt trước Vòng 2)

> Lưu ý: Chốt 1 chỉ số và 1 mục tiêu **khác số vòng 1**, giữ cùng định nghĩa, đơn vị và cơ sở so sánh cho Vòng 2.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra & mục tiêu vòng 2 |
| --- | --- | --- | --- |
| `Duc` | Nhật ký kiểm L4 (`luot=2`) chưa ghi dòng lỗi nào (0 lỗi/90 hộp) và `checks.py` còn báo nhiều cờ trên L1 | Chạy `checks.py` làm cổng QC trước khi chuyền L1 và ghi đủ bằng chứng cho từng cờ giữ lại | Số cờ QC còn tồn sau `r2_L1_T`: giảm ≥ 50% (từ mức v0 xuống còn tối đa 50% số cờ chưa giải trình) |
| `Bach` | Mắc 6 lỗi / 66 hộp (`0.91` lỗi/10 hộp) ở L2, gồm 2 ca `E5` thiếu vật và 3 ca `E7` lệch tâm | Quét camera + BEV theo vòng tròn bán kính 30 m trước khi lưu, chạy `checks.py` xử lý hết cờ `E1/E3/E4/E7` | Lỗi tác giả / 10 hộp ở L2: `0.91 → ≤ 0.30` |
| `Gia` | Mắc 3 lỗi `E2` (sai đáy z 0.7–1.7 m) ở L3 (`0.56` lỗi/10 hộp); ở vai K1 L2 bỏ lọt 1 `E7` và gây thêm 1 `E3` | Kiểm tra view Side/Front chỉnh đáy chạm mặt đường mọi hộp ở L3; khi làm K2 ở L2 đối chiếu kích thước Bảng 4.3 trước khi nới hộp | Lỗi `E2` tác giả ở L3: `3 → 0` (và tổng lỗi / 10 hộp: `0.56 → 0.00`) |
| `Trinh` | Chưa ghi nhật ký lỗi nào khi kiểm L3 (3 dòng `E2` ghi `da_sua=khong` chưa cập nhật bản sửa) | Khi làm K1 L2 ở Vòng 2, kiểm kỹ kích thước ±5%/±10% theo Đơn A và cập nhật đầy đủ `da_sua=co` + `co_bi_script_co` | Tỷ lệ lỗi `da_sua=co` có ghi đủ bằng chứng + cờ script: `100%` (tăng từ 0 dòng L4 vòng 1 lên ≥ 3 ca rà soát có bằng chứng) |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi | Số lần | Quy tắc gây ra (`guideline_v0.md`) | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| `E2` | 3 | Mục 2.3 (Đáy chạm mặt đường) | `ĐX-01` |
| `E5` | 2 | Mục 2.6 & 2.8 (Vật thưa điểm / phạm vi) | `ĐX-02` |
| `E3`/`E4` | 1 (+ cờ script) | Mục 1 & Mục 3 (Phân biệt Car/Truck, Bus VF) | `ĐX-03` |
| Đơn A | — | Mục 2.5 (Siết phạm vi 30 m & sai số ±5%/±10%) | `ĐX-04` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

# Báo cáo điểm yếu v0 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (33 dòng: L1 19, L2 7, L3 7; 33 lỗi tìm thấy sau lượt 3) · Thống kê từ `audit_report_r1.json` · Số hộp v0 lấy từ `r1_L<n>_K2.csv`.

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v0 | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 | 102 | 0.78 |
| `Bach` (L2) | 0 | 0 | 1 | 0 | 2 | 0 | 3 | 0 | 6 | 66 | 0.91 |
| `Gia` (L3) | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 5 | 54 | 0.93 |
| `Trinh` (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 | 0.00 |

Ghi chú:
- Lỗi pre-label tác giả chưa sửa (`nguon_loi = PL`) không tính vào bảng trên: L1 có 11 lỗi (E6 6, E4 3, E1 ngược đầu 2), L3 có 2 lỗi (E3).
- L4 có 0 dòng audit vì cả K1 và K2 không ghi lỗi. Tuy vậy, `checks.py` báo 11 cờ `R_SIZE` trên `r1_L4_T`, và ở Vòng 2 tác giả đã đổi lớp 6 hộp. Con số 0.00 vì thế phản ánh việc kiểm, không chứng minh L4 không có lỗi.

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Bach` (K1 ở L1) | 2 | 0 | 0 | 1 | 6 | 4 | 0 | 0 | 13 | 0 |
| `Gia` (K1 ở L2) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| `Trinh` (K1 ở L3) | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| `Duc` (K1 ở L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Ghi chú: 13 lỗi bỏ lọt ở L1 gồm 6 E5 cách 34–46 m, 4 hộp pre-label thừa (E6) và 2 xe ngược đầu (E1, mức nặng) ở `s05f43`.

## Mỗi người một điểm yếu, một hành động (chốt trước Vòng 2)

> Lưu ý: Chốt 1 chỉ số và 1 mục tiêu **khác số vòng 1**, giữ cùng định nghĩa, đơn vị và cơ sở so sánh cho Vòng 2.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra & mục tiêu vòng 2 |
| --- | --- | --- | --- |
| `Duc` | Tác giả L1 mắc 8 lỗi E5 trên 102 hộp (0.78 lỗi/10 hộp), 6/8 ca ở 34–46 m. `checks.py` báo 55 cờ trên `r1_L1_T`. Ở vai K1 L4 không ghi dòng nào dù `R_SIZE` báo 11 hộp. | Chạy `checks.py` làm cổng QC trước khi chuyền L1 và ghi xử lý cho từng cờ. Quét BEV vòng 30–50 m trước khi lưu. | Số cờ `checks.py` trên bản tác giả L1, cùng phiên bản `checks.py` (commit `ecf1e69`): `55` (`r1_L1_T`) → `≤ 27` (`r2_L1_T`) |
| `Bach` | Mắc 6 lỗi / 66 hộp (`0.91` lỗi/10 hộp) ở L2, gồm 2 ca `E5` thiếu vật và 3 ca `E7` lệch tâm. Ở vai K1 L1 bỏ lọt 13 lỗi. | Quét camera + BEV theo vòng tròn bán kính 30 m trước khi lưu, chạy `checks.py` xử lý hết cờ `E1/E3/E4/E7`. | Lỗi tác giả / 10 hộp ở L2: `0.91 → ≤ 0.30` |
| `Gia` | Mắc 5 lỗi ở L3 (3 lỗi `E2` sai đáy 0.7–1.7 m, 2 lỗi `E3`), tức `0.93` lỗi/10 hộp. Ở vai K1 L2 bỏ lọt 1 `E7` và gây thêm 1 `E3`. | Kiểm tra view Side/Front chỉnh đáy chạm mặt đường mọi hộp ở L3. Khi làm K2 ở L2, đối chiếu kích thước Bảng 4.3 trước khi nới hộp. | Lỗi `E2` tác giả ở L3: `3 → 0` |
| `Trinh` | Ở vai K1 L3 ghi 3 lỗi `E2` nhưng 0/3 được sửa (`da_sua = khong`) và bỏ lọt 4 lỗi `E3` mà K2 bắt được. | Khi làm K1 L2 ở Vòng 2, sửa ngay lỗi tìm được, kiểm kích thước ±5%/±10% theo Đơn A, ghi `co_bi_script_co`. | Tỷ lệ lỗi Trinh ghi ở vai K1 được sửa ngay (`da_sua = co`): `0% (0/3)` → `100%` |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi | Số lần | Quy tắc gây ra (`guideline_v0.md`) | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| `E5` | 10 (L1 8, L2 2) | `R-DAY24-07` (vật thưa điểm, phạm vi quét) | `ĐX-02` |
| `E3`/`E4` | 9 (E3 6, E4 3) | `R-DAY24-01` (ranh giới Car/Truck, Bảng 4.3) | `ĐX-03` |
| `E2` | 3 | `R-DAY24-04` (đáy chạm mặt đường) | `ĐX-01` |
| `E6`/`E1` từ pre-label | 8 (E6 6, E1 2) | Không gửi đề xuất: quy tắc đủ rõ, lỗi do tác giả và K1 giữ nguyên hộp pre-label sai. Hành động: rà từng hộp pre-label khi qua cổng QC | — |
| Đơn A | — | `R-DAY24-06` (phạm vi 30 m và sai số ±5%/±10%) | `ĐX-04` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

# Báo cáo điểm yếu v0 · Nhóm Day24

Nguồn: `audit_log_r1.csv` (<tổng số> dòng, <số> lỗi tìm thấy sau lượt 3) · Thống kê từ `audit_report_r1.json`

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`)

| Tác giả (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp v0 | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Duc` (L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Bach` (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Gia` (L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| `Trinh` (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (`luot = 3`, `nguon_loi` ∈ `{T, PL}`)

| Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Bach` (K1 ở L1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Gia` (K1 ở L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Trinh` (K1 ở L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Duc` (K1 ở L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Mỗi người một điểm yếu, một hành động (chốt trước Vòng 2)

> Lưu ý: Chốt 1 chỉ số và 1 mục tiêu **khác số vòng 1**, giữ cùng định nghĩa, đơn vị và cơ sở so sánh cho Vòng 2.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra & mục tiêu vòng 2 |
| --- | --- | --- | --- |
| `Duc` | <Điền số liệu từ Bảng 1/2> | <Hành động thao tác cụ thể> | <Đơn vị, số vòng 1 → mục tiêu vòng 2> |
| `Bach` | <Điền số liệu từ Bảng 1/2> | <Hành động thao tác cụ thể> | <Đơn vị, số vòng 1 → mục tiêu vòng 2> |
| `Gia` | <Điền số liệu từ Bảng 1/2> | <Hành động thao tác cụ thể> | <Đơn vị, số vòng 1 → mục tiêu vòng 2> |
| `Trinh` | <Điền số liệu từ Bảng 1/2> | <Hành động thao tác cụ thể> | <Đơn vị, số vòng 1 → mục tiêu vòng 2> |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi | Số lần | Quy tắc gây ra (`guideline_v0.md`) | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| <E?> | 0 | <Rule ID> | ĐX-01 |
| <E?> | 0 | <Rule ID> | ĐX-02 |
| <E?> | 0 | <Rule ID> | ĐX-03 |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.

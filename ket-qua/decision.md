# Quyết định QC 5 · Nhóm Day24

## Phạm vi lô
- Lô: toàn bộ 4 phần việc L1–L4 (24 frame), bản nhãn v1 = `r2_L1_K2.csv` … `r2_L4_K2.csv`, khóa ở commit `9a6b3cc`.
- Guideline áp dụng: `guideline_v1.md` (ĐX-01…ĐX-04, gồm Đơn A). Lịch: `schedule_r2.csv`.
- Mẫu cuboid: `qc5.csv`, 60 hộp duy nhất trong 50 m, bốc bằng `qc5_sample.py` với seed `20261210`. Phân bố: L1 17, L2 16, L3 12, L4 15. Có 3 Truck và 21 hộp ở dải 30–50 m.
- Mẫu quét frame: `qc5-frames.csv`, mỗi phần việc 1 frame thưa hộp nhất: `s03f34`, `s03f25`, `s05f54`, `s01f32`.

## Kết quả đến thời điểm lập phiếu

| Mục | Số |
| --- | ---: |
| Hộp đã kiểm / hạn ngạch | 3 / 60 |
| Hộp ở frame khó do Coach chỉ định | 0 / 6 (chưa có danh sách frame khó) |
| Lỗi nặng trong mẫu | 0 |
| Lỗi chính đã xác minh | 3 (`s02f06` box `2451` E6; `s05f39` box `2480`, `2483` E2) |
| Frame đã quét / đã chốt | 0 / 4 |
| E5 nặng đã xác minh ở lượt quét | 0 |

Ba lỗi chính được xác minh từ bằng chứng có sẵn: hai lỗi E2 đã ghi trong `audit_log_r1.csv` (lượt 2, kèm số đo mặt đường) và hộp giữ nguyên trong v1; hộp trùng `2451` có BEV-IoU 0,907 với box `2440`. 57 hộp còn lại chưa được mở trong CVAT. `checks.py` gắn cờ 17 hộp trong số đó (danh sách hỗ trợ có số đo cho từng hộp).

## Áp luật theo thứ tự (mục 8.5)
1. Lỗi nặng trong mẫu hoặc E5 nặng đã xác minh: **chưa có** → đi tiếp.
2. Số liệu mâu thuẫn, dòng ngoài phạm vi, thiếu thông tin bắt buộc: không có mâu thuẫn → đi tiếp.
3. Còn thiếu hạn ngạch mẫu cuboid: **có** (mới kiểm 3/60, chưa có 6 hộp frame khó) → **Hold**.

## Quyết định: **Hold**

Căn cứ: chưa đủ hạn ngạch mẫu và chưa quét frame. Lưu ý rủi ro: 3 lỗi chính đã xác minh bằng đúng ngưỡng 3/60 = 5%. Chỉ cần xác minh thêm 1 lỗi chính trong 57 hộp còn lại (17 hộp đang có cờ script) là chuyển sang **Rework**.

Việc cần làm để đóng phiếu:
1. Kiểm 57 hộp còn lại trong CVAT, điền `dung_sai`, `ma_loi`, `muc`, `rule_id` vào `qc5.csv`.
2. Nhận danh sách frame khó từ Coach, bốc thêm ≥ 6 hộp (`qc5_sample.py --hard … --force`, giữ seed).
3. Quét 4 frame trong `qc5-frames.csv`, ghi phát hiện E5 và bằng chứng.
4. Áp lại luật mục 8.5 và cập nhật quyết định.

## Ký
- Người lập: Nguyễn Mạnh Đức (`Duc`, điều phối) · 10/12/2026
- QA lead xác nhận: Ngọ Đức Trinh (`Trinh`) · chờ ký

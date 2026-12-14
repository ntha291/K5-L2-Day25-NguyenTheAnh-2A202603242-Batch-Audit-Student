# Kế hoạch kiểm định · Nhóm 36 (Lớp L2B)

Dữ liệu đầu vào từ `python check_setup.py --data data --counts` (chưa mở box 3D):
- `lo1` (6 frame): `142 Car, 69 Cyclist, 9 Pedestrian`
- `lo2` (6 frame): `82 Car, 34 Cyclist, 14 Pedestrian, 11 Truck, 4 Bus`
- `lo3` (6 frame): `138 Car, 38 Cyclist, 7 Pedestrian`
- `lo4` (6 frame): `135 Car, 30 Cyclist, 5 Pedestrian`
- `lo5` (6 frame): `123 Car, 49 Cyclist, 10 Pedestrian`
- `lo6` (6 frame): `128 Car, 59 Cyclist, 5 Pedestrian`

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — Lệch độ cao cả lô):** Có lô bị dịch cao độ `z` hệ thống do sai cao độ cảm biến hoặc quy trình tiền xử lý. **Bác bỏ nếu** mọi class có `n ≥ 10` đều có `|median(z - h/2) - REF_BASE| ≤ 0,25 m` và trung vị `(base - ground_z)` nằm trong `±0,30 m`.
- **H2 (`L-SIZE` — Co/giãn kích thước cả class):** Có lô bị co nhỏ hoặc phóng đại kích thước đồng loạt trên một class. **Bác bỏ nếu** tỷ lệ box nằm trong khoảng Bảng 4.3 của mọi class có `n ≥ 10` đều đạt `≥ 50%`.
- **H3 (`L-YAW` — Lệch/ngược hướng hàng loạt):** Có lô bị xoay trục yaw hoặc đảo đầu–đuôi theo hệ trục khi nạp pre-label. **Bác bỏ nếu** `swapped_better_ratio ≤ 0,40` trên xe cơ giới, tỷ lệ `Cyclist` ngược hướng `> 135°` so với `Car` gần nhất trong `8 m` `≤ 0,40` (khi `n_pairs ≥ 5`), và mở ảnh camera xác nhận không lặp lỗi `E1`.
- **H4 (`L-XY` — Lệch tọa độ mặt bằng):** Có lô bị dịch ngang `(x, y)` làm tâm box trượt khỏi cụm điểm LiDAR. **Bác bỏ nếu** phép tịnh tiến thử `(dx, dy)` không làm tăng `> 15%` tổng điểm LiDAR bên trong box và tỷ lệ box thưa `< 5` điểm (`sparse_box_ratio`) `≤ 0,50`.

## 2. Thống kê sẽ tính (script `src/batch_checks.py`)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (`z − h/2`) (`batch_rule_base`) | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | Đáy tham chiếu `REF_BASE` trong README | Lệch `> 0,25 m` (`L-Z`) |
| Tỷ lệ box trong Bảng 4.3 (`batch_rule_size`) | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | Khoảng `(l, w, h)` Bảng 4.3 | `< 0,50` (`L-SIZE`) |
| Đổi cạnh `l ↔ w` tăng `> 3` điểm (`batch_rule_yaw`) | Car, Truck, Bus (`n ≥ 5`) | Cụm điểm LiDAR trong box | `swapped_better_ratio > 0,40` (`L-YAW`) |
| Tỷ lệ Cyclist lệch yaw `> 135°` (`batch_rule_yaw`) | Cyclist vs Car gần nhất `≤ 8 m` (`n_pairs ≥ 5`) | Hướng `Car` lân cận + camera | `cyclist_reverse_ratio > 0,40` (`L-YAW`) |
| Tỷ lệ box thưa `< 5` điểm (`batch_rule_xy`) | Toàn bộ box trong lô (`n ≥ 5`) | Đám mây điểm LiDAR frame | `sparse_box_ratio > 0,50` (`L-XY`) |
| Độ lệch đáy với mặt đất cục bộ (`rule_base`) | Từng box (`ground_z` 0–4 m quanh box) | Mặt đất quanh box | `|base - ground_z| > 0,30 m` (`E2`) |
| Kích thước ngoài `±15%` Bảng 4.3 & điểm `< 5` (`rule_size`, `rule_points`) | Từng box | Bảng 4.3 và LiDAR | Ngoài `±15%` (`E3`), `< 5` điểm (`E6`) |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 0 | 6 |
| lo2 | 0 | 4 | 2 | 0 | 6 |
| lo3 | 0 | 5 | 2 | 1 | 8 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 4 | 2 | 2 | 8 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

*(T1 dùng frame Day 24 `s04f00`, không thuộc 6 lô hôm nay nên `T1 đã mở = 0`.)*

Cách rút box: **Mở tối đa 3 box bị `flags.csv` cảnh báo nặng nhất trên mỗi class nghi ngờ lỗi cả lô + 1–2 box kiểm định ngẫu nhiên hoặc xác minh ở Vòng 3 (khác tập box đã mở ở Vòng 2).**

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa **3 box** đại diện, xem đồng thời point cloud, góc nhìn bên và ảnh camera 2D để xác nhận nguyên nhân trước khi áp phép sửa cho cả batch.
- Coi batch không có lỗi hàng loạt (`L-NONE`) khi không có chỉ số cấp lô nào vượt ngưỡng trên class có `n ≥ 10`, hoặc khi mở xác minh trực tiếp các box bị cờ chỉ là lỗi lẻ cục bộ / vật thể ở lề cao / bụi cây; vẫn mở tối thiểu **2 box** ngẫu nhiên để xác minh.
- Kết luận là lỗi hàng loạt (`L-*`) khi chỉ số script lệch rõ so với chuẩn VF/Bảng 4.3 và các lô còn lại trên class đủ mẫu (`n ≥ 10`) **và** có ít nhất **2–3 box mở trên CVAT** xác nhận lặp cùng một lỗi hình học.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- `thay đổi 15:08 (14/12)`: Bổ sung và hoàn thiện kế hoạch muộn hơn hạn 15:00 hôm lab để chuẩn hóa cấu trúc `audit_plan.md` cho checkpoint `plan`/`lock`.
- `thay đổi 15:10 (14/12)`: Điều chỉnh ngân sách thực tế từ phân bổ dự kiến sang mức đã dùng **`29/40`** (`lo1`: 5, `lo2`: 6, `lo3`: 7, `lo4`: 4, `lo5`: 3, `lo6`: 4), giữ dự phòng **11 lượt** vì nhóm đã kết hợp thêm thống kê dịch tâm LiDAR (`pt-box`) và đối chiếu 50 m trước khi mở box.

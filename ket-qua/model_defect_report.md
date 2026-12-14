# Báo cáo lỗi model · Nhóm 36

## 1. Tóm tắt

- Qua chạy script đo cả 6 lô (`batch_report.json`, `flags.csv`, `batch_report_sau_sua.json`) kết hợp mở box kiểm định trên CVAT (`audit_log.csv`: chọn lọc **`26/40`** lượt `opened=Y` trên `lo1`, `lo2`, `lo3`, `lo4`, `lo6`, còn dư `14` lượt cho `lo5` và xác minh bổ sung), nhóm đã hoàn tất bản sửa cho **5/6 lô (`lo1`, `lo2`, `lo3`, `lo4`, `lo6`)** và tổng hợp 6 nhóm lỗi trọng tâm của PointPillars:
  1. **Lơ lửng độ cao hệ thống (`L-Z`):** rõ nhất ở `lo6` (cả 3 class cao hơn chuẩn VF `0,51–0,67 m`: Car `-1,23`, Cyclist `-0,89`, Ped `-0,852`; sau sửa `192 → 89` box đã sạch cờ `L-NONE`) và `lo1` (Cyclist `-1,183`, Ped `-1,140`; đã sửa `219 → 94` box).
  2. **Co kích thước hệ thống (`L-SIZE`) & thiếu `< 10` điểm rìa (`E3`):** `lo4` có **`0/135` Car** đạt Bảng 4.3 (sau sửa `170 → 84` box tăng lên `27,4%`, Cyclist đạt `100%`, `median_base_car = -1,744 m`); `lo5` có `Pedestrian` chỉ `20%` (`n=10`); cả `lo3` và `lo4` hụt `< 10` điểm ở 2 gương, mui, đuôi, nóc xe.
  3. **Ngược hướng cuboid (`L-YAW` / `E1`) ở frame có làn ngược chiều:** `lo3` bị cờ `L-YAW` (`7/17` cặp Cyclist–Car lệch `> 135°`, `41,2%`) với 9 box xác nhận trực tiếp (`s03f14`, `s03f45`), sau sửa `183 → 76` box đã **gỡ hoàn toàn cờ `L-YAW`**; lặp tương tự ở `lo4` (`s03f52` ID `72, 81`), `lo6` (`s01f43:p5`) và rải rác ở `lo2`.
  4. **Box ma trên chính xe đang quét quanh `(0, 0)` (`E6`):** lặp trên **3 lô** — `lo3` (7 box / 5 frame), `lo4` (5 box / 5 frame), `lo2` (`s05f28:p26` Truck tại `(-0,01, -0,22)`), tổng **13 box**.
  5. **Box ma từ bụi cây, cụm điểm thưa ở xa & không có trên ảnh 2D (`E6`):** xuất hiện dày ở `lo1` (`219 → 94` box), `lo6` (xóa 123 box), `lo3` (`183 → 76`), `lo4` (`170 → 84`, gồm `s05f09` ID `147` không thấy trên 2D) và lẻ ở `lo2` (`s01f05:p3,p5`).
  6. **Bỏ sót phương tiện lớn/người đi bộ (`E5`) & nhầm class (`E4`):** `lo1` bỏ sót 3 Bus, 1 Truck và nhiều Pedestrian; `lo6` bỏ sót 16 vật thể (gồm 2 Truck); `lo2` bỏ sót 8 vật thể; `lo3` nhầm 2 `Truck→Car` và 4 `Cyclist→Car` box rộng; `lo2` nhầm `Truck→Car` ở `s04f12`, `s05f28`.

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car / Cyclist / Pedestrian (`L-Z`, `E6`) | Nhiều box lơ lửng (`s01f29:p7`, `s01f59`) | Trung vị base Cyc `-1,183`, Ped `-1,140` | Xóa mạnh box ma (`219 → 94` box) | `batch_report.json`, `flags.csv`, `audit_log.csv` dòng 4–7 |
| lo1 | Bus / Truck / Pedestrian (`E5` thiếu box) | 1 Truck (`s01f29`), 5 Ped (`s03f21`) | 1 Bus (`s05f39`) | 2 Bus (`s03f49`, `s04f15`, `> 40 m`) | So sánh `data/lo1/prelabel.json` vs `ket-qua/lo1_fixed.json` |
| lo2 | Truck / Car / Bus / Cyclist (lỗi lẻ `E6`, `E3`, `E4`, `E1`) | 1 box ego (`s05f28:p26`), 2 box bụi cây (`s01f05:p3,p5`), 2 `Truck→Car` | 1 Bus ngắn (`s05f28:p9`, `6,35 → 8,93 m`), vài box lệch yaw | 8 box thêm mới & dọn box lẻ (`145 → 143` box) | `audit_log.csv` dòng 2–3, 9–12; `lo2_fixed.json` |
| lo3 | Car (box xe ego quanh `(0,0)`, `E6`) | 7 box (5/6 frame) | 0 | 0 | `data/lo3/prelabel.json` + `audit_log.csv` dòng 13 |
| lo3 | Car / Cyclist (`L-YAW` / `E1` ngược hướng) | 1 (`s03f45:p2`) | 5 (`s03f14:p5,p17,p21,p25`; `s03f45:p34`) | 3 (`s03f14:p8`; `s03f45:p40,p41`) | `batch_report.json` (`7/17` cặp) + `audit_log.csv` dòng 14–16 |
| lo3 | Car (`E4` nhầm class; `E2`/`E6` lơ lửng & điểm thưa) | 2 `Truck→Car` (`s03f14:p10,p19`) | 4 `Cyclist→Car` + 1 `rule_points` | 1 lơ lửng (`s03f14:p3`) + 3 `rule_points` | `flags.csv` + `audit_log.csv` dòng 17–19 (`183 → 76` box) |
| lo4 | Car (box xe ego `(0,0)`, `L-SIZE`, `E1`, `E6`) | 5 box ego + `L-SIZE` toàn lô (`0/135` Car) | 1 ngược hướng (`s03f52:p21`) + 1 box ma 2D (`s05f09:p1`) | 1 ngược hướng (`s03f52:p12`) + 9 box `rule_points` | `batch_report.json` + `flags.csv` + `audit_log.csv` dòng 20–23 (`170 → 84` box) |
| lo5 | Pedestrian (`L-SIZE`), Car (`E6` `rule_points`) | — | 10 Ped (`20%` trong Bảng 4.3) | 8 box Car `< 5` điểm (`flags.csv`) | `batch_report.json`, `flags.csv` (chưa có `lo5_fixed.json`) |
| lo6 | Car / Cyclist / Pedestrian (`L-Z`, `L-SIZE`, `E6`, `E5`) | Toàn lô lơ lửng (`Car -1,23`, `Cyc -0,89`, `Ped -0,852`) | Xóa 123 box ma, sửa 60 box | Thêm 16 box thiếu (gồm 2 Truck `s05f41`), sau sửa `L-NONE` (`192 → 89`) | `batch_report.json`, `batch_report_sau_sua.json`, `fix_log.csv`, `audit_log.csv` dòng 24–27 |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `model` (và `quy trình` hậu xử lý) | Trung vị đáy Cyclist `-1,183 m`, Pedestrian `-1,140 m` (`L-Z`); lượng lớn box ma phải xóa (`219 → 94` box) đồng thời bỏ sót 3 Bus, 1 Truck và nhiều Pedestrian (`E5`). |
| lo2 | `model` (lỗi lẻ, không có lỗi cả lô `L-NONE`) | `batch_report.json` không có cờ cả lô; chỉ xuất hiện lỗi lẻ của PointPillars như 1 box ego (`s05f28:p26`), 2 box lề đường/bụi cây (`s01f05:p3,p5`), Bus cắt ngắn (`s05f28:p9`) và vài box sai hướng/class (`145 → 143` box). |
| lo3 | `model` (và `quy trình` thiếu lọc vùng ego) | Cờ `L-YAW` (`7/17` cặp) xác nhận trên 9 box `Car`/`Cyclist` ở làn ngược chiều; 7 box ego quanh `(0,0)` trên 5/6 frame; 6 box sai class (`E4`); bụi cây/điểm thưa ở xa (`183 → 76` box, sau sửa gỡ hoàn toàn `L-YAW`). |
| lo4 | `model` / `quy trình` | Toàn bộ `135/135` Car bị co quá khít ngoài Bảng 4.3 (`L-SIZE`, `inside_ratio_car = 0,0` → `0,274` sau sửa); 5 box ego quanh `(0,0)`; ngược hướng `s03f52` ID `72, 81`; box ma không thấy trên ảnh 2D `s05f09` ID `147`; 9 box `rule_points`. |
| lo5 | `model` *(cần xác minh thêm trên CVAT)* | `batch_report.json` báo `L-SIZE` trên mẫu nhỏ `Pedestrian` (`2/10` đạt Bảng 4.3), `Car` đạt `69,1%` và `Cyclist` đạt `93,9%`. |
| lo6 | `cảm biến` / `quy trình` (kèm lỗi `model` `E6`/`E5`) | Toàn bộ 3 class lệch độ cao đồng loạt `+0,51` đến `+0,67 m` (`L-Z`), kèm 123 box ma và 16 box bị bỏ sót; sau sửa thủ công (`192 → 89` box, 85 box trong 50 m) hết sạch cờ (`L-NONE`). |

## 4. So với Day 24

- **Khác biệt lớn nhất so với người gán thủ công ở Day 24:** Người gán không bao giờ tạo **box ma trên chính thân xe ego quanh `(0, 0)`** (13 box trên `lo2`, `lo3`, `lo4`), không nhầm **bụi cây ven đường thành `Car`/`Pedestrian`**, không vẽ **box ma không tồn tại trên ảnh camera 2D** (`lo4:s05f09` ID `147`), và không làm lệch độ cao `L-Z` hay co kích thước `L-SIZE` đồng loạt trên hàng trăm box như `lo1`, `lo4`, `lo6`. Ngoài ra PointPillars còn bỏ sót mạnh các xe cỡ lớn (`Bus`, `Truck`) ở `lo1` và `lo6`.
- **Điểm yếu lặp lại giống Day 24:** Vẫn xuất hiện **ngược hướng đầu–đuôi (`E1`)** trên các frame có làn ngược chiều (`lo3`, `lo4`, `lo2`, `lo6`), **box chưa bao khít `< 10` điểm ở các chi tiết rìa** (2 gương, mui, đuôi, nóc xe), và **nhầm lẫn ranh giới class** giữa `Truck` nhỏ với `Car` cao hoặc `Cyclist` gần lề. *(Nhóm đối chiếu lại số liệu báo cáo Day 24 của nhóm 36 nếu cần dẫn tên 2 điểm yếu cụ thể từ Day 24.)*

## 5. Chưa xem

- **`lo5` chưa có bản sửa và chưa mở box Vòng 2/Vòng 3** (để dành 14 lượt còn lại trong ngân sách `26/40` cho `lo5` và vòng 3 xác minh `lo3`, `lo4`).
- **`ket-qua/lo1_fixed.json` và `ket-qua/lo2_fixed.json` hiện đang ở định dạng JSON thô của CVAT (`{"shapes":[...]}`)**, chưa ở định dạng file lô chuẩn (`{"meta":...,"frames":{...}}`), nên `batch_report_sau_sua.json` chưa phản ánh chỉ số sau sửa của `lo1` và `lo2`; cần chuyển định dạng rồi chạy lại `batch_checks.py --fixed ket-qua` trước khi rút QC và `lock-d25`.
- Ngoài phạm vi 26 lượt `opened=Y` đã chọn lọc trong `audit_log.csv`, các vật bị che khuất hoàn toàn ở xa (`> 50 m`) chưa được kiểm định chi tiết.

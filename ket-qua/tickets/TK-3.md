# TK-3 · Lỗi hình học hệ thống cả lô: lơ lửng độ cao (L-Z ở lo1, lo6) và co kích thước quá khít (L-SIZE ở lo4)

- **Mã:** TK-3
- **Batch:** lo1, lo3, lo4, lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Hai lỗi hình học lặp trên quy mô cả lô: (1) box lơ lửng cao hơn mặt đường ở `lo6` (cả 3 class cao `+0,51` đến `+0,67 m`) và `lo1` (Cyclist `-1,183 m`, Ped `-1,140 m`); (2) box `Car` trên `lo4` bị co quá khít ngoài Bảng 4.3 (**`0/135` Car** đạt chuẩn), đồng thời cả `lo3`, `lo4` nhiều box thiếu `< 10` điểm ở 2 gương, mui, đuôi, nóc và có box lơ lửng (`lo3:s03f14:p3` ID `35`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo6` `L-Z` Car `-1,23`, Cyc `-0,89`, Ped `-0,852`; `lo1` `L-Z` Cyc `-1,183`, Ped `-1,140`; `lo4` `L-SIZE` `inside_ratio_car = 0,0`); `audit_log.csv` dòng 4–5 (`lo1`), dòng 19 (`lo3:s03f14:p3`), dòng 23 (`lo4:s02f06:p1`), dòng 24 (`lo6:s01f43:p3`).
- **Ví dụ:** `lo6:s01f43:p3` (`pp_id=919`, `z=-0,65 → -1,05 m`); `lo1:s01f29:p7` (lệch đáy `0,690 m`); `lo4:s02f06:p1` (`pp_id=588`, `3,09×1,37×1,29 m`, cờ `E2` & `E3`); `lo3:s03f14:p3` (ID `35`, lơ lửng).
- **Tác động:** Làm hỏng đồng loạt hàng trăm box (`lo1`: 219, `lo4`: 135 Car, `lo6`: 192), giảm mạnh IoU 3D và làm sai hoàn toàn độ cao/kích thước vật cản nếu Release bản gốc.
- **Đề nghị:** Kiểm tra lại tham số hiệu chuẩn độ cao mặt đất (`z` offset) cho `lo1`/`lo6` và hệ số scale kích thước `Car` cho `lo4`, đồng thời tinh chỉnh hồi quy biên hộp để bao trọn gương, mui, đuôi và nóc xe.
- **Đã làm:** `lo6_fixed.json` đã hết sạch cờ (`L-NONE`, xác minh bởi `P2` tại `s01f43 p8, p14`); `lo1_fixed.json` đã hạ `z` và chỉnh biên (`219 → 94`, xác minh bởi `P3`); `lo3_fixed.json` đưa `median_base_car` về `-1,741 m`; `lo4_fixed.json` nâng `inside_ratio_car` từ `0,0 → 0,274` và `median_base_car = -1,744 m` (còn cờ `L-SIZE` cần lưu ý khi quyết định).

# TK-2 · Box ma hàng loạt (E6): bụi cây ven đường, cụm điểm thưa ở xa và box không có trên ảnh 2D

- **Mã:** TK-2
- **Batch:** lo1, lo2, lo3, lo4, lo6
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** PointPillars sinh số lượng lớn box ma (`E6`) trên nhiều lô: nhận nhầm bụi cây/lề đường thành `Car`/`Pedestrian`/`Cyclist`, gán nhãn cụm điểm quá thưa ở xa (`< 5` điểm trong `flags.csv`: `lo1` 12 box, `lo2` 1, `lo3` 4, `lo4` 9, `lo5` 8, `lo6` 9), và tạo box không thấy vật thể trên ảnh camera 2D (`lo4:s05f09:p1` ID `147`).
- **Bằng chứng:** `audit_log.csv` dòng 2–3 (`lo2:s01f05:p3,p5` rơi vào bụi cây ven đường), dòng 5 (`lo1` xóa mạnh box ma `219 → 94`), dòng 22 (`lo4:s05f09:p1` ID `147` không thấy trên 2D), dòng 25 (`lo6` xóa 123 box ma); `ket-qua/flags.csv` (`rule_points`).
- **Ví dụ:**
  - `lo2`: `s01f05:p3`, `s01f05:p5` (bụi cây ven đường).
  - `lo3`: `s03f45:p6,p18`, `s05f24:p17,p31` (`rule_points` `< 5` điểm) và các bụi cây nhận nhầm thành `Car`/`Pedestrian`.
  - `lo4`: `s05f09:p1` (CVAT ID `147`, `pp_id=949`, không thấy trên ảnh 2D), cùng 9 box `rule_points` (`s02f06:p19,p24,p25`, `s03f52:p2,p3,p29,p33`, `s05f09:p12`).
- **Tác động:** Phải xóa hàng trăm box ma trên toàn tập (`lo1`: ~146, `lo6`: 123, `lo3`: ~107, `lo4`: ~86), làm tăng mạnh chi phí sửa (`0,3` công/box xóa) và tạo vật cản giả ở vùng `30–50 m`.
- **Đề nghị:** Nâng ngưỡng số điểm LiDAR tối thiểu trong box theo khoảng cách, đối chiếu xác thực với ảnh camera 2D và bổ sung mẫu âm bụi cây/hàng rào ven đường khi huấn luyện lại.
- **Đã làm:** Đã xóa các box ma trên `lo1_fixed.json`, `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json` và `lo6_fixed.json` (chi tiết tại `fix_log.csv`).

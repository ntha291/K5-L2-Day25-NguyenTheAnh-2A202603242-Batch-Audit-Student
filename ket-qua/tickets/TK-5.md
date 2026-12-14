# TK-5 · Nhầm class (E4) trên lo2 và lo3: Truck thành Car và Cyclist thành Car box rộng

- **Mã:** TK-5
- **Batch:** lo2, lo3
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E4
- **Hiện tượng:** Model gán sai class lặp lại ở 2 dạng chính: nhầm `Truck ↔ Car` (`lo3`: 2 box `Truck → Car` trên `s03f14`, trong đó 1 box bị lệch vị trí; `lo2`: 2 box `Truck → Car` ở `s04f12` và `s05f28`) và nhầm `Cyclist → Car` kèm box quá rộng (`lo3`: 4 box trên `s03f45`, `s05f12`, `s05f24`).
- **Bằng chứng:** Quan sát trực tiếp point cloud + camera trên CVAT; `audit_log.csv` dòng 17 (`lo3:s03f14:p10`, ID `42`, `Truck→Car` + lệch box, `flags.csv` cờ `E3`) và dòng 18 (`lo3:s05f12:p25`, ID `141`, `Cyclist→Car` box rộng); đối chiếu `data/lo2/prelabel.json` vs `lo2_fixed.json`.
- **Ví dụ:**
  - `lo3` (`Truck → Car`): `s03f14` ID `51` (`p19`, `pp_id=224`, `h=1,81 m`), ID `42` (`p10`, `pp_id=307`, `h=1,87 m`, kèm lệch box).
  - `lo3` (`Cyclist → Car` box rộng): `s03f45` ID `113`, `s05f12` ID `141` (`p25`, `pp_id=43`), `s05f12` ID `148` (`p32`, `pp_id=202`), `s05f24` ID `172` (`p23`, `pp_id=458`).
  - `lo2` (`Truck → Car`): `s04f12` (shape `24401`, `4,35×1,93×1,68 m`) và `s05f28` (shape `24421`, `4,35×1,93×1,55 m`).
- **Tác động:** Tổng ≥ 8 box sai class; sai class không được tính True Positive khi đánh giá IoU và làm sai dự đoán hành vi của `Cyclist` hoặc `Truck`.
- **Đề nghị:** Bổ sung dữ liệu huấn luyện phân biệt `Cyclist` vs `Car` và `Truck` cỡ nhỏ vs `Car` thân cao.
- **Đã làm:** Đã chỉnh lại đúng nhãn và kích thước trong `lo2_fixed.json` và `lo3_fixed.json`.

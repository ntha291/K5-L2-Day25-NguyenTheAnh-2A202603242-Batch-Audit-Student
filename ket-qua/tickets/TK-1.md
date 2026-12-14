# TK-1 · Model vẽ cuboid đè lên chính xe đang quét (xe ego quanh tọa độ 0,0) trên lo2, lo3, lo4

- **Mã:** TK-1
- **Batch:** lo2, lo3, lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Model vẽ cuboid đè trực tiếp lên chính thân xe ego đang quét quanh tọa độ `(0, 0)` trên **3 lô**: **5/6 frame của `lo3`** (7 box `Car`), **5/6 frame của `lo4`** (5 box `Car`) và **1 frame của `lo2`** (1 box `Truck` tại `s05f28:p26`), tổng cộng **13 box ma**.
- **Bằng chứng:** `audit_log.csv` dòng 9 (`lo2:s05f28:p26`), dòng 13 (`lo3:s03f14:p12`) và dòng 20 (`lo4:s02f06:p27`); đối chiếu tọa độ trong `data/lo2/prelabel.json`, `data/lo3/prelabel.json` và `data/lo4/prelabel.json` cho thấy toàn bộ 13 box này có tâm trong bán kính `< 2 m` quanh `(0, 0)`.
- **Ví dụ:**
  - `lo2`: `s05f28:p26` (`Truck`, `x=-0.01, y=-0.22`).
  - `lo3`: `s01f33:p8,p14`, `s03f14:p12` (`pp_id=795`), `s03f45:p28`, `s04f59:p2,p13`, `s05f24:p14`.
  - `lo4`: `s02f06:p27` (`pp_id=777`), `s02f27:p12`, `s03f52:p19`, `s04f27:p9`, `s05f09:p8`.
- **Tác động:** Tổng 13 box ma ngay tâm xe ego (`0 m`); nếu Release sẽ gây cảnh báo va chạm giả tức thời và tăng FP ở vùng `< 15 m`.
- **Đề nghị:** Đội model bổ sung bước mask điểm LiDAR thuộc thân xe ego và loại bỏ mọi detection rơi vào hình chiếu thân xe quanh `(0, 0)` ở bước hậu xử lý.
- **Đã làm:** Đã xóa sạch toàn bộ 13 box xe ego trên `lo2_fixed.json`, `lo3_fixed.json` và `lo4_fixed.json`, ghi nhận tại `fix_log.csv`.

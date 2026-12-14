# TK-6 · Model bỏ sót (E5) phương tiện cỡ lớn (Bus, Truck) và người đi bộ trên lo1, lo2, lo6

- **Mã:** TK-6
- **Batch:** lo1, lo2, lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** E5
- **Hiện tượng:** Pre-label PointPillars bỏ sót nhiều vật thể có thật, đặc biệt là **xe cỡ lớn (`Bus`, `Truck`)** và cụm `Pedestrian`: trên `lo1` phải thêm mới 3 `Bus` (`s03f49`, `s04f15`, `s05f39`), 1 `Truck` (`s01f29`) và 5 `Pedestrian` (`s03f21`); trên `lo6` phải thêm 16 box (gồm 2 `Truck` ở `s05f41`); trên `lo2` phải thêm 8 box (gồm `Truck` ở `s05f28`, đồng thời `Bus` `s05f28:p9` bị cắt ngắn `6,35 → 8,93 m`).
- **Bằng chứng:** `audit_log.csv` dòng 6 (`lo1:s03f49:p1` Bus bị sót), dòng 10 (`lo2:s05f28:p9` Bus bị cắt ngắn) và dòng 25 (`lo6` thêm 16 box); `fix_log.csv` dòng `lo1`, `lo2`, `lo6`; đối chiếu `prelabel.json` gốc với `lo1_fixed.json`, `lo2_fixed.json`, `lo6_fixed.json`.
- **Ví dụ:**
  - `lo1`: `s01f29` (shape `24442`, `Truck` `5,98×2,19×2,16 m`), `s03f49` (`24457`, `Bus` `9,94×3,42×2,90 m`), `s04f15` (`24462`, `Bus` `11,59×3,15×3,78 m`), `s05f39` (`24284`, `Bus` `10,48×2,87×3,06 m`), `s03f21` (5 `Pedestrian` `24449–24453`).
  - `lo6`: `s05f41` (`CVAT-24073` `Truck` `9,06×2,59×3,45 m`, `CVAT-24075` `Truck` `9,49×2,59×3,08 m`).
  - `lo2`: `s05f28` (`24469` `Truck` `7,37×2,40×2,77 m`, `24415` `Bus` kéo dài từ `6,35 m` lên `8,93 m`).
- **Tác động:** Bỏ sót vật thể (FN) có trọng số công sửa cao nhất (**`1,0` công/box thêm** trong thang điểm Day 25) và đặc biệt nguy hiểm về an toàn khi bỏ sót xe buýt/xe tải cỡ lớn hoặc người đi bộ.
- **Đề nghị:** Tăng cường mẫu huấn luyện cho lớp thiểu số (`Bus`, `Truck`, `Pedestrian`) và kiểm tra lại ngưỡng confidence / anchor cho xe dài `> 6 m`.
- **Đã làm:** Đã vẽ bổ sung đầy đủ các box bị sót trong `lo1_fixed.json`, `lo2_fixed.json` và `lo6_fixed.json`.

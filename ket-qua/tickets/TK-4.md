# TK-4 · Ngược hướng cuboid (L-YAW / E1) khi frame có làn ngược chiều trên lo2, lo3, lo4, lo6

- **Mã:** TK-4
- **Batch:** lo2, lo3, lo4, lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Khi frame có làn xe ngược chiều, model dự đoán ngược hướng đầu–đuôi (`180°`) trên nhiều box `Car` và `Cyclist`: nặng nhất ở `lo3` (`batch_report.json` cờ `L-YAW` `7/17` cặp Cyclist–Car lệch `> 135°`, `41,2%`; xác nhận trực tiếp 9 box trên `s03f14` và `s03f45`), lặp lại trên `lo4` (`s03f52` Car ID `72, 81`), `lo6` (`s01f43:p5`) và một số box lẻ ở `lo2` (`s01f05`, `s01f44`, `s04f12`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo3`, `rule: batch_rule_yaw`, `cyclist_reverse_ratio = 0,412`); `audit_log.csv` dòng 14–16 (`lo3`), dòng 21 (`lo4:s03f52:p12`), dòng 25 (`lo6:s01f43:p5`).
- **Ví dụ:**
  - `lo3` — `s03f14`: `Car` ID `37` (`p5`), `53` (`p21`); `Cyclist` ID `40` (`p8`), `49` (`p17`), `57` (`p25`). `s03f45`: `Cyclist` ID `59` (`p2`), `91` (`p34`); `Car` ID `97` (`p40`), `98` (`p41`).
  - `lo4` — `s03f52`: `Car` ID `72` (`p12`, `pp_id=706`), `Car` ID `81` (`p21`, `pp_id=1`).
  - `lo6` — `s01f43:p5` (`pp_id=487`, `yaw 3,11 → 0,09`).
- **Tác động:** Làm sai hoàn toàn chiều chuyển động dự đoán của phương tiện ở làn đối diện (`> 10°` / ngược `180°`), phát sinh lỗi nặng và tăng công sửa.
- **Đề nghị:** Đội model kiểm tra lại nhánh phân loại hướng (direction classifier / heading bin) của PointPillars trên dữ liệu giao thông hai chiều.
- **Đã làm:** Đã xoay chỉnh các cuboid ngược hướng trên `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json` và `lo6_fixed.json`; `batch_report_sau_sua.json` xác nhận `lo3` đã **gỡ hoàn toàn cờ `L-YAW`** và `lo6` đạt `L-NONE`.

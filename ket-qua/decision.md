# Quyết định cho 6 batch · Nhóm 36

Seed QC: `random.seed("36")` · lệnh: `python scripts/qc_sample.py draw data --group 36 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | `L-XY` *(đã sửa)* | 0 | 0 | quy trình | QC `0/8` lỗi chính (`0,0%`); sau sửa `Car -1,781 m` (`n=66`), `Cyclist -1,681 m` (`n=11`), `best_dx=dy=dz=0` |
| lo2 | Release | `L-NONE` | 1 | 0 | model | QC `1/12` lỗi chính (`8,3%`, `E2 1/12`); `Car -1,788 m` (`n=64`), `Cyc -1,442 m` (`n=28`), `Ped -1,499 m` (`n=14`) |
| lo3 | Release | `L-YAW` *(đã sửa)* | 0 | 0 | model | QC `0/11` lỗi chính (`0,0%`); gỡ sạch `L-YAW`, `Car -1,741 m` (`n=55`) |
| lo4 | Rework | `L-SIZE` *(chưa hết)* | 2 | 0 | quy trình | QC `2/9` lỗi chính (`22,2%`, `E2 1/9`, `E3 1/9`), nhưng `batch_report_sau_sua.json` vẫn cờ `L-SIZE` trên `Car` (`27,4%` đạt Bảng 4.3, `32/73` Car dài `< 3,8 m`) |
| lo5 | Release | `L-NONE` | 2 | 0 | model | QC `2/10` lỗi chính (`20,0%`, `E2 2/10`); giữ pre-label gốc (`best_dx=dy=dz=0`), `Car` `69,1%` (`n=123`), `Cyclist` `93,9%` (`n=49`), cờ `L-SIZE` chỉ trên mẫu nhỏ `Pedestrian n=10` |
| lo6 | Release | `L-Z` *(đã sửa)* | 1 | 0 | cảm biến | QC `1/10` lỗi chính (`10,0%`, `E2 1/10`); `batch_report_sau_sua.json` sạch cờ (`L-NONE`), `192 → 89` box |

Luật quyết định nhóm dùng: **Giữ đúng luật trong [README](../../README.md) — xét trên tệp cuối `final_file` và kết hợp cả `batch_report_sau_sua.json` lẫn `qc.csv`.** Riêng `lo4` dù mẫu QC 9 box chỉ có `2/9` lỗi chính (`22,2% < 30%`), nhóm vẫn chọn **Rework** (nguyên nhân `quy trình`) vì `batch_report_sau_sua.json` còn cờ `L-SIZE` lặp trên class đủ lớn `Car` (`inside_ratio_car = 0,274`, `n=73`). Ngược lại, `lo1`, `lo2`, `lo3`, `lo5` chỉ còn cờ ở mẫu nhỏ (`Pedestrian n=6/10` hoặc `Truck n=5`) và tỷ lệ lỗi chính QC `≤ 20%` nên chọn **Release**.

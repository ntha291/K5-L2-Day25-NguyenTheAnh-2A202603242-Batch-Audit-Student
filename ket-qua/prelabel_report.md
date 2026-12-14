# Pre-label có tiết kiệm công không · Nhóm 36

Frame Day 24 đã đo: `s04f00` (`L4`, 23 box pre-label từ `local/pp_L4.json`) · bản CSV sau khi sửa: `ket-qua/snapshots/r1_L4_T.csv` & `r2_L4_T.csv` (19 box, repo Day 24 Nhóm 36) · lệnh: `python scripts/prelabel.py cost ..\K5-L2-DAY24-NguyenHoangNhan-2A202603246-CuboidChain\local\pre_L4.csv … --frame s04f00`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label (`pre_L4.csv`) → bản sửa vòng 1 (`r1_L4_T.csv`) | 16 | 2 | 5 | 1 | 3,5 |
| pre-label (`pre_L4.csv`) → Day 24 v1/v2 (`r2_L4_T.csv`) | 11 | 7 | 5 | 1 | 6,0 |
| bản sửa vòng 1 (`r1_L4_T.csv`) → Day 24 v1/v2 (`r2_L4_T.csv`) | 13 | 6 | 0 | 0 | 3,0 |

Vẽ mới toàn bộ tốn `1 × 19 = 19,0`. Sửa pre-label tiết kiệm được: **`81,6%`** (so với `r1_L4_T.csv`, công `3,5/19`) và **`68,4%`** (so với `r2_L4_T.csv`, công `6,0/19`).

Một lỗi `checks.py` bắt được: `E2` (đáy box lơ lửng > 0,3 m ở `p16` `base = -0,45 m`, `p21` `base = -0,41 m`) và `E3` (chiều dài `Car` nhỏ hơn ngưỡng 3,8 m ở `p02` `l = 3,71 m`, `p10` `l = 3,50 m`). · Một lỗi nó bỏ sót: `E6` box ma vẽ đè thân xe ego (`p23`, `pp_id 22`, cách `(0,0)` `1,2 m`, có nhiều điểm LiDAR thân xe nên không bị cờ thưa điểm) và `E5` bỏ sót 1 vật thể có thật cần vẽ thêm.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s04f00` | `p01` (`pp_id 0`) | Car | 0,9644 | Gần tâm quét (`9,3 m`), kích thước `4,41 × 1,72 × 1,41 m` khớp Bảng 4.3, đáy `-1,70 m` sát chuẩn VF `-1,74 m`. |
| `s04f00` | `p05` (`pp_id 4`) | Car | 0,9353 | Khoảng cách trung bình (`24,5 m`), kích thước `4,48 × 1,80 × 1,49 m` cân đối đúng chuẩn Car, đáy `-1,85 m`. |
| `s04f00` | `p08` (`pp_id 7`) | Car | 0,8891 | Độ tin cậy cao (`0,8891`) ở `24,1 m`, kích thước `4,37 × 1,79 × 1,55 m` và đáy `-1,62 m` bám mặt đường. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s04f00` | `p23` (`pp_id 22`) | Car | 0,3737 | Tâm chỉ cách `(0, 0)` `1,2 m` — box ma vẽ đè lên chính xe đang quét (ego), điểm tin cậy thấp (`0,3737`). |
| `s04f00` | `p21` (`pp_id 20`) | Pedestrian | 0,3948 | Ở xa (`38,4 m`), điểm tin cậy thấp (`0,3948`), đáy `-0,41 m` bay cao hơn chuẩn VF `-1,46 m` tới `> 1,0 m`. |
| `s04f00` | `p16` (`pp_id 15`) | Car | 0,4901 | Độ tin cậy `< 0,50`, ở xa (`31,7 m`), đáy `-0,45 m` lơ lửng hơn chuẩn mặt đường `-1,74 m` gần `1,3 m`. |

Tôi tin model ở **class `Car` trong phạm vi `< 30 m` có `pp_score ≥ 0,85`** vì kích thước và đáy box khớp sát chuẩn VF (`-1,74 m`), giúp tiết kiệm `68,4%–81,6%` công sửa; ngược lại không tin ở vùng quanh `(0, 0)` (xe ego) và các dự đoán `pp_score < 0,50` hoặc xa `> 30 m`.

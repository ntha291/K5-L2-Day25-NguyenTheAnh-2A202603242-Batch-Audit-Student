# Báo cáo nhóm · Day 25

- **Mã nhóm:** 36
- **Lớp / Level:** L2B (K5 · L23)
- **Phân công thành viên & chia vòng T4:** xem [TEAM.md](../../TEAM.md)
  - `P1` — Nguyễn Thế Anh (`2A202603242`, nhóm trưởng): điều phối, kế hoạch/ngân sách, tổng hợp quyết định, slide; T4 `V1: lo1, lo2` · `V2: lo6` · `V3: lo5`.
  - `P2` — Nguyễn Quốc Hưng (`2A202604038`): `src/batch_checks.py`, `src/fix_lot.py`, `script_note.md`; T4 `V1: lo3, lo4` · `V2: lo1, lo2` · `V3: lo6`.
  - `P3` — Đàm Trần Minh Quang (`2A202603336`): `audit_log.csv`, `fix_log.csv`, `model_defect_report.md`, `tickets/TK-1..TK-6.md`; T4 `V1: lo5` · `V2: lo3, lo4` · `V3: lo1, lo2`.
  - `P4` — Nguyễn Hoàng Nhân (`2A202603246`): QC ≥ 60 box (`qc.csv`), `decision.md`, đối chiếu quyết định; T4 `V1: lo6` · `V2: lo5` · `V3: lo3, lo4`.

---

## 1. Bảng tổng hợp 6 batch

| Batch | Chẩn đoán ban đầu ([batch_report.json](../../ket-qua/batch_report.json)) | Phép sửa giữ lại ([fix_log.csv](../../ket-qua/fix_log.csv)) | Chỉ số sau sửa | Kết quả QC (`qc.csv`, seed `"36"`) | Quyết định cuối ([decision.md](../../ket-qua/decision.md)) |
| --- | --- | --- | --- | --- | --- |
| **lo1** | `L-XY` (dịch `dx=-0,4, dy=+0,3` tăng `+44,6%` điểm) + `L-Z` (`Cyc -1,183 m`, `Ped -1,140 m`) | [lo1_fixed.json](../../ket-qua/lo1_fixed.json): sửa CVAT `219 → 94` box (hạ `z`, chỉnh tâm, xóa box ma, thêm 3 Bus, 1 Truck, Ped); `P3` xác minh `s01f29:p1`, `s03f21:p8` (`OK`) | `Car -1,781 m` (`n=66`), `Cyclist -1,681 m` (`n=11`), `best_dx=dy=dz=0`; còn cờ `L-Z` trên mẫu nhỏ `Pedestrian` (`-1,06 m`, `n=6`) | `0/8` lỗi chính (`0,0%`) | **Release** *(quy trình)* |
| **lo2** | `L-NONE` (không có lỗi cả lô; chỉ có lỗi lẻ `E6`, `E3`, `E4`, `E1`) | [lo2_fixed.json](../../ket-qua/lo2_fixed.json): sửa CVAT `145 → 143` box (xóa box ego `s05f28:p26`, kéo dài Bus `s05f28:p9` `6,35→8,93 m`, dọn lỗi lẻ); `P3` xác minh `s01f05:p1`, `s05f28:p1` (`OK`) | `Car -1,788 m` (`n=64`), `Cyc -1,442 m` (`n=28`), `Ped -1,499 m` (`n=14`); cờ `L-Z` chỉ bật do 5 box `Truck` (`-1,213 m`, `n=5`) | `1/12` lỗi chính (`8,3%`, `E2`) | **Release** *(model)* |
| **lo3** | `L-YAW` (`7/17` cặp = `41,2%`) + `L-Z` trên mẫu nhỏ (`Ped -1,73 m`, `n=7`) + 7 box ego `(0,0)` | [lo3_fixed.json](../../ket-qua/lo3_fixed.json): sửa CVAT `183 → 76` box (xóa 7 box ego & box ma, xoay 9 box ngược hướng, sửa 6 box sai class); xác minh `s01f33:p1`, `s05f24:p1` | Gỡ hoàn toàn `L-YAW`; `median_base_car = -1,741 m` (sát chuẩn VF `-1,74 m`) | `0/11` lỗi chính (`0,0%`) | **Release** *(model)* |
| **lo4** | `L-SIZE` (`0/135` Car trong Bảng 4.3) + `L-Z` (`Cyclist -1,139 m`, `n=30`) + 5 box ego `(0,0)` | [lo4_fixed.json](../../ket-qua/lo4_fixed.json): sửa CVAT `170 → 84` box (xóa ego & box ma 2D `s05f09:p1`, xoay `s03f52`, chỉnh box khít); xác minh `s02f06:p1`, `s05f09:p1` | `inside_ratio_car` tăng `0,0 → 0,274` (`32/73` Car dài `< 3,8 m`), `Cyclist = 1,0`, `Car base = -1,744 m`; vẫn còn cờ `L-SIZE` | `2/9` lỗi chính (`22,2%`, `E2, E3`) | **Rework** *(quy trình)* |
| **lo5** | `L-SIZE` trên mẫu nhỏ `Pedestrian` (`2/10 = 20%`); `Car` `69,1%` (`n=123`), `Cyclist` `93,9%` (`n=49`) | Giữ pre-label gốc (`no_fix`, `best_dx=dy=dz=0`); `P4` soi `s01f18:p21`, `s02f33:p4` (`E3`); `P1` xác minh `s01f18:p4` (`OK`, `970` điểm) | Giữ nguyên `182` box `≤ 50 m` (`Car` `69,1%`, `Cyclist` `93,9%`) | `2/10` lỗi chính (`20,0%`, `E2`) | **Release** *(model)* |
| **lo6** | `L-Z` cả 3 class (`Car -1,23`, `Cyc -0,89`, `Ped -0,852 m`) + `L-SIZE` (`Ped 0,4`) | [lo6_fixed.json](../../ket-qua/lo6_fixed.json): sửa CVAT `192 → 89` box (`85` box ≤ 50 m; xóa 123, sửa 60, thêm 16; cost `82,9` vs `85`); `P2` xác minh `s01f43:p8`, `s01f43:p14` (`OK`) | Sạch hoàn toàn cờ (**`L-NONE`** trong [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)) | `1/10` lỗi chính (`10,0%`, `E2`) | **Release** *(cảm biến)* |

---

## 2. Dẫn chứng trong thư mục bài nộp (`ket-qua/`)

- **Mốc đo đối chiếu & kế hoạch (T1–T2):** [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md) (đo trên `s04f00`, tiết kiệm `68,4%–81,6%`), [ket-qua/audit_plan.md](../../ket-qua/audit_plan.md).
- **Script kiểm tra & ghi chú (T3):** [src/batch_checks.py](../../src/batch_checks.py), [src/fix_lot.py](../../src/fix_lot.py), [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/flags.csv](../../ket-qua/flags.csv), [ket-qua/script_note.md](../../ket-qua/script_note.md).
- **Nhật ký kiểm định & ngân sách (T4):** [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv) — đã sử dụng chọn lọc **`29/40` lượt `opened=Y`** (`lo1`: 5, `lo2`: 6, `lo3`: 7, `lo4`: 4, `lo5`: 3, `lo6`: 4), còn dư **`11` lượt**.
- **Nhật ký sửa & kết quả sau sửa (T4):** [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv), [ket-qua/batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), cùng 5 tệp đã sửa `lo1_fixed.json`, `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json` (`lo5` giữ pre-label gốc).
- **QC, quyết định & slide (T6–T8):** [ket-qua/qc.csv](../../ket-qua/qc.csv) (`60` box, `random.seed("36")`), [ket-qua/decision.md](../../ket-qua/decision.md), [ket-qua/diagnosis.json](../../ket-qua/diagnosis.json), [ket-qua/present.pdf](../../ket-qua/present.pdf).
- **Báo cáo lỗi model & 6 phiếu lỗi (T5):** [ket-qua/model_defect_report.md](../../ket-qua/model_defect_report.md) và 6 phiếu lỗi trong `ket-qua/tickets/`:
  - [TK-1.md](../../ket-qua/tickets/TK-1.md) — Box ma trên chính xe ego quanh `(0, 0)` (13 box trên `lo2`, `lo3`, `lo4`).
  - [TK-2.md](../../ket-qua/tickets/TK-2.md) — Box ma bụi cây, cụm điểm thưa & không thấy trên ảnh 2D.
  - [TK-3.md](../../ket-qua/tickets/TK-3.md) — Lơ lửng độ cao hệ thống (`L-Z`) và co kích thước (`L-SIZE`).
  - [TK-4.md](../../ket-qua/tickets/TK-4.md) — Ngược hướng cuboid (`L-YAW`/`E1`) ở làn ngược chiều.
  - [TK-5.md](../../ket-qua/tickets/TK-5.md) — Nhầm class (`Truck→Car`, `Cyclist→Car`, `E4`).
  - [TK-6.md](../../ket-qua/tickets/TK-6.md) — Bỏ sót phương tiện lớn (`Bus`, `Truck`) và `Pedestrian` (`E5`).
- **Báo cáo cá nhân (`report/team/`):** [2A202603242_NguyenTheAnh.md](2A202603242_NguyenTheAnh.md), [2A202604038_NguyenQuocHung.md](2A202604038_NguyenQuocHung.md), [2A202603336_DamTranMinhQuang.md](2A202603336_DamTranMinhQuang.md), [2A202603246_NguyenHoangNhan.md](2A202603246_NguyenHoangNhan.md).

---

## 3. Kết luận, điều nhóm bỏ sót và tồn đọng cần hoàn thiện

- **Bài học chính rút ra:**
  1. Không kết luận lỗi cả lô chỉ từ một cờ script khi cỡ mẫu nhỏ (ví dụ `Pedestrian` `n=7` ở `lo3` hay `n=10` ở `lo5`) hoặc khi chưa đối chiếu ảnh camera 2D (như box trên lề cao ở `lo1:s01f29:p7` và bụi cây ở `lo2:s01f05:p3, p5`).
  2. Lỗi lặp trên nhiều lô (như 13 box xe ego quanh `(0,0)` ở `lo2`, `lo3`, `lo4`) là lỗi chung của model/hậu xử lý, cần tách sang báo cáo lỗi model và phiếu lỗi thay vì gán nhầm là lỗi cả lô riêng lẻ.
  3. Trên `lo6`, dù `batch_report_sau_sua.json` sạch cờ (`L-NONE`), chi phí sửa thủ công (`82,9`) gần ngang vẽ mới (`85`, tiết kiệm `2,5%`), cho thấy cần cân nhắc hiệu quả chi phí giữa sửa tay, biến đổi hàng loạt bằng `fix_lot.py`, hay trả về `Rework`.
- **Điều nhóm bỏ sót / lưu ý trước khi gắn tag nộp (`lock-d25`, `submit-d25`):**
  - Chưa thêm quy tắc đo dịch tâm mặt bằng (`L-XY`) sớm trong `batch_checks.py` nên ban đầu `lo1` chỉ hiện cờ `L-Z` dù dịch `(dx=-0,4, dy=+0,3)` tăng `+44,6%` điểm LiDAR; cũng chưa thêm quy tắc lọc box ego quanh `(0, 0)` (bán kính `< 2,5 m`).
  - Ở `lo4`, sau khi sửa tay `inside_ratio_car` mới lên `27,4%` (chưa chạy scale hàng loạt bằng `fix_lot.py`) nên còn cờ `L-SIZE` → chọn **Rework** để bảo đảm đúng quy chuẩn đánh giá.
  - Đã xóa 2 tệp CVAT thô dư thừa (`lo1_annotations.json`, `lo2_annotations.json`) và hoàn thiện đầy đủ T1–T8. Chỉ còn bước xác nhận quy ước MSSV (`2A...` vs `[0-9]+` trong `labkit/git_gate.py`) với Coach trước khi gắn tag `lock-d25` và `submit-d25`.

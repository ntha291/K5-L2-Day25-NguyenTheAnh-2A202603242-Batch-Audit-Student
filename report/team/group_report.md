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

| Batch | Chẩn đoán ban đầu ([batch_report.json](../../ket-qua/batch_report.json)) | Phép sửa giữ lại ([fix_log.csv](../../ket-qua/fix_log.csv)) | Chỉ số sau sửa | Kết quả QC | Quyết định *(dự kiến, chờ chốt sau QC T6)* |
| --- | --- | --- | --- | --- | --- |
| **lo1** | `L-Z` (`Cyclist -1,183 m`, `n=69`; `Ped -1,140 m`, `n=9`) + nhiều box ma & sót `Bus`/`Truck` | [lo1_fixed.json](../../ket-qua/lo1_fixed.json): sửa CVAT `219 → 94` box (hạ `z`, xóa box ma, thêm 3 Bus, 1 Truck, Ped); `P3` xác minh `s01f29:p1`, `s03f21:p8` (`OK`) | `Car -1,781 m` (`n=66`), `Cyclist -1,681 m` (`n=11`); còn cờ `L-Z` trên mẫu nhỏ `Pedestrian` (`-1,06 m`, `n=6`) | Chưa rút `qc.csv` | **Release** *(các class chính sát chuẩn VF; còn `Pedestrian` `n=6` trên lề, chờ xác nhận QC)* |
| **lo2** | `L-NONE` (không có lỗi cả lô; chỉ có lỗi lẻ `E6`, `E3`, `E4`, `E1`) | [lo2_fixed.json](../../ket-qua/lo2_fixed.json): sửa CVAT `145 → 143` box (xóa box ego `s05f28:p26`, kéo dài Bus `s05f28:p9` `6,35→8,93 m`, dọn lỗi lẻ); `P3` xác minh `s01f05:p1`, `s05f28:p1` (`OK`) | `Car -1,788 m` (`n=64`), `Cyc -1,442 m` (`n=28`), `Ped -1,499 m` (`n=14`); cờ `L-Z` chỉ bật do 5 box `Truck` (`-1,213 m`, `n=5`) | Chưa rút `qc.csv` | **Release** *(lỗi lẻ đã dọn & ghi phiếu lỗi `TK-1..TK-6`; chờ xác nhận QC)* |
| **lo3** | `L-YAW` (`7/17` cặp = `41,2%`) + `L-Z` trên mẫu nhỏ (`Ped -1,73 m`, `n=7`) + 7 box ego `(0,0)` | [lo3_fixed.json](../../ket-qua/lo3_fixed.json): sửa CVAT `183 → 76` box (xóa 7 box ego & box ma, xoay 9 box ngược hướng, sửa 6 box sai class); xác minh `s01f33:p1`, `s05f24:p1` | Gỡ hoàn toàn `L-YAW`; `median_base_car = -1,741 m` (sát chuẩn VF `-1,74 m`) | Chưa rút `qc.csv` | **Release** *(đã gỡ `L-YAW`; cần đối chiếu thêm `Cyclist` sau QC)* |
| **lo4** | `L-SIZE` (`0/135` Car trong Bảng 4.3) + `L-Z` (`Cyclist -1,139 m`, `n=30`) + 5 box ego `(0,0)` | [lo4_fixed.json](../../ket-qua/lo4_fixed.json): sửa CVAT `170 → 84` box (xóa ego & box ma 2D `s05f09:p1`, xoay `s03f52`, chỉnh box khít); xác minh `s02f06:p1`, `s05f09:p1` | `inside_ratio_car` tăng `0,0 → 0,274`, `Cyclist = 1,0`, `Car base = -1,744 m`; vẫn còn cờ `L-SIZE` | Chưa rút `qc.csv` | **Rework** *(hoặc scale thêm bằng `fix_lot.py` trước QC để gỡ `L-SIZE`; nguyên nhân: `model`/`quy trình`)* |
| **lo5** | `L-SIZE` trên mẫu nhỏ `Pedestrian` (`2/10 = 20%`); `Car` `69,1%` (`n=123`), `Cyclist` `93,9%` (`n=49`) | Chưa có `lo5_fixed.json` (chưa mở box Vòng 2/3) | Giữ nguyên pre-label gốc (vẫn còn cờ `L-SIZE` trên `Pedestrian`) | Chưa rút `qc.csv` | **Hold** *(chưa mở box xác minh, mẫu `Pedestrian` nhỏ `n=10`; nguyên nhân: `model`)* |
| **lo6** | `L-Z` cả 3 class (`Car -1,23`, `Cyc -0,89`, `Ped -0,852 m`) + `L-SIZE` (`Ped 0,4`) | [lo6_fixed.json](../../ket-qua/lo6_fixed.json): sửa CVAT `192 → 89` box (`85` box ≤ 50 m; xóa 123, sửa 60, thêm 16; cost `82,9` vs `85`); `P2` xác minh `s01f43:p8`, `s01f43:p14` (`OK`) | Sạch hoàn toàn cờ (**`L-NONE`** trong [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)) | Chưa rút `qc.csv` | **Release** *(đã gỡ sạch `L-Z` và `L-SIZE`, chờ xác nhận QC)* |

---

## 2. Dẫn chứng trong thư mục bài nộp (`ket-qua/`)

- **Script kiểm tra & ghi chú (T3):** [src/batch_checks.py](../../src/batch_checks.py), [src/fix_lot.py](../../src/fix_lot.py), [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/flags.csv](../../ket-qua/flags.csv), [ket-qua/script_note.md](../../ket-qua/script_note.md).
- **Nhật ký kiểm định & ngân sách (T4):** [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv) — đã sử dụng chọn lọc **`26/40` lượt `opened=Y`** (`lo1`: 5, `lo2`: 6, `lo3`: 7, `lo4`: 4, `lo6`: 4), còn dự phòng **`14` lượt** cho `lo5` và các lượt xác minh bổ sung.
- **Nhật ký sửa & kết quả sau sửa (T4):** [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv), [ket-qua/batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), cùng 5 tệp đã sửa `lo1_fixed.json`, `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`.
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
- **Điều nhóm bỏ sót / cần bổ sung ngay trước khi khóa bài (`lock-d25`, `submit-d25`):**
  - Chưa nộp `ket-qua/prelabel_report.md` (T1) và `ket-qua/audit_plan.md` (T2).
  - Đã chuyển đổi `lo1_fixed.json` (`94` box) và `lo2_fixed.json` (`143` box) sang định dạng lô chuẩn và chạy lại `batch_checks.py --fixed ket-qua` (`batch_report_sau_sua.json`).
  - Cần hoàn tất kiểm định `lo5` (sử dụng phần ngân sách `14/40` còn lại), rút mẫu QC ≥ 60 box (`ket-qua/qc.csv`, seed `36`), chốt `ket-qua/decision.md`, `ket-qua/diagnosis.json` và xuất `ket-qua/present.pdf`.

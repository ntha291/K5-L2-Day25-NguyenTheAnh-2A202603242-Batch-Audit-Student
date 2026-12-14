# Báo cáo cá nhân · Day 25

- **Họ và tên:** Đàm Trần Minh Quang
- **MSSV:** *(điền MSSV khớp với [TEAM.md](../../TEAM.md))*
- **Nhóm:** 36 · **Lớp:** L2B
- **Mã vai:** `P3`

---

## 1. Phần việc phụ trách và sản phẩm hoàn thành

Theo phân công trong [TEAM.md](../../TEAM.md), vai `P3` phụ trách toàn bộ mảng nhật ký kiểm định/sửa, theo dõi ngân sách 40 lượt soi, báo cáo lỗi model và hệ thống phiếu lỗi, cùng 3 vòng T4 (`V1: lo5`, `V2: lo3, lo4`, `V3: lo1, lo2`):

- **Nhật ký mở box & kiểm soát ngân sách ([audit_log.csv](../../ket-qua/audit_log.csv)):** tổng hợp chọn lọc **`26/40` lượt `opened=Y`** trên 5 lô (`lo1`: 5, `lo2`: 6, `lo3`: 7, `lo4`: 4, `lo6`: 4), giữ dự phòng **14 lượt** cho `lo5` và các lượt xác minh bổ sung, đảm bảo không vượt ngân sách 40.
- **Nhật ký sửa cả lô ([fix_log.csv](../../ket-qua/fix_log.csv)):** ghi nhận đầy đủ phạm vi, tham số, lý do, số lượng box, chỉ số trước/sau sửa và các box xác minh cho 5 lô đã sửa (`lo1`, `lo2`, `lo3`, `lo4`, `lo6`).
- **Sửa trực tiếp `lo3` và `lo4` (T4 Vòng 2):**
  - `lo3` → [lo3_fixed.json](../../ket-qua/lo3_fixed.json): xử lý từ `183 → 76` box (xóa 7 box xe ego quanh `(0,0)`, xóa bụi cây/điểm thưa ở xa, xoay lại 9 box ngược hướng trên làn đối diện, sửa 6 box nhầm class và box lơ lửng); kết quả [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) **gỡ hoàn toàn cờ `L-YAW`** và đưa `median_base_car` về `-1,741 m` (sát chuẩn VF `-1,74 m`).
  - `lo4` → [lo4_fixed.json](../../ket-qua/lo4_fixed.json): xử lý từ `170 → 84` box (xóa 5 box xe ego quanh `(0,0)`, xóa box ma không thấy trên 2D `s05f09:p1` ID `147`, xoay lại `s03f52` ID `72, 81`, điều chỉnh box co quá khít & lơ lửng); kết quả `inside_ratio_car` tăng từ `0,0 → 0,274`, `inside_ratio_cyclist = 1,0`, `median_base_car = -1,744 m`.
- **Xác minh chéo sau sửa `lo1` và `lo2` (T4 Vòng 3):** đối chiếu `lo1_fixed.json` (`219 → 94` box; kiểm `s01f29:p1` `pp_id 831` và `s03f21:p8` `pp_id 293`) và `lo2_fixed.json` (`145 → 143` box; kiểm `s01f05:p1` và `s05f28:p1`, xác nhận box ego `s05f28:p26` đã xóa).
- **Báo cáo lỗi model & 6 phiếu lỗi (T5):** hoàn thiện [model_defect_report.md](../../ket-qua/model_defect_report.md) và 6 phiếu lỗi vượt yêu cầu tối thiểu ≥ 3 phiếu: [TK-1](../../ket-qua/tickets/TK-1.md) (box xe ego `(0,0)`), [TK-2](../../ket-qua/tickets/TK-2.md) (box ma bụi cây / điểm thưa / không thấy trên 2D), [TK-3](../../ket-qua/tickets/TK-3.md) (lơ lửng `L-Z` & co kích thước `L-SIZE`), [TK-4](../../ket-qua/tickets/TK-4.md) (ngược hướng `L-YAW`/`E1`), [TK-5](../../ket-qua/tickets/TK-5.md) (nhầm class `E4`), [TK-6](../../ket-qua/tickets/TK-6.md) (bỏ sót `Bus`/`Truck`/`Pedestrian` `E5`).

---

## 2. Phiếu cá nhân · Theo dõi quá trình làm bài

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| **T1 · Frame đo mốc đối chiếu** | Pre-label tiết kiệm thời gian tạo hộp mới nhưng vẫn tốn công xóa box ma và căn lại biên/hướng trên các vật thể khó. | Khi sửa 10 box đầu trên frame Day 24, nhiều box có tâm/kích thước gần đúng nhưng dễ lệch rìa hoặc thiếu vật bị che. | Đối chiếu trực tiếp công sửa với bản Day 24 v1 khi hoàn thiện `prelabel_report.md`. |
| **Lô của tôi ở vòng 1 (`lo5`)** | Chưa vội kết luận `lo5` hỏng cả lô dù script báo `L-SIZE`. | `batch_report.json` chỉ báo `inside_ratio_pedestrian = 0,2` trên mẫu nhỏ (`n=10`), trong khi `Car` đạt `69,1%` (`n=123`) và `Cyclist` đạt `93,9%` (`n=49`); `flags.csv` có 8 box `Car` thưa điểm (`rule_points`). | Chuyển sang `P4` (Vòng 2) mở tối đa 2–3 box `Pedestrian` trên CVAT để xác nhận là lỗi cả class hay do mẫu nhỏ/box ma. |
| **Lô của tôi ở vòng 2 (`lo3`, `lo4`)** | `lo3` có lỗi `L-YAW` ở làn ngược chiều kèm 7 box xe ego `(0,0)` và nhiều box ma/nhầm class; `lo4` có lỗi hệ thống `L-SIZE` (`0/135` Car đạt Bảng 4.3) kèm 5 box xe ego và box ma không thấy trên 2D. | `lo3`: `batch_report.json` báo `L-YAW` (`7/17` cặp = `41,2%`), soi trực tiếp thấy 9 box ngược hướng (`s03f14`, `s03f45`), 6 box sai class (`Truck→Car`, `Cyclist→Car`), 7 box ego. `lo4`: `inside_ratio_car = 0,0`, nhiều box quá khít và lơ lửng (`s02f06:p1`), ngược hướng (`s03f52` ID `72, 81`), box không thấy trên ảnh 2D (`s05f09` ID `147`). | Đã xuất `lo3_fixed.json` (`183 → 76`, gỡ hết `L-YAW`) và `lo4_fixed.json` (`170 → 84`, `inside_ratio_car` tăng `0,0 → 0,274`); chuyển `P4` xác minh Vòng 3 và cân nhắc scale thêm `Car` cho `lo4` nếu cần gỡ hẳn cờ `L-SIZE`. |
| **Lô của tôi ở vòng 3 (`lo1`, `lo2`)** | `lo1` đã xử lý tốt lỗi lơ lửng `L-Z`, dọn mạnh box ma và bổ sung xe lớn bị sót; `lo2` không có lỗi cả lô (`L-NONE`) và đã dọn lỗi lẻ. | `lo1_fixed.json` giảm `219 → 94` box, kiểm `s01f29:p1` (`pp_id 831`) và `s03f21:p8` (`pp_id 293`) thấy đáy bám mặt đường, đã thêm 3 `Bus` và 1 `Truck`. `lo2_fixed.json` (`145 → 143` box) đã xóa box ego `s05f28:p26` và kéo dài `Bus` `s05f28:p9` (`6,35 → 8,93 m`). | Chuyển đổi định dạng `lo1_fixed.json` và `lo2_fixed.json` từ JSON thô của CVAT sang định dạng chuẩn `{"meta":...,"frames":{...}}` rồi chạy lại `batch_checks.py` trước khi rút QC. |
| **Một cảnh báo của script mà tôi cho là nhầm** | Cờ `E6` (`rule_points`, `< 5` điểm) ở một số box xa và cờ `L-Z` trên mẫu nhỏ (`Pedestrian` `n=7` ở `lo3`) không thể tự kết luận ngay là lỗi cả lô. | Ở `lo3`, `batch_report.json` báo `L-Z` chỉ vì 7 box `Pedestrian` (`-1,73 m` vs `-1,46 m`) trong khi `Car` (`-1,719 m`, `n=138`) và `Cyclist` (`-1,546 m`, `n=38`) rất sát chuẩn; còn `rule_points` chỉ đếm điểm trong footprint nên dễ cờ nhầm xe ở xa bị che khuất. | Luôn đối chiếu thêm ảnh camera 2D và số lượng mẫu `n` trước khi gắn nhãn lỗi cả lô hoặc xóa box. |
| **Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa** | Box `lo4:s05f09:p1` (CVAT ID `147`, `pp_id 949`) và các box `Car` rộng trên `lo3` (`s05f12:p25` ID `141`, `s03f14:p10` ID `42`). | Nhìn lướt point cloud ở `s05f09:p1` có một cụm điểm rời rạc dễ tưởng là xe ở xa, nhưng khi đối chiếu ảnh camera 2D thì hoàn toàn không có xe thật (box ma `E6`); tương tự `s05f12:p25` nhìn khung lớn tưởng là `Car` nhưng xem kỹ cụm điểm và camera thực chất là `Cyclist` bị vẽ box quá rộng (`E4`). | Luôn kết hợp kiểm ảnh camera 2D với góc nhìn 3D trước khi quyết định giữ nguyên box đáng ngờ. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:**
- Ban đầu thấy box vẽ đè lên xe ego quanh `(0, 0)` ở `lo3`, mình nghi đây là lỗi cài riêng cho `lo3` (`L-OTHER`), nhưng khi đối chiếu sang `lo4` (5/6 frame) và `lo2` (`s05f28:p26`) thì nhận ra đây là **lỗi lặp chung của model / thiếu lọc vùng ego ở hậu xử lý**, nên đã đưa vào [TK-1](../../ket-qua/tickets/TK-1.md) và [model_defect_report.md](../../ket-qua/model_defect_report.md) thay vì kết luận sai mã lỗi cả lô cho `lo3`. Phần còn phân vân là ở `lo4` sau khi sửa tay `inside_ratio_car` mới lên `27,4%` (vẫn bị cờ `L-SIZE` trong `batch_report_sau_sua.json`), cần nhóm chốt rõ có chạy thêm bước scale bằng `fix_lot.py` hay chọn `Rework`/`Hold` cho `lo4`.

---

## 3. Exit Ticket

### Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
- **Khác nhau cốt lõi:**
  - **Lỗi một box (`E1`–`E8`, `scope=box`)** xuất hiện rải rác, ngẫu nhiên trên vài đối tượng riêng lẻ (ví dụ một box ma ở bụi cây, một box nhầm class hay một box lơ lửng đơn lẻ). Model nào cũng có lỗi lẻ; ta ghi vào báo cáo lỗi model và phiếu lỗi nhưng **không** kết luận cả lô hỏng.
  - **Lỗi cả lô (`L-Z`, `L-SIZE`, `L-YAW`, `L-XY`, `L-OTHER`, `scope=lot`)** là sai lệch có tính **hệ thống**, lặp đi lặp lại cùng một quy luật trên số lượng lớn box hoặc trên toàn bộ một class trong lô (do lệch hiệu chuẩn cảm biến, quy trình biến đổi tọa độ/kích thước hoặc lỗi hệ thống khi xuất pre-label), làm lệch rõ rệt các chỉ số thống kê của lô so với chuẩn VF/Bảng 4.3 và các lô khác; loại lỗi này thường sửa được hàng loạt bằng một phép biến đổi chung.
- **Ví dụ có số đo xác minh được:**
  - Mã lỗi cả lô: **`L-SIZE`** trên **`lo4`** (class `Car`).
  - Số đo xác minh: trong [ket-qua/batch_report.json](../../ket-qua/batch_report.json) (`rule: batch_rule_size`), tỷ lệ box `Car` của `lo4` nằm trong khoảng kích thước Bảng 4.3 là **`inside_ratio_car = 0,0` (`0/135` box)** — thấp hơn hẳn mọi lô khác (`lo5`: `69,1%`, `lo6`: `53,1%`), và mở kiểm trực tiếp `lo4:s02f06:p1` (`audit_log.csv` dòng 23) cho thấy kích thước chỉ `3,09 × 1,37 × 1,29 m` (nhỏ hơn ngưỡng tối thiểu `3,8 × 1,7 × 1,4 m` của Bảng 4.3). Bất kỳ ai chạy lại `python src/batch_checks.py data` trên `data/lo4/prelabel.json` đều thu lại đúng tỷ lệ `0/135` để xác minh.

### Câu 2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
- **Tiêu chí giữ hay hoàn tác:**
  - **Giữ bản sửa** khi đồng thời thỏa 2 điều kiện: (1) chỉ số tổng hợp trong `ket-qua/batch_report_sau_sua.json` cải thiện rõ rệt (gỡ được cờ lỗi cả lô hoặc đưa trung vị/tỷ lệ tiến sát chuẩn VF mà không phát sinh lỗi mới hay làm công sửa xấu hơn `1,2×` bản gốc), và (2) khi mở xác minh trực tiếp trên CVAT **ít nhất 2 box khác** (khác các box đã mở để chẩn đoán ở Vòng 2) ở Vòng 3 đều đạt `OK`, bám đúng điểm LiDAR và ảnh camera, không làm hỏng các box vốn đúng.
  - **Hoàn tác** ngay (loại tệp thử khỏi `ket-qua/`) nếu chỉ số sau sửa xấu đi, phát sinh cờ lỗi mới trên class khác, hoặc khi soi 2 box xác minh thấy box bị lệch khỏi point cloud / đảo hướng sai.
- **Chỉ số trước và sau sửa thực tế của nhóm (lô `lo3` và `lo6`):**
  - Trên **`lo3`**: trước sửa ([batch_report.json](../../ket-qua/batch_report.json)) có `183` box, bị cờ **`L-YAW`** với `cyclist_reverse_ratio = 0,412` (`7/17` cặp lệch `> 135°`) và `median_base_car = -1,719 m`. Sau sửa ([lo3_fixed.json](../../ket-qua/lo3_fixed.json), `76` box), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) **gỡ hoàn toàn cờ `L-YAW`** và đưa `median_base_car` về **`-1,741 m`** (sát chuẩn VF `-1,74 m`). Cách xác minh trên box khác: mở đối chiếu trên point cloud và ảnh camera 2 box khác với tập box chẩn đoán là `s01f33:p1` và `s05f24:p1` (`fix_log.csv` dòng 4).
  - Tương tự trên **`lo6`**: trước sửa bị 2 cờ `L-Z` (`median_base_car = -1,23 m`, `Cyclist = -0,89 m`, `Pedestrian = -0,852 m`) và `L-SIZE` (`Pedestrian = 0,4`); sau sửa ([lo6_fixed.json](../../ket-qua/lo6_fixed.json), `89` box) sạch hoàn toàn cờ (**`L-NONE`**), được `P2` mở xác minh ở Vòng 3 trên 2 box khác là `s01f43:p8` và `s01f43:p14` (`audit_log.csv` dòng 26–27, `code=OK`).

### Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
- Vì ngưỡng QC tối thiểu là **8 box mỗi lô** trong bán kính ngang 50 m (`MIN_QC_PER_LOT = 8`), nếu một lô sau sửa chỉ còn **7 box** đủ điều kiện:
  1. **Kiểm tra QC:** kiểm tra hết toàn bộ **7 box** của lô đó (lệnh `scripts/qc_sample.py draw` sẽ tự lấy hết 7 box này và bù thêm box từ các lô khác cho đủ tổng 60 box).
  2. **Quyết định bắt buộc:** chọn **`Hold`** và **giữ nguyên `Hold` cho tới lúc nộp cuối (`submit-d25`)** — không được đổi phán quyết của lô này trong `verdict_revised.json` — đồng thời điền trường **`root_cause`** hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`).
  3. **Nơi ghi:**
     - Ghi rõ lý do thiếu mẫu vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`).
     - Ghi quyết định `Hold`, nguyên nhân gốc và số liệu mẫu QC thực tế (7 box) vào bảng của **`ket-qua/decision.md`**.

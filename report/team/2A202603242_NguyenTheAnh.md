# Báo cáo cá nhân · Day 25

- **Họ và tên:** Nguyễn Thế Anh (Nhóm trưởng)
- **MSSV:** `2A202603242`
- **Nhóm:** 36 · **Lớp:** L2B
- **Mã vai:** `P1`

---

## 1. Phần việc phụ trách và bằng chứng

Theo phân công trong [TEAM.md](../../TEAM.md), vai `P1` phụ trách điều phối chung, lập kế hoạch & ngân sách, tổng hợp bằng chứng/quyết định cuối, chuẩn bị slide, cùng 3 vòng T4 (`V1: lo1, lo2`, `V2: lo6`, `V3: lo5`):

- **Điều phối & thiết lập repo nhóm:** Quản trị fork public `K5-L2-Day25-NguyenTheAnh-2A202603242-Batch-Audit-Student`, cập nhật [TEAM.md](../../TEAM.md) (mã nhóm `36`, lớp `L2B`, bảng phân công 4 thành viên và chia vòng T4), mở gói `d25-lots.enc` thành 6 lô và khởi tạo task CVAT (`D25-36-lo1`, `D25-36-lo2`, `D25-36-lo6`).
- **T4 · Vòng 1 (Đọc báo cáo script `lo1`, `lo2`):** Đọc [batch_report.json](../../ket-qua/batch_report.json) và [flags.csv](../../ket-qua/flags.csv) (không tốn lượt mở CVAT):
  - `lo1`: script báo cờ **`L-Z`** (`batch_rule_base`) với `median_base_cyclist = -1,183 m` (`n=69`, chuẩn VF `-1,56 m`) và `median_base_pedestrian = -1,140 m` (`n=9`, chuẩn VF `-1,46 m`), trong khi `Car` ở `-1,627 m` (`n=141`).
  - `lo2`: script báo **`L-NONE`** (không có cờ cấp lô), chỉ có các cảnh báo lẻ trong `flags.csv`; bàn giao `P2` kiểm tra chọn lọc thay vì áp phép biến đổi cả lô.
- **T4 · Vòng 2 (Mở box & sửa `lo6`):**
  - Mở kiểm định trực tiếp trên CVAT và ghi 2 lượt `reviewer=P1` trong [audit_log.csv](../../ket-qua/audit_log.csv) (dòng 24–25):
    - `lo6:s01f43:p3` (`Car`, `pp_id 919`): xác nhận lỗi cả lô **`L-Z`** (`E2`, mức `nang`, `z = -0,65` trước sửa; báo cáo cả lô ghi `Car -1,23 m`, `Cyclist -0,89 m`, `Pedestrian -0,852 m`, cao hơn chuẩn VF `0,51–0,67 m`), đã hạ xuống `z = -1,05` trong [lo6_fixed.json](../../ket-qua/lo6_fixed.json).
    - `lo6:s01f43:p5` (`Cyclist`, `pp_id 487`): xác nhận ngược hướng và lơ lửng (`E1`, mức `nang`, `yaw: 3,11 → 0,09`, `z: -0,21 → -0,52`).
  - Hoàn thiện [lo6_fixed.json](../../ket-qua/lo6_fixed.json) (phối hợp cùng `P2`, ghi nhận tại [fix_log.csv](../../ket-qua/fix_log.csv) dòng 6): xử lý từ **`192 → 89` box** (`85` box trong bán kính 50 m; xóa `123` box ma, sửa `60` box, thêm `16` box bị sót); chi phí sửa `82,9` so với `85` nếu vẽ lại từ đầu (tiết kiệm `2,5%`).
  - Sau sửa, [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) ghi **`lo6: L-NONE`** (gỡ sạch cả `L-Z` và `L-SIZE`), và `P2` đã xác minh Vòng 3 trên 2 box độc lập `s01f43:p8` và `s01f43:p14` đều đạt `OK` ([audit_log.csv](../../ket-qua/audit_log.csv) dòng 26–27).
- **T4 · Vòng 3 (Xác minh sau sửa `lo5`):** Tại thời điểm lập báo cáo, `lo5` chưa có `lo5_fixed.json` nên chưa có kết quả xác minh Vòng 3 trên CVAT. Báo cáo script hiện ghi `L-SIZE` trên mẫu nhỏ `Pedestrian` (`inside_ratio_pedestrian = 0,2`, `n=10`), trong khi `Car` đạt `69,1%` (`n=123`) và `Cyclist` đạt `93,9%` (`n=49`). Nhóm vẫn còn dư **`14/40` lượt soi** (`audit_log.csv` mới dùng `26/40`) để hoàn tất kiểm tra `lo5`.
- **Tổng hợp tiến độ nhóm:** Đã chuẩn hóa `lo1_fixed.json` (`94` box) và `lo2_fixed.json` (`143` box) sang định dạng lô chuẩn, chạy lại `batch_checks.py` ([batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)) và tổng hợp [group_report.md](group_report.md) dựa trên bằng chứng thực tế trong `ket-qua/`. Các hạng mục nhóm còn cần hoàn thiện trước khi khóa `lock-d25`/`submit-d25` gồm: `prelabel_report.md`, `audit_plan.md`, bản sửa/xác minh `lo5`, và bộ T6 (`qc.csv`, `decision.md`, `diagnosis.json`) cùng `present.pdf`.

---

## 2. Phiếu cá nhân · Theo dõi quá trình làm bài

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| **T1 · Frame đo mốc đối chiếu** | Chưa hoàn thiện `prelabel_report.md` nên chưa ghi nhận được chi phí đo mốc Day 24 chính thức trong repo. | Chưa có tệp `ket-qua/prelabel_report.md` và bản xuất `local/t1_*.csv` trên nhánh chính. | Bổ sung số liệu đo công sửa thực tế trên 1 frame Day 24 để hoàn thiện `prelabel_report.md`. |
| **Lô của tôi ở vòng 1 (`lo1`, `lo2`)** | `lo1` có dấu hiệu lỗi cả lô `L-Z` (đặc biệt ở `Cyclist`/`Pedestrian`); `lo2` không có lỗi cả lô (`L-NONE`), chỉ có lỗi lẻ. | `batch_report.json` báo `lo1` lệch đáy `Cyclist -1,183 m` (`n=69`), `Pedestrian -1,140 m` (`n=9`), `Car -1,627 m` (`n=141`); `lo2` trả `flag: false` (`L-NONE`). | Bàn giao `P2` mở tối đa 2–3 box đại diện của `lo1` xác nhận `L-Z` và chỉ dọn lỗi lẻ ở `lo2`, tránh biến đổi nhầm cả lô `lo2`. |
| **Lô của tôi ở vòng 2 (`lo6`)** | `lo6` mắc lỗi cả lô `L-Z` nặng trên cả 3 class kèm `L-SIZE` và lượng lớn box ma (`E6`); sau sửa đã sạch cờ (`L-NONE`). | Trước sửa: `Car -1,23 m`, `Cyclist -0,89 m`, `Pedestrian -0,852 m`; soi `s01f43:p3` (`z = -0,65 → -1,05`) và `s01f43:p5` (`yaw 3,11 → 0,09`, `z -0,21 → -0,52`). Sau sửa (`192 → 89` box): `batch_report_sau_sua.json` báo `L-NONE`, `P2` kiểm `s01f43:p8, p14` đạt `OK`. | Giữ `lo6_fixed.json` và đưa vào rút mẫu QC ở T6 (`qc_sample.py`, seed `36`). |
| **Lô của tôi ở vòng 3 (`lo5`)** | Chưa đủ bằng chứng để kết luận `lo5` hỏng cả lô; hiện chưa có bản sửa `lo5_fixed.json` để xác minh Vòng 3. | `batch_report.json` chỉ báo `L-SIZE` do `Pedestrian` có `2/10` box trong Bảng 4.3 (`n=10` khá nhỏ), còn `Car` (`69,1%`, `n=123`) và `Cyclist` (`93,9%`, `n=49`) ở mức bình thường. | Phối hợp `P4` dùng phần ngân sách còn lại (`14/40` lượt) mở 2–3 box `Pedestrian` trên CVAT; nếu không sửa được hoặc bằng chứng mẫu nhỏ mơ hồ thì cân nhắc `Hold`. |
| **Một cảnh báo của script mà tôi cho là nhầm** | Cảnh báo `E2` đơn lẻ ở `lo1`/`lo2` (hoặc `L-SIZE` trên mẫu nhỏ `n=10` của `Pedestrian` ở `lo5`) dễ dẫn tới kết luận oan nếu không xem camera và cỡ mẫu. | Ở `lo1:s01f29:p7` (lệch đáy `0,690 m`) xe đạp nằm trên lề đường cao; ở `lo2:s01f05:p3, p5` điểm rơi vào bụi cây ven đường; ở `lo3`, `L-Z` chỉ bật do `n=7` box `Pedestrian`. | Luôn kiểm tra cỡ mẫu `n` trong `evidence` và đối chiếu ảnh camera 2D trước khi kết luận lỗi cả lô. |
| **Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa** | `lo6:s01f43:p5` (`Cyclist`, `pp_id 487`) — nhìn nhanh tưởng chỉ lệch nhẹ chiều cao giống toàn lô `lo6`, nhưng xem kỹ hướng và cụm điểm thì vừa ngược hướng (`yaw 3,11 → 0,09`) vừa lệch cao độ (`z -0,21 → -0,52`). | Soi kỹ trong CVAT kết hợp ảnh camera cho thấy đầu xe đạp quay ngược `~180°` và đáy box bay cao khỏi mặt đường. | Khi sửa một lô đã có lỗi hệ thống (`L-Z`), vẫn cần kiểm tra đồng thời hướng (`E1`) và box ma (`E6`) trên các box mở mẫu. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:**
- Ban đầu thấy `lo6` có 192 box và script báo `L-Z`, mình dự định chỉ dịch độ cao `z` hàng loạt là đủ để `Release`. Nhưng khi mở CVAT kiểm tra trực tiếp thì thấy ngoài lỗi `L-Z` còn có tới `123` box ma, `60` box lệch vị trí/hướng và `16` vật thể bị bỏ sót (chi phí sửa `82,9` gần bằng `85` nếu vẽ mới từ đầu, chỉ tiết kiệm `2,5%`). Điều này khiến mình đổi cách nhìn: không thể chỉ dựa vào một phép dịch `dz` cho mọi trường hợp mà phải kiểm tra mẫu box trước khi chọn chiến lược sửa. Hiện mình vẫn còn phân vân về quyết định cuối cho `lo4` (`inside_ratio_car` sau sửa tay mới đạt `27,4%`, vẫn còn cờ `L-SIZE`) và `lo5` (chưa mở box xác minh trên CVAT), cần hoàn tất QC T6 để chốt `Release`/`Hold`/`Rework`.

---

## 3. Exit Ticket

### Câu 1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
- **Sự khác nhau:**
  - **Lỗi một box (`E1`–`E8`, `scope=box`)** là sai sót cục bộ, xuất hiện rải rác trên từng đối tượng đơn lẻ (như một box ma ở bụi cây, một xe bị che nên lệch tâm hay nhầm class). Model nào cũng mắc lỗi lẻ; nhóm ghi vào phiếu lỗi nhưng **không** kết luận cả lô hỏng.
  - **Lỗi cả lô (`L-Z`, `L-SIZE`, `L-YAW`, `L-XY`, `L-OTHER`, `scope=lot`)** là sai lệch có tính hệ thống lặp lại theo cùng quy luật trên phần lớn box của một hoặc nhiều class trong lô, làm dịch chuyển rõ rệt chỉ số thống kê của cả lô so với chuẩn VF/Bảng 4.3 và các lô còn lại.
- **Ví dụ có số đo xác minh được:**
  - Mã lỗi cả lô: **`L-Z`** trên **`lo6`**.
  - Số đo xác minh: trong [ket-qua/batch_report.json](../../ket-qua/batch_report.json) (`rule: batch_rule_base`), trung vị độ cao đáy box của cả 3 class trên `lo6` đều cao hơn chuẩn VF từ `0,51` đến `0,67 m`: `Car = -1,23 m` (`n=128`, chuẩn `-1,74 m`), `Cyclist = -0,89 m` (`n=59`, chuẩn `-1,56 m`), `Pedestrian = -0,852 m` (`n=5`, chuẩn `-1,46 m`). Người khác chỉ cần chạy `python src/batch_checks.py data` trên `data/lo6/prelabel.json` và đối chiếu mở box `lo6:s01f43:p3` (`pp_id 919`, `z = -0,65`) sẽ thu lại đúng số đo này.

### Câu 2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
- **Bằng chứng để giữ hay hoàn tác:**
  - **Giữ bản sửa** khi cả hai bằng chứng cùng đạt: (1) chỉ số tổng hợp trong `ket-qua/batch_report_sau_sua.json` cải thiện rõ (gỡ được cờ lỗi cả lô hoặc giảm mạnh sai lệch mà không sinh cờ lỗi mới trên class khác), và (2) mở xác minh trực tiếp trên CVAT **ít nhất 2 box độc lập** (khác những box đã mở ở bước chẩn đoán) đều bám khớp point cloud và ảnh camera (`OK`).
  - **Hoàn tác** ngay nếu chỉ số sau sửa xấu đi, phát sinh lỗi hệ thống mới hoặc các box xác minh bị lệch khỏi vật thể thật.
- **Chỉ số trước/sau sửa và cách xác minh thực tế trên `lo6`:**
  - **Trước sửa ([batch_report.json](../../ket-qua/batch_report.json)):** `lo6` có `192` box, bị đồng thời 2 cờ **`L-Z`** (`median_base_car = -1,23 m`, `Cyclist = -0,89 m`, `Pedestrian = -0,852 m`) và **`L-SIZE`** (`inside_ratio_pedestrian = 0,4`, `Car = 0,531`).
  - **Sau sửa ([lo6_fixed.json](../../ket-qua/lo6_fixed.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)):** còn `89` box (`85` box trong 50 m), **sạch hoàn toàn cờ cấp lô (`L-NONE`)**, chi phí sửa `82,9` so với `85` vẽ từ đầu.
  - **Cách xác minh trên box khác:** ở Vòng 3, thành viên khác (`P2`, không phải người mở chẩn đoán `s01f43:p3, p5`) đã mở kiểm độc lập 2 box khác là **`s01f43:p8`** và **`s01f43:p14`** trên point cloud ([audit_log.csv](../../ket-qua/audit_log.csv) dòng 26–27, `code=OK`) để xác nhận bản sửa không làm hỏng các box đúng.

### Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
- Vì điều kiện QC chuẩn yêu cầu tối thiểu **8 box mỗi lô** trong bán kính ngang 50 m, khi một lô sau sửa chỉ còn **7 box**:
  1. Kiểm tra QC hết toàn bộ **7 box** của lô đó (lệnh `scripts/qc_sample.py draw` sẽ lấy hết 7 box này và tự bù từ lô khác cho đủ tổng 60 box).
  2. Chọn quyết định **`Hold`** và **giữ nguyên `Hold` cho đến lúc nộp (`submit-d25`)**, kèm `root_cause` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`).
  3. **Ghi ở hai nơi:**
     - Trong **`ket-qua/diagnosis.json`**: ghi quyết định `Hold`, `root_cause`, và thêm trường **`qc_shortfall`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`).
     - Trong **`ket-qua/decision.md`**: ghi rõ quyết định `Hold`, seed QC, số mẫu thực tế (7 box) và lý do thiếu mẫu.

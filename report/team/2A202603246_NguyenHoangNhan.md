# Báo cáo cá nhân · Nguyễn Hoàng Nhân (P4)

- **MSSV:** `2A202603246`
- **GitHub:** `Nhan1724`
- **Vai trò:** QC sau sửa, phân công lượt kiểm, `qc.csv`, `decision.md` và đối chiếu quyết định.

> Báo cáo này chỉ dùng bằng chứng đã có trong repository sau khi pull từ `origin/main`. Tại thời điểm hoàn thiện, nhóm mới có artifacts của P2; chưa có `qc.csv`, `decision.md`, `diagnosis.json`, `audit_plan.md` hoặc các file fixed của lo1–lo5. Vì vậy các kết luận chưa có bằng chứng CVAT được ghi là **chưa xác nhận**, không tự suy đoán.

## Phân công T4 của P4

- **Vòng 1:** đọc báo cáo script của `lo6`.
- **Vòng 2:** mở box và tham gia sửa `lo5`.
- **Vòng 3:** xác minh sau sửa `lo3` và `lo4`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu/bằng chứng đã thấy | Cần làm tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Chưa thể kết luận | Chưa có `prelabel_report.md` trong nhánh sau pull | Ghi frame, số box, chi phí từ kết quả Day 24 thật |
| Vòng 1 · `lo6` | Sau sửa không còn cờ cấp lô trong report hiện có | `batch_report_sau_sua.json` của `lo6` là `L-NONE`; `lo6_fixed.json` có 6 frame, 89 box trong bán kính 50 m theo audit của P2 | Mở các box mẫu trong CVAT và ghi reviewer P4 vào `audit_log.csv`; không dùng riêng report để thay QC |
| Vòng 2 · `lo5` | Chưa có bằng chứng để giữ/hoàn tác phép sửa | Report trước/sau hiện vẫn ghi `L-SIZE` với `inside_ratio_car=0,691`, `n_car=123`, `inside_ratio_pedestrian=0,2`, `n_pedestrian=10` | Cần nhận `lo5_fixed.json`, mở box cảnh báo và ít nhất 2 box độc lập; nếu cờ còn lặp thì Rework/Hold theo bằng chứng |
| Vòng 3 · `lo3`, `lo4` | Chưa xác minh sau sửa | `lo3` có `L-Z` (Cyclist -1,183 m, n=69) và `L-YAW` (7/17 cặp ngược hướng); `lo4` có `L-Z` và `L-SIZE` (Car inside ratio 0) | Cần các file fixed, batch report sau sửa và mẫu CVAT trước khi quyết định |
| Cảnh báo script có thể nhầm | E2 của `lo1` và `lo2` có thể là mặt đường cục bộ/lề đường, chưa đủ để kết luận lỗi lô | P2 ghi `lo1/s01f29:p7` có 95 điểm, lệch đáy 0,690 m nhưng camera phù hợp xe đạp ở lề; `lo2/s01f05:p3` và `p5` chiếu vào cây/bụi | Đối chiếu camera và ghi mức lỗi đầy đủ trong audit log |
| Box định giữ nhưng phải sửa | Chưa có ví dụ P4 hợp lệ | Không tự nhận các box P2 đã xem là box của P4 | Chỉ ghi sau khi trực tiếp mở CVAT và có frame/box, mã E1–E8, before/after |

## Kiểm soát QC P4

QC phải lấy mẫu sau sửa, tối thiểu 60 box hợp lệ và tối thiểu 8 box mỗi lô trong bán kính ngang 50 m. P4 sẽ dùng seed `36`, giữ nguyên `lot_sha256`, điền reviewer `P4`, rồi chạy `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`.

Hiện chưa thể tạo `qc.csv` hợp lệ vì thiếu file cuối của lo1–lo5 và các `prelabel.json` thật; không lấy bản mô phỏng trước đó làm bằng chứng.

## Exit ticket

1. Lỗi cả lô là xu hướng lặp trên nhiều box cùng class/lô; lỗi một box chỉ là ngoại lệ cần mở kiểm. Ví dụ `lo3` có 7/17 cặp Cyclist–Car lệch hướng trên 135° (`cyclist_reverse_ratio=0,412`), nhưng vẫn phải kiểm camera trước khi gọi `L-YAW` là lỗi cả lô.
2. Giữ phép sửa khi batch report sau sửa giảm cảnh báo và ít nhất hai box ngoài box đã sửa xác nhận cùng hướng cải thiện, không sinh lỗi mới. Chi phí `lo6` đã ghi là 82,9 so với 85 vẽ lại, nhưng chỉ số chi phí không thay thế QC hình học.
3. Nếu sau sửa chỉ còn 7 box đủ điều kiện QC, chọn **Hold**, ghi `qc_shortfall` trong `diagnosis.json`, đồng thời ghi seed, số mẫu và lý do trong `decision.md`.


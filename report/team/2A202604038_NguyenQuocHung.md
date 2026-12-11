# Báo cáo cá nhân · Nguyễn Quốc Hưng

- MSSV: `2A202604038`
- Mã vai: `P2`

## Phần việc và bằng chứng

- Hoàn thiện `src/batch_checks.py` với kiểm tra kích thước, đáy hộp, điểm LiDAR và tín hiệu yaw theo lô; bổ sung cảnh báo Cyclist có hướng ngược Car gần nhất trong phạm vi 8 m khi có ít nhất 5 cặp.
- Báo cáo đầu vào ghi nhận `lo3` có 7/17 cặp Cyclist–Car lệch hướng trên 135° (0,412); đây là tín hiệu cần kiểm tra camera, không phải kết luận tự động.
- Trong `lo1`, `p7` ở `s01f29` có 95 điểm và đáy hộp cao hơn ước lượng mặt đường 0,690 m. Chiếu điểm vào camera cho thấy đối tượng ở lề đường; chưa sửa vì lề có thể cao hơn mặt đường.
- Trong `lo2`, `p3` ở `s01f05` có 23 điểm và chênh đáy–mặt đường 0,759 m; `p5` có 12 điểm, cao 1,174 m và chênh đáy–mặt đường 1,144 m. Camera chiếu các điểm vào vùng cây/bụi; chưa xác nhận rõ vật thể nên giữ nguyên cả hai. Ba lượt mở được ghi trong `ket-qua/audit_log.csv`.
- Với `lo6`, báo cáo sau sửa không còn cờ cấp lô. Hai box `s01f43:p8` và `p14` được kiểm tra lại trong CVAT và ghi ở `ket-qua/fix_log.csv`.
- Kiểm tra CVAT/nhật ký không đồng nghĩa đã hoàn tất QC nhóm; `audit_plan.md` còn thiếu nên checkpoint audit chưa qua.

## Phiếu cá nhân

| Phần | Kết luận và dấu hiệu |
| --- | --- |
| T1 · Frame đo mốc đối chiếu | Không có `prelabel_report.md` hoặc ghi chú T1 trong các tệp hiện có; chưa thể xác nhận frame đo mốc. |
| Vòng 1 · `lo3`, `lo4` | Script báo `lo3`: L-Z và L-YAW; `lo4`: L-Z và L-SIZE. Đây là cờ lô, cần xác minh mẫu box bằng camera. |
| Vòng 2 · `lo1`, `lo2` | Đã xem tín hiệu E2 của `lo1/p7` và `lo2/p3`, cùng E2/E3 của `lo2/p5`; chưa sửa vì điểm camera rơi vào vùng lề/cây bụi và chưa xác định được hình hộp đích. |
| Vòng 3 · `lo5`, `lo6` | Báo cáo sau sửa còn L-SIZE ở `lo5`; `lo6` không còn cờ cấp lô. Chỉ có kiểm tra lại hai box lo6 được ghi nhận, không đủ bằng chứng để kết luận QC toàn lô. |
| Cảnh báo script có thể nhầm | E2 dựa trên mặt đường cục bộ có thể gắn cờ box trên lề cao; cần đối chiếu view bên/camera trước khi sửa. |
| Box dự định giữ nhưng sau xem phải sửa | Chưa có một ví dụ cá nhân được ghi đủ trước/sau và nguyên nhân; không tự gán box lo6 là quyết định cá nhân. |

## Exit ticket

1. Cờ cả lô tóm tắt xu hướng của nhiều box; E2 chỉ chỉ ra một box cần xem. Ví dụ `lo1` có median đáy Cyclist `-1.183 m` trên 69 box so với mốc `-1.56 m`, nên L-Z là tín hiệu theo lô; một box E2 riêng không đủ kết luận cả lô lỗi.
2. Với `lo6`, chi phí sửa đo được là `82.9` so với `85` nếu vẽ lại từ đầu, tiết kiệm khoảng `2.5%`. Giữ bản sửa cần đối chiếu box đã lưu với point cloud; hai box được kiểm tra lại là `s01f43:p8` và `p14`. Chỉ số chi phí không thay thế QC mẫu ở các box khác.
3. Nếu sau sửa một lô chỉ còn 7 box đủ điều kiện QC, chọn **Hold**; ghi `qc_shortfall` cùng số box còn lại trong `diagnosis.json` và giữ quyết định Hold đến lúc nộp.

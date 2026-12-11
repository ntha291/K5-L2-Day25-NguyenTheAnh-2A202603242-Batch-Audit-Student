# Ghi chú script · Nhóm 36

1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào:
   - Độ cao đáy `z-h/2`: cảnh báo `L-Z` khi trung vị của một class có đủ 5 box lệch chuẩn tham chiếu VF hơn 0,25 m.
   - Kích thước: cảnh báo `L-SIZE` khi tỷ lệ box nằm trong biên Table 4.3 của một class có đủ 5 box nhỏ hơn 50%. Quy tắc này phát hiện lo4: Car chỉ có 0/135 box trong biên.
   - Vị trí điểm LiDAR: quy tắc box `E2` so độ cao đáy với mặt đất quanh box; `E6` cờ box có ít hơn 5 điểm bên trong. Quy tắc cả lô `L-XY` cờ nếu hơn 50% box có ít điểm bên trong.
   - `L-YAW` kiểm tra Car/Truck/Bus có nhiều hơn ít nhất 4 điểm trong footprint đổi `l/w` không (cờ nếu tỷ lệ vượt 40%), và tỷ lệ Cyclist lệch yaw >135° so với Car gần nhất trong 8 m (cần ít nhất 5 cặp, cờ nếu tỷ lệ vượt 40%).
   - Báo cáo trước sửa: lo1 `L-Z`; lo3 `L-Z` và `L-YAW`; lo4 `L-Z` và `L-SIZE`; lo5 `L-SIZE`; lo6 `L-Z` và `L-SIZE`; lo2 không có cờ lot-level. Sau sửa lo6, báo cáo vẫn cảnh báo lo1, lo3, lo4 và lo5.

2. Cảnh báo nhầm đã thấy (batch nào, vì sao):
   - Có thể nhầm `E6` ở box xa hoặc bị che khuất: rule_points chỉ đếm điểm trong footprint nên ít điểm không chắc là box ma.
   - `L-SIZE` ở lo5 lấy Pedestrian là 0,20 tỷ lệ trong biên (n=10); đây có thể là sai kích thước của một class nhỏ nên cần kiểm CVAT trước kết luận cả lô.
   - `L-YAW` ở lo3 là dấu hiệu cần kiểm tra, không phải kết luận: 7/17 Cyclist có Car gần nhất lệch yaw >135° (0,412). Car gần nhất có thể ở chiều lưu thông ngược lại.
   - `L-Z` chỉ so trung vị theo class với giá trị VF mà chưa dùng ground LiDAR để bác bỏ từng class; lo1 Cyclist trung vị base -1,183 m và Pedestrian -1,140 m; lo6 các class đều cao hơn chuẩn, nhưng vẫn cần mở box xác nhận.

3. Thứ script không bắt được và cách nhóm bù bằng cách mở box:
   - Script không xác nhận vật có thật hay vật bị che; T4 sẽ mở box theo lý do, ghi `opened=Y`, và xem tối thiểu box xác minh sau sửa.
   - Tỷ lệ yaw chỉ là tín hiệu hình học; cần mở CVAT và đối chiếu camera ít nhất 2 lần để xác nhận Cyclist thực sự quay ngược, không phải Car ở làn đối diện.
   - Thiếu box cho vật có thật (`E5`) chỉ có thể phát hiện bằng quan sát box, frame và ảnh camera, nên script không tự khẳng định.
   - Những lô không có cờ lot-level (đặc biệt lo2) vẫn phải được mở mẫu có lý do để kiểm box lẻ và không lấy kết quả script làm phán quyết duy nhất.

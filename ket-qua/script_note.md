# Ghi chú script · Nhóm 36

1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào:
   - Độ cao đáy `z-h/2`: cảnh báo `L-Z` khi trung vị của một class có đủ 5 box lệch chuẩn tham chiếu VF hơn 0,25 m.
   - Kích thước: cảnh báo `L-SIZE` khi tỷ lệ box nằm trong biên Table 4.3 của một class có đủ 5 box nhỏ hơn 50%. Quy tắc này phát hiện lo4: Car chỉ có 0/135 box trong biên.
   - Vị trí điểm LiDAR: quy tắc box `E2` so độ cao đáy với mặt đất quanh box; `E6` cờ box có ít hơn 5 điểm bên trong. Quy tắc cả lô `L-XY` cờ nếu hơn 50% box có ít điểm bên trong.
   - `L-YAW` hiện chỉ so số điểm bên trong footprint gốc với footprint đổi `l/w` cho Car/Truck/Bus; cờ nếu hơn 40% box xe có footprint đổi chiều chứa nhiều hơn ít nhất 4 điểm. Quy tắc hiện chưa kiểm tra Cyclist quay ngược so với Car gần nhất trong 8 m.
   - Script đã chạy đủ 6 lô và tạo `batch_report.json` cùng `flags.csv`. Các cảnh báo hiện có: lo1 và lo3 `L-Z`; lo4 `L-Z` và `L-SIZE`; lo5 `L-SIZE`; lo6 `L-Z` và `L-SIZE`. lo2 không có cảnh báo lot-level.

2. Cảnh báo nhầm đã thấy (batch nào, vì sao):
   - Có thể nhầm `E6` ở box xa hoặc bị che khuất: rule_points chỉ đếm điểm trong footprint nên ít điểm không chắc là box ma.
   - `L-SIZE` ở lo5 lấy Pedestrian là 0,20 tỷ lệ trong biên (n=10); đây có thể là sai kích thước của một class nhỏ nên cần kiểm CVAT trước kết luận cả lô.
   - `L-Z` chỉ so trung vị theo class với giá trị VF mà chưa dùng ground LiDAR để bác bỏ từng class; lo1 Cyclist trung vị base -1,183 m và Pedestrian -1,140 m; lo6 các class đều cao hơn chuẩn, nhưng vẫn cần mở box xác nhận.

3. Thứ script không bắt được và cách nhóm bù bằng cách mở box:
   - Script không xác nhận vật có thật hay vật bị che; T4 sẽ mở box theo lý do, ghi `opened=Y`, và xem tối thiểu box xác minh sau sửa.
   - Cyclist quay ngược và lệch yaw so với Car gần nhất trong 8 m hiện chưa được script đo; cần mở CVAT và đối chiếu camera ít nhất 2 lần như hướng dẫn. Không có cờ `L-YAW` trong báo cáo hiện tại nên chưa thể kết luận chỉ số này ổn.
   - Thiếu box cho vật có thật (`E5`) chỉ có thể phát hiện bằng quan sát box, frame và ảnh camera, nên script không tự khẳng định.
   - Những lô không có cờ lot-level (đặc biệt lo2) vẫn phải được mở mẫu có lý do để kiểm box lẻ và không lấy kết quả script làm phán quyết duy nhất.

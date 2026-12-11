# TEAM · Day 25

- Mã nhóm: 36
- Lớp: L2B

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| | Nguyễn Thế Anh (nhóm trưởng) | P1 | Điều phối; kế hoạch và ngân sách; tổng hợp bằng chứng, quyết định cuối; nhắc giờ và chuẩn bị slide |
| 2A202604038 | Nguyễn Quốc Hưng | P2 | Phụ trách `src/batch_checks.py`, chạy báo cáo trước/sau sửa và ghi chú script |
| | Đàm Trần Minh Quang | P3 | Nhật ký audit/sửa, theo dõi ngân sách; báo cáo lỗi model và ít nhất 3 phiếu lỗi |
| | Nguyễn Hoàng Nhân | P4 | Phụ trách QC, phân công lượt kiểm, hoàn thiện `qc.csv` và phối hợp đối chiếu quyết định |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | Nguyễn Thế Anh (P1) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | Nguyễn Quốc Hưng (P2) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Đàm Trần Minh Quang (P3) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | Nguyễn Hoàng Nhân (P4) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | Không áp dụng (nhóm 4 người; P1 kiêm điều phối và slide) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

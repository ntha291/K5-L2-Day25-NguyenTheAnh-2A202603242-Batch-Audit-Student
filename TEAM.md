# TEAM · Day 25

- Mã nhóm: 36
- Lớp: L2B

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603242 | Nguyễn Thế Anh (nhóm trưởng) | P1 | Điều phối; kế hoạch & ngân sách (`audit_plan.md`); tổng hợp bằng chứng, quyết định cuối; nhắc giờ & slide. T4: V1 đọc báo cáo `lo1, lo2` · V2 mở box & sửa `lo6` · V3 xác minh `lo5` |
| 2A202604038 | Nguyễn Quốc Hưng | P2 | Phụ trách `src/batch_checks.py`, `fix_lot.py`, chạy báo cáo trước/sau sửa và `script_note.md`. T4: V1 đọc báo cáo `lo3, lo4` · V2 mở box & sửa `lo1, lo2` · V3 xác minh `lo6` |
| 2A202603336 | Đàm Trần Minh Quang | P3 | Nhật ký mở box/sửa (`audit_log.csv`, `fix_log.csv`), theo dõi ngân sách 40 lượt; `model_defect_report.md` và ≥ 3 phiếu lỗi. T4: V1 đọc báo cáo `lo5` · V2 mở box & sửa `lo3, lo4` · V3 xác minh `lo1, lo2` |
| 2A202603246 | Nguyễn Hoàng Nhân | P4 | Phụ trách QC (≥ 60 box), phân công lượt kiểm, hoàn thiện `qc.csv`, `decision.md` và đối chiếu quyết định. T4: V1 đọc báo cáo `lo6` · V2 mở box & sửa `lo5` · V3 xác minh `lo3, lo4` |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người (áp dụng cho nhóm 36)**

| Vòng | P1 (Nguyễn Thế Anh) | P2 (Nguyễn Quốc Hưng) | P3 (Đàm Trần Minh Quang) | P4 (Nguyễn Hoàng Nhân) |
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

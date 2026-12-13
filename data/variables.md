# Từ điển biến tạo tại máy

Bảng dưới mô tả đủ 29 cột của `data/raw/du_lieu_phan_tich.csv`. Mỗi dòng ứng với một người thuộc khung DEMO. Chỉ hàng có `eligible=1` tham gia phân tích bù thiếu. Chỉ hàng có `complete=1` tham gia hồi quy chính. Mẫu ngoài miền vẫn giúp xác định cấu trúc khảo sát.

| Cột | Nguồn hoặc công thức | Kiểu, đơn vị và giá trị |
|---|---|---|
| SEQN | DEMO | Mã ghép duy nhất, chỉ dùng nội bộ |
| WTMECPRP | DEMO | Trọng số khám liên tục, chọn > 0 |
| SDMVSTRA | DEMO | Mã tầng công khai |
| SDMVPSU | DEMO | Mã cụm lồng trong tầng |
| age | RIDAGEYR | Tuổi nguyên, phân tích từ 20, 80 đại diện 80 trở lên |
| wd | SLQ310 trừ SLQ300 theo modulo 24 giờ | Giờ ngủ ngày làm việc, từ 3 đến dưới 14 |
| we | SLQ330 trừ SLQ320 theo modulo 24 giờ | Giờ ngủ ngày nghỉ, từ 3 đến dưới 14 |
| wcs | we − wd | Giờ, liên tục từ trên −11 đến dưới 11 |
| sjl | Khoảng cách ngắn nhất giữa hai điểm giữa giấc ngủ | Giờ, liên tục từ 0 đến 12 |
| wcs_cat | wcs | neg <0, ref từ 0 đến <1, mid từ 1 đến <2, high ≥2 giờ |
| wd_cat | wd | lt6 <6, 6to7 từ 6 đến <7, 7to8 từ 7 đến <8, ge8 ≥8 giờ |
| stroke | MCQ160F | Tiền sử đột quỵ, 1 có, 0 không |
| htn | BPQ020 | Từng được thông báo tăng huyết áp, 1 có, 0 không |
| diabetes | DIQ010 | 1 có, 0 không hoặc giáp ranh (mã 3) |
| female | RIAGENDR | 1 nữ, 0 nam theo mã khảo sát |
| race | RIDRETH1 | 1 Mỹ gốc Mexico, 2 Hispanic khác, 3 da trắng không Hispanic, 4 da đen không Hispanic, 5 nhóm khác hoặc đa chủng tộc |
| edu | DMDEDUC2 | 1 dưới THPT, 2 THPT hoặc tương đương, 3 trên THPT |
| pir | INDFMPIR | Tỷ số thu nhập gia đình trên ngưỡng nghèo, 0–5, chặn trên 5 |
| employed | OCD150 | 1 có việc (mã 1–2), 0 còn lại (3–4) |
| smoke | SMQ020 | Từng hút ít nhất 100 điếu, 1 có, 0 không |
| alcohol | ALQ111 | Từng uống ít nhất một đồ uống có cồn, 1 có, 0 không |
| active | PAQ605, 620, 635, 650 và 665 | 1 nếu bất kỳ câu nào có, 0 nếu cả năm đều không, còn lại thiếu |
| bmi | BMXBMI | Chỉ số khối cơ thể, kg/m², >0 |
| snore | SLQ030 | Ngáy, 1 nếu mã 2 hoặc 3, 0 nếu mã 0 hoặc 1 |
| apnea | SLQ040 | Dấu hiệu ngừng thở tự báo cáo, cùng cách chia với ngáy |
| SLD012 | SLQ | Thời lượng ngày làm việc làm tròn nửa giờ, giữ 3–13,5 giờ |
| SLD013 | SLQ | Thời lượng ngày nghỉ làm tròn nửa giờ, giữ 3–13,5 giờ |
| eligible | Qua các bước đến giới hạn giờ | 1 đạt, 0 loại |
| complete | eligible và đủ 11 biến điều chỉnh bổ sung | 1 đủ, 0 còn lại |

Câu có/không thông thường dùng 1 có, 2 không ở nguồn. Từ chối, không biết và ngoài miền mã hợp lệ được đặt thiếu theo từng câu. Với giờ ngủ, xử lý riêng mã 77777 và 99999. Nhóm so sánh trong hồi quy là ref, 7to8, race 3 và edu 2. Biến nhị phân có mốc 0.

Xem [mã hóa chi tiết](../notebooks/python/clean.py), [từ điển bảng đã tổng hợp](data_dictionary.csv) và [sổ mã giấc ngủ](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_SLQ.htm).

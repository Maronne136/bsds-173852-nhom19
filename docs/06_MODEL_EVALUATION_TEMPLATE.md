# 06. Đánh giá kết quả và mô hình

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

Ước lượng chính từ [bảng hệ số](../reports/tables/he_so_day_du.csv) và [Wald](../reports/tables/wald.csv). M2 có OR 0,59 (KTC 95% 0,32–1,12) khi so 1 đến dưới 2 giờ với 0 đến dưới 1 giờ. Wald F(3,25) = 1,201, p = 0,330. Tất cả KTC của ba nhóm WCS đều chứa 1.

Đánh giá bổ sung chia 49 cụm thành năm phần, giữ người cùng cụm trong một phần. Mỗi lần khớp tính lại nút spline từ phần huấn luyện. Trên xác suất ngoài phần khớp, AUC có trọng số 0,814 (0,787–0,841), điểm Brier 0,0322 (0,0275–0,0367). AUC phản ánh toàn mô hình. Chưa đánh giá mức tăng AUC khi thêm WCS. Không đặt ngưỡng phân loại nên không tính độ nhạy, độ đặc hiệu hay giá trị dự báo theo ngưỡng.

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

OR theo phương sai thiết kế. Với AUC và Brier, dùng phân vị 2,5% và 97,5% từ 500 mẫu bootstrap phân tầng. Trong tầng có m cụm, rút m−1 cụm có hoàn lại, nhân số lần chọn với m/(m−1). Cố định xác suất ngoài phần khớp, vì vậy khoảng này chưa phản ánh biến động do chia lại mẫu và khớp lại hệ số. [Bảng đầy đủ](../reports/tables/validation.csv).

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

Ba mô hình hội tụ. M2 hạng 23, các nút tuổi 25, 48 và 72. VIF cao nhất 1,70. Tương quan WCS với SJL là 0,405. Nhóm mid chỉ có 27 ca, nên độ chính xác hạn chế. Đổi sang 3 bậc tự do làm KTC rộng thành 0,22–1,57. [Hình OR](../reports/figures/forest.png) và [chẩn đoán](../reports/tables/chan_doan.csv).

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

Chia năm nhóm theo phân vị số người của xác suất ngoài phần khớp. Nhóm thấp nhất dự tính 0,16%, quan sát 0,40%. Nhóm cao nhất dự tính 13,93%, quan sát 12,89%. Sai lệch hai đầu cần lưu ý. [Đồ thị](../reports/figures/hieu_chuan.png) và [giá trị từng nhóm](../reports/tables/calibration.csv). Các thanh sai số là KTC cho tỷ lệ quan sát. Chưa kiểm định ngoài NHANES.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

Dùng sai như công cụ sàng lọc có thể làm bỏ qua người từng đột quỵ hoặc gây lo lắng, đánh giá thừa. Cần xác minh bệnh sử bằng nguồn lâm sàng. Không áp dụng mô hình vào quyết định điều trị.

**Giới hạn** (phạm vi không được suy rộng)

Cắt ngang, tự báo cáo, có thể đảo chiều liên hệ. AUC thấp hơn ở nhóm lớn tuổi. Các nhóm có cấu trúc tuổi và tỷ lệ nền khác nhau. Không suy rộng trực tiếp cho người Việt Nam hoặc dự đoán đột quỵ tương lai.

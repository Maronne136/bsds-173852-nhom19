# 05. Kế hoạch phân tích thống kê (SAP)

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

stroke là tiền sử đột quỵ nhị phân, mã 1 có và 0 không. Đơn vị phân tích là người. Đây là kế hoạch tái phân tích lập khi đã có bản nghiên cứu cũ. Không phải đăng ký trước nghiên cứu.

**Biến giải thích và gây nhiễu** (lý do chọn)

Biến quan tâm là wcs_cat. Thời lượng ngày làm việc và SJL tách thay đổi về độ dài và thời điểm ngủ. Tuổi, giới, nhóm chủng tộc/dân tộc, học vấn, tỷ số thu nhập, việc làm, hút thuốc, rượu bia, vận động và BMI có thể liên quan cả lịch ngủ lẫn tiền sử bệnh. Tăng huyết áp và đái tháo đường có thể nằm trên đường tác động hoặc có từ trước nên chỉ thêm ở M3. Thứ tự thời gian chưa xác định.

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

Dùng cùng mẫu đủ dữ liệu cho ba mô hình. M1 gồm WCS, nhóm thời lượng ngày làm việc và các biến nền. M2 thêm SJL là mô hình chính. M3 thêm tăng huyết áp và đái tháo đường. Tên mô hình trong bảng R khác các mốc học phần.

Dùng trọng số khám WTMECPRP vì có BMI đo tại trung tâm khám. Lập thiết kế toàn mẫu khám với SDMVSTRA và SDMVPSU lồng tầng, sau đó chọn miền. Hồi quy logistic survey::svyglm với quasibinomial và liên kết logit. Dùng tuyến tính hóa Taylor, KTC 95% theo phân phối t với 49 cụm − 24 tầng = 25 bậc tự do, Wald F chung ba hệ số WCS. OR = exp(β) là tỷ số odds hiện mắc, không phải tỷ số nguy cơ.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

Giả định cụm độc lập giữa các đơn vị lấy mẫu sơ cấp theo thiết kế. Không giả định cá nhân trong cùng cụm độc lập. Kiểm tra hội tụ, hệ số hữu hạn, hạng ma trận, số ca từng nhóm và VIF. Dùng spline tự nhiên của tuổi ở phân vị có trọng số 10%, 50% và 90%. BMI, SJL và thu nhập vào tuyến tính trên thang logit, còn nguy cơ sai dạng hàm. Hồi quy logistic không đòi hỏi kết cục phân phối chuẩn hoặc phương sai đồng nhất.

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

Cỡ mẫu do chu kỳ khảo sát cố định. Báo cáo độ chính xác thực qua KTC, không tính lực hậu nghiệm từ OR quan sát. Để minh họa cho một nghiên cứu mới, đặt α = 0,05 hai phía, lực 80%, tỷ lệ nền giả định 5% và OR kịch bản 0,60 từ mức tương phản của Fei và cs. Nhóm đối chiếu của bài đó khác với nghiên cứu này.

Với hai nhóm độc lập bằng nhau, p₁ = 0,60 × 0,05 / (0,95 + 0,60 × 0,05) = 0,03061. Đặt m = (p₀ + p₁)/2. Công thức xấp xỉ chuẩn n = [(1,960√(2m(1−m)) + 0,842√(p₀(1−p₀)+p₁(1−p₁)))/(p₀−p₁)]² cho khoảng 1.615 người mỗi nhóm. Đây là minh họa chưa điều chỉnh cụm, trọng số, thiếu dữ liệu hay kiểm định chung ba hệ số. Không dùng con số này để khẳng định mẫu thực đủ lực.

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

Giữ người có việc làm, thu hẹp thời lượng còn 4–12 giờ, dùng SLD012/013 thay mốc giờ, thay điểm cắt WCS, hoặc thêm ngáy và ngừng thở trên cùng miền có thông tin. So 25 với 3 bậc tự do phần dư. Nếu mô hình không hội tụ, dừng và báo lỗi, kiểm tra ô thưa trước khi thay đổi.

Dùng 30 bộ bù, 5 vòng, ghép trung bình dự đoán (PMM) cho biến điều chỉnh thiếu. Đưa kết cục, WCS, SJL, biến nền, mã cụm lồng tầng và log trọng số vào hệ bù. Gộp hệ số theo Rubin, kiểm định chung D1. So trung bình các chuỗi ở từng vòng và kiểm tra miền giá trị. Năm vòng chưa chứng minh hội tụ.

**Đa so sánh** (cách kiểm soát)

Chỉ Wald chung WCS trong M2 là kiểm định chính. Các OR riêng, so sánh nhóm, kiểm định mô tả, phân tích độ nhạy và đánh giá ngoài phần khớp mang tính bổ sung. Không chọn nhóm theo p nhỏ nhất. KTC từng hệ số là KTC biên, không có bảo đảm bao phủ đồng thời.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

13/12/2026. Giữ bảng kết quả và cấu trúc mô hình ban đầu để đối chiếu. Thay đầu vào Excel bằng XPT và ghi quy tắc xử lý số 0. Bổ sung kiểm tra phân biệt và hiệu chuẩn theo cụm sau khi đã biết kết quả chính. Không có bằng chứng rằng SAP được khóa hoặc giảng viên duyệt trước lần phân tích ban đầu.

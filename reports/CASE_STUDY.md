# Tình huống thảo luận · Ngủ bù và tiền sử đột quỵ

Một nhóm sinh viên quan sát thấy tỷ lệ có trọng số ở nhóm ngủ thêm 1 đến dưới 2 giờ là 1,36%. Nhóm ngủ thêm 0 đến dưới 1 giờ có tỷ lệ 4,96%. Có thể kết luận ngủ thêm giúp phòng đột quỵ không?

## Dữ liệu để thảo luận

Dùng [số người và số ca](../data/processed/wcs.csv), [tuổi và tỷ lệ có trọng số](tables/mo_ta.csv) cùng [ước lượng đã hiệu chỉnh](tables/he_so_day_du.csv). Đây là bảng tổng hợp từ [NHANES 2017–3/2020](../data/manifest.yml), chỉ dùng cho mục đích phân tích và báo cáo thống kê.

## Câu hỏi

1. Vì sao chia số ca cho số người trong từng nhóm không thu được các tỷ lệ trên?
2. Nhóm nào lớn tuổi hơn? Chênh lệch tuổi ảnh hưởng thế nào đến cách so sánh?
3. OR 0,59 có KTC 95% từ 0,32 đến 1,12. Kết quả này cho phép kết luận gì? Kiểm định Wald chung trả lời câu hỏi nào?

## Gợi ý giải

Trong [notebook 02](../notebooks/02_eda.ipynb), dùng trọng số khám cho tỷ lệ và tuổi trung bình. Nhóm tham chiếu trung bình 53,3 tuổi, cao hơn khoảng 8 tuổi so với nhóm ngủ thêm 1 đến dưới 2 giờ. So sánh tỷ lệ thô chưa tính đến khác biệt này.

Trong [notebook 03](../notebooks/03_inference.ipynb), đối chiếu khoảng tin cậy của từng OR với mốc 1. [Kiểm định chung](tables/wald.csv) của mô hình 2 cho p = 0,330. Chưa đủ bằng chứng về khác biệt giữa bốn nhóm sau hiệu chỉnh. Khảo sát đo lịch ngủ hiện tại và hỏi về tiền sử, nên chưa xác định được giấc ngủ trước khi xảy ra đột quỵ.

## Câu hỏi mở

Một nghiên cứu theo dõi cần thu thập thêm thông tin gì để xác định thứ tự thời gian giữa thay đổi giấc ngủ và lần đột quỵ đầu tiên?

# Ngủ bù cuối tuần và tiền sử đột quỵ ở người trưởng thành

**Nghiên cứu cắt ngang từ NHANES 2017 đến tháng 3/2020**
Lớp 173852 · Nhóm 19 · Thống kê và Khoa học dữ liệu y sinh

## Tóm tắt

Trong 6.661 người từ 20 tuổi có đủ dữ liệu, 323 người cho biết từng được chẩn đoán đột quỵ. Tỷ lệ có trọng số ở người ngủ thêm từ 1 đến dưới 2 giờ vào ngày nghỉ là 1,36%, thấp hơn mức 4,96% ở người ngủ thêm từ 0 đến dưới 1 giờ. Hai nhóm cũng chênh nhau hơn 8 tuổi về tuổi trung bình. Sau hiệu chỉnh, tỷ số chênh (OR) là 0,59 với khoảng tin cậy (KTC) 95% từ 0,32 đến 1,12. Kiểm định chung cho bốn nhóm cho p = 0,330. Chưa đủ bằng chứng về sự khác biệt sau hiệu chỉnh. Không thể xác định lịch ngủ hiện tại có trước lần đột quỵ hay không.

## Đặt vấn đề

Một người có thể ngủ thêm một giờ vào cuối tuần bằng cách dậy muộn hơn một giờ hoặc bằng cách đi ngủ sớm và dậy muộn mỗi phía 30 phút. Trong trường hợp đầu, điểm giữa giấc ngủ dịch 30 phút. Trong trường hợp sau, điểm giữa không đổi. Vì vậy, số giờ ngủ bù (WCS) và độ lệch điểm giữa giấc ngủ (SJL) mô tả hai khía cạnh khác nhau của cùng lịch ngủ.

Porcacchia và cộng sự khảo sát nhiều khía cạnh giấc ngủ, trong đó có SJL [1]. Hai nghiên cứu về WCS dùng nhóm tham chiếu khác nhau. Fei và cộng sự gộp người không ngủ thêm với người ngủ ít hơn [2]. Jian và cộng sự lấy riêng người ngủ ít hơn làm chuẩn [3]. Khác biệt về tham chiếu và quần thể làm cho các OR khó so sánh trực tiếp.

Nghiên cứu này xét liệu odds có tiền sử đột quỵ có khác giữa bốn nhóm WCS sau khi xét thời lượng ngủ ngày thường, SJL và các yếu tố nền hay không.

## Phương pháp

### Nguồn dữ liệu và mẫu

Nhóm sử dụng 10 bảng công khai từ [NHANES trước đại dịch](https://wwwn.cdc.gov/nchs/nhanes/search/DataPage.aspx?Cycle=2017-2020). Các bảng được ghép theo SEQN. Trọng số khám WTMECPRP được dùng vì mô hình có BMI đo tại trung tâm khám. Thiết kế gồm 24 tầng và 49 cụm, tạo trên mẫu khám trước khi chọn miền phân tích.

| Điều kiện áp dụng tuần tự | Số người còn lại | Loại ở bước này |
|---|---:|---:|
| Toàn bộ khung nhân khẩu học | 15.560 | 0 |
| Trọng số khám dương, đủ tầng và cụm | 14.300 | 1.260 |
| Từ 20 tuổi | 8.544 | 5.756 |
| Có câu trả lời về đột quỵ | 8.529 | 15 |
| Có đủ bốn mốc giờ | 8.347 | 182 |
| Mỗi kỳ ngủ từ 3 đến dưới 14 giờ | 8.313 | 34 |
| Đủ biến cho cả ba mô hình | 6.661 | 1.652 |

Nguồn số đếm là [bảng chọn mẫu](tables/chon_mau.csv). Không áp dụng trọng số cho số người.

### Đo lường

Kết cục là câu trả lời có cho [MCQ160F](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_MCQ.htm), tức từng được nhân viên y tế thông báo đã bị đột quỵ. Các câu trả lời không biết hoặc từ chối được tính là thiếu.

Từ [bốn mốc giờ ngủ và thức](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_SLQ.htm), nhóm tính thời lượng giấc ngủ chính theo chu kỳ 24 giờ. WCS bằng thời lượng ngày nghỉ trừ ngày làm việc. SJL là độ lệch tuyệt đối ngắn nhất giữa hai điểm giữa giấc ngủ. Ngày làm việc và ngày nghỉ có thể khác với các ngày trong tuần theo lịch. Phép đo không bao gồm mọi giấc ngủ ngắn.

### Phân tích

Hồi quy logistic có trọng số khảo sát sử dụng cùng 6.661 người cho cả ba mô hình. Mô hình 1 điều chỉnh thời lượng ngủ ngày làm việc, tuổi bằng spline tự nhiên, giới, nhóm dân số, học vấn, tỷ số thu nhập, việc làm, hút thuốc, rượu bia, vận động và BMI. Mô hình 2 thêm SJL và là phân tích chính. Mô hình 3 thêm tăng huyết áp và đái tháo đường.

Kiểm định Wald chung xét đồng thời ba hệ số WCS với mức ý nghĩa 5%. Phương sai tính theo tuyến tính hóa Taylor, với 25 bậc tự do thiết kế. OR của từng nhóm và KTC 95% bổ sung thông tin về độ lớn và độ chính xác. Nhóm phân tích lại với 3 bậc tự do phần dư, thay cách đo WCS, giới hạn thời lượng và bù thiếu 30 lần cho biến điều chỉnh bằng ghép trung bình dự đoán. [Kế hoạch và các thay đổi](../docs/05_STATISTICAL_ANALYSIS_PLAN.md) được ghi lại khi chuẩn hóa bản nghiên cứu đã có kết quả.

## Kết quả

### Chênh lệch giữa các nhóm trước và sau hiệu chỉnh

| WCS | Số người | Số ca | Tuổi trung bình¹ | Tỷ lệ¹ (KTC 95%) | OR hiệu chỉnh (KTC 95%) |
|---|---:|---:|---:|---:|---:|
| Dưới 0 giờ | 1.057 | 67 | 45,9 | 3,85% (2,03–5,67) | 1,10 (0,65–1,86) |
| 0 đến dưới 1 giờ | 3.027 | 185 | 53,3 | 4,96% (4,08–5,83) | 1,00, tham chiếu |
| 1 đến dưới 2 giờ | 1.187 | 27 | 45,0 | 1,36% (0,51–2,20) | 0,59 (0,32–1,12) |
| Từ 2 giờ | 1.390 | 44 | 41,7 | 1,88% (1,19–2,58) | 1,02 (0,59–1,76) |

¹ Tuổi và tỷ lệ có trọng số khảo sát. OR lấy từ mô hình 2. [Số ca](tables/so_ca.csv) · [Mô tả](tables/mo_ta.csv) · [Hệ số](tables/he_so_day_du.csv).

![Tỷ lệ có trọng số trước hiệu chỉnh](figures/ty_le.png)

Nhóm tham chiếu lớn tuổi nhất và có tỷ lệ tiền sử cao nhất. Nhóm ngủ thêm 1 đến dưới 2 giờ có tỷ lệ thấp nhất nhưng chỉ ghi nhận 27 ca. Sau hiệu chỉnh, KTC của cả ba OR đều chứa 1. Kiểm định chung cho F(3,25) = 1,201 và p = 0,330.

![OR hiệu chỉnh của ba nhóm so với nhóm 0 đến dưới 1 giờ](figures/forest.png)

### Độ ổn định của kết quả

Với nhóm ngủ thêm 1 đến dưới 2 giờ, OR lần lượt là 0,59, 0,59 và 0,59 sau khi làm tròn ở ba mô hình. Kiểm định chung cho p lần lượt là 0,309, 0,330 và 0,341. Khi dùng 3 bậc tự do thay cho 25, cùng OR có KTC rộng hơn (0,22–1,57), p chung = 0,442.

Thiếu tỷ số thu nhập phổ biến nhất (13,69%), tiếp theo là thông tin rượu bia (6,47%). Sau bù thiếu trên 8.313 người với 417 ca, OR tương ứng là 0,64 (0,38–1,07), p chung = 0,135. Khi dùng thời lượng làm tròn của CDC, OR là 0,60 (0,32–1,12). Giới hạn thời lượng trong 4–12 giờ cho OR 0,61 (0,32–1,17). Các phân tích này vẫn tương thích với cả khả năng có liên hệ nghịch và khả năng không khác biệt.

[Bậc tự do](tables/bac_tu_do_M2.csv) · [Độ nhạy](tables/do_nhay.csv) · [Bù thiếu](tables/imputation_or.csv) · [Kiểm định D1](tables/imputation_wald.csv).

### Kiểm tra mô hình

Ba mô hình đều hội tụ. VIF lớn nhất là 1,70. Python tính lại độc lập hệ số WCS và SJL của mô hình 2, sai khác tuyệt đối dưới 10⁻⁸ so với R.

Đánh giá bổ sung chia mẫu thành năm phần theo cụm. Mỗi người được tính xác suất bằng mô hình khớp trên bốn phần còn lại. AUC có trọng số đạt 0,814 (KTC 95% 0,787–0,841). Điểm Brier là 0,0322 (0,0275–0,0367). Đây là kết quả toàn mô hình. Chưa thể kết luận WCS cải thiện phân biệt. AUC là 0,818 ở tuổi 20–59 và 0,657 ở tuổi từ 60. Khác biệt về độ rộng dải tuổi và đặc điểm người tham gia cần được xem xét trước khi diễn giải.

![So sánh xác suất và tỷ lệ quan sát theo năm nhóm](figures/hieu_chuan.png)

Ở nhóm xác suất cao nhất, mô hình ước tính 13,93% so với quan sát 12,89%. KTC theo 500 lần lấy mẫu lại cụm trong tầng, giữ cố định xác suất ngoài phần khớp. Cách này chưa bao gồm biến động do khớp lại mô hình. Xem [hiệu chuẩn](tables/calibration.csv) và [phân nhóm](tables/validation.csv).

## Bàn luận

Chênh lệch thô xuất hiện giữa những nhóm có cơ cấu tuổi rất khác nhau. Sau hiệu chỉnh, dữ liệu chưa cho phép khẳng định một khoảng ngủ bù liên quan đến odds tiền sử thấp hơn. OR 0,59 là ước lượng điểm. Khoảng 0,32–1,12 cho thấy còn bất định đáng kể. Không thể diễn giải kết quả thành mức giảm nguy cơ đột quỵ tương lai.

Khác với [2] và [3], nhóm dùng mức 0 đến dưới 1 giờ làm chuẩn. Các nghiên cứu dùng một phần người tham gia từ cùng chu kỳ khảo sát nên không thể xem như các lần lặp độc lập. Việc thêm SJL gần như không đổi OR ở nhóm 1 đến dưới 2 giờ trong mẫu này. Điều đó không loại trừ ảnh hưởng của sai số đo vì WCS và SJL cùng dựa trên bốn mốc giờ.

Người đã từng bị đột quỵ có thể thay đổi việc làm hoặc giờ ngủ. Sai số nhớ lại, bệnh chưa được phát hiện và thiếu thông tin có thể làm thay đổi ước lượng. Phép bù dựa trên giả định thiếu ngẫu nhiên có điều kiện, chưa giải quyết được trường hợp xác suất thiếu còn phụ thuộc giá trị không quan sát. Kết quả không tự động áp dụng cho người Việt Nam. Nghiên cứu theo dõi cần đo giấc ngủ trước biến cố và xác minh đột quỵ bằng hồ sơ lâm sàng.

Dữ liệu chỉ dùng cho phân tích thống kê. Không công bố hồ sơ cấp người và không sử dụng mô hình để sàng lọc cá nhân. Nhóm sử dụng xen kẽ NotebookLM, Gemini, ChatGPT và Claude từ khâu xây dựng câu hỏi đến phân tích và viết báo cáo. Codex hỗ trợ chuẩn hóa kho mã, chạy lại phân tích và kiểm tra kết quả. Xem [đạo đức](../docs/07_ETHICAL_REVIEW_TEMPLATE.md), [khai báo AI](../docs/AI_USAGE_DECLARATION.md) và [sổ bằng chứng](../claims/claim_register.csv).

## Tài liệu tham khảo

1. Porcacchia AS, Vallim JRS, Andersen ML, D’Almeida V, Tufik S. Impact of Sleep Health Domains on Chronic Conditions: Findings from a Cross-Sectional Analysis Using Data from the NHANES 2017–2020. *Sleep Science*. 2026. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42491884/). DOI 10.1055/s-0046-1824545.
2. Fei Y, Li X, Li X. Association between weekend catch-up sleep and stroke among US adults: A cross-sectional analysis of NHANES. *Medicine*. 2026. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42566614/). DOI 10.1097/MD.0000000000050117.
3. Jian J, Yin Z, Ni J, Zeng J. Nonlinear association between weekend catch-up sleep and stroke prevalence in U.S. adults. *Journal of Stroke and Cerebrovascular Diseases*. 2025. [PubMed](https://pubmed.ncbi.nlm.nih.gov/41061839/). DOI 10.1016/j.jstrokecerebrovasdis.2025.108466.

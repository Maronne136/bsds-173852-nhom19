# Nhật ký sử dụng AI

Trong khoảng hai tuần tính đến 13/12/2026, nhóm dùng xen kẽ **Google NotebookLM, Google Gemini, ChatGPT và Claude** xuyên suốt đề tài. Nhóm không tách được từng lượt theo công cụ và thời điểm. Ngày 13/12, nhóm còn dùng Codex để chuyển nghiên cứu đã có sang mẫu GitHub và kiểm tra lại kết quả.

| Nguồn | Nội dung | Mức độ xác nhận |
|---|---|---|
| A01–A06 | Sáu câu hỏi về ba bài báo | Có văn bản gốc trong tài liệu làm việc của nhóm |
| B01–B12 | Mười hai ví dụ theo công đoạn | Diễn đạt lại từ nội dung dự án, chưa xác nhận câu chữ hay từng lượt gửi |
| C01–C08 | Phiên chuẩn hóa dự án | Tóm tắt từ cuộc trao đổi ngày 13/12/2026 |

## A. Câu hỏi gốc còn lưu trong tài liệu

Các đoạn trích dưới đây giữ nguyên câu chữ từ tệp “Giới thiệu đề tài” của nhóm. Số thứ tự ở đầu câu do tài liệu gốc quy định. Bài 1 là Porcacchia và cộng sự, bài 2 là Fei và cộng sự, bài 3 là Jian và cộng sự. Các mục đối chiếu mô tả cách kiểm tra nội dung, chưa xác nhận thành viên nào đã rà soát.

### A01 · Đọc từng bài theo cùng một bộ tiêu chí

> Với mỗi bài trong 3 bài, hãy lập bảng gồm: (1) mục tiêu nghiên cứu; (2) chu kỳ NHANES và đối tượng (độ tuổi, tiêu chí loại trừ); (3) cỡ mẫu phân tích và số ca đột quỵ (hoặc bệnh mạn tính); (4) cách đo và định nghĩa ngủ bù cuối tuần (công thức, cách phân nhóm); (5) cách xác định tiền sử đột quỵ; (6) phương pháp thống kê (mô hình, trọng số, cách xử lý thiết kế mẫu); (7) các biến điều chỉnh trong từng mô hình; (8) kết quả chính (OR, KTC 95%, p) cho từng nhóm so với nhóm tham chiếu; (9) hạn chế mà chính tác giả nêu. Trích số liệu nguyên văn kèm vị trí trong bài.

Đưa ba bài về cùng cấu trúc để nhận ra khi tác giả dùng mẫu hoặc cách đo khác nhau. Xem [Ma trận bằng chứng](../docs/03_LITERATURE_REVIEW_TEMPLATE.md).

**Đối chiếu** — So cỡ mẫu phân tích đột quỵ với cỡ mẫu chung. Porcacchia có 7.365 người ở kết cục này.

### A02 · Phân biệt số liệu gốc và số liệu dẫn lại

> 2.  Từ 3 bài, hãy liệt kê mọi số liệu và nhận định mà các tác giả dùng ở phần mở đầu để nêu: (a) gánh nặng của đột quỵ (tỷ lệ mắc, tử vong, tàn tật) và nguồn trích dẫn; (b) tỷ lệ thiếu ngủ, ngủ không đủ ở người trưởng thành và nguồn trích dẫn; (c) mức phổ biến của ngủ bù cuối tuần; (d) mối quan hệ giữa giấc ngủ và bệnh tim mạch, chuyển hóa; (e) cơ chế sinh học được đề xuất. Ghi rõ số liệu nào do bài tự phân tích, số liệu nào trích từ tài liệu khác, và tên tài liệu gốc.

Chọn thông tin cho phần đặt vấn đề và tránh gán số liệu của nghiên cứu khác cho NHANES. Xem [Đặt vấn đề](../reports/final_report.md#đặt-vấn-đề).

**Đối chiếu** — Đối chiếu phần mở đầu với phần kết quả. Không đưa các con số về gánh nặng bệnh chưa truy được nguồn ban đầu vào báo cáo.

### A03 · Giải thích khác biệt giữa các kết quả

> 3. So sánh kết quả của 3 bài về mối liên quan giữa ngủ bù cuối tuần và đột quỵ: chiều hướng, độ lớn, nhóm ngủ bù nào có nguy cơ thấp hoặc cao, có dạng phi tuyến hay không, điểm uốn (nếu có), phân tích theo phân nhóm (tuổi, giới). Chỉ ra điểm đồng thuận và mâu thuẫn, và các giải thích mà tác giả đưa ra cho sự khác biệt (định nghĩa, mẫu, biến điều chỉnh).

So sánh đúng nhóm tham chiếu trước khi so OR. Xem [Tổng quan](../docs/03_LITERATURE_REVIEW_TEMPLATE.md).

**Đối chiếu** — Đọc lại bảng của Fei và Jian. Kiểm định phi tuyến của Jian có p = 0,110 nên chưa đủ căn cứ chọn điểm tối ưu.

### A04 · Xác định khoảng trống nghiên cứu

> 4. Liệt kê các hạn chế, khoảng trống và hướng nghiên cứu tương lai mà từng bài tự nêu. Sau đó cho biết: bài nào có xét độ lệch giờ ngủ (social jetlag) hoặc điểm giữa giấc ngủ cùng với ngủ bù không? Có bài nào điều chỉnh đồng thời cả hai không? Bài nào dùng thời lượng ngủ ngày thường làm biến điều chỉnh? Các bài xử lý PHQ-9 (câu về giấc ngủ) và nhân quả ngược như thế nào? Nếu không bài nào làm điều đó, hãy nói rõ là không có thông tin trong tài liệu, đừng suy đoán.

Làm rõ lý do xét thêm SJL và thời lượng ngày làm việc. Xem [Câu hỏi nghiên cứu](../docs/01_CLINICAL_QUESTION_TEMPLATE.md).

**Đối chiếu** — Đối chiếu danh sách biến điều chỉnh trong từng bài. Phân biệt điều tác giả không báo cáo với điều họ khẳng định không làm.

### A05 · Xác định chu kỳ, trọng số và mốc giờ

> 5. Các bài mô tả NHANES 2017–tháng 3/2020 như thế nào (lý do gộp chu kỳ, trọng số dùng, câu hỏi giờ ngủ và giờ thức ngày thường, cuối tuần)? Trích các câu mô tả nguyên văn.

Chọn nguồn để tái tạo các biến từ dữ liệu công khai. Xem [Kiểm toán](../docs/02_DATA_AUDIT_TEMPLATE.md).

**Đối chiếu** — So với sổ mã CDC. Mô hình của nhóm dùng BMI đo tại trung tâm khám, do đó dùng WTMECPRP.

### A06 · Viết mục tiêu và giả thuyết

> 6. Các bài nêu mục tiêu và giả thuyết nghiên cứu như thế nào? Trích nguyên văn câu mục tiêu để tôi tham khảo cách diễn đạt.

Tách mục tiêu mô tả khỏi giả thuyết thống kê về bốn nhóm WCS. Xem [Giả thuyết](../docs/01_CLINICAL_QUESTION_TEMPLATE.md).

**Đối chiếu** — So câu hỏi với kiểm định Wald chung ba hệ số. Không dùng câu mục tiêu của nghiên cứu khác làm giả thuyết của nhóm.

## B. Ví dụ diễn đạt lại theo công đoạn

Các câu dưới đây được soạn lại ngày 13/12/2026 theo cách đặt câu hỏi của nhóm và công việc có trong hồ sơ. Không dùng chúng làm bản ghi nguyên văn hoặc bằng chứng về số lần, thứ tự hay thời điểm gửi prompt. Các đường dẫn chỉ đến sản phẩm có thể dùng để đối chiếu.

### B01 · Chọn đề tài

> tôi có 3 bài này, nếu làm lại đúng như bài 2 và bài 3 thì đề tài của tôi khác ở đâu? xem giúp tôi nếu xét thêm độ lệch giờ ngủ thì có hợp lý không, cái nào bài báo không đề cập thì ghi rõ cho tôi

**Đối chiếu** — Đối chiếu mục tiêu, thước đo và nhóm chuẩn của từng bài. Xem [01 · Câu hỏi](../docs/01_CLINICAL_QUESTION_TEMPLATE.md).

### B02 · Chọn biến

> dựa vào đề tài của tôi, lập cho tôi 1 bảng gồm tên biến gốc trong NHANES, nằm ở file nào, ý nghĩa, đơn vị, mã nào là không biết hoặc từ chối trả lời. biến nào không dùng thì giải thích vì sao bỏ

**Đối chiếu** — Đối chiếu từng biến với sổ mã của đúng chu kỳ. Xem [Từ điển](../data/variables.md).

### B03 · Ghép dữ liệu

> tôi có các file xpt này rồi, ghép theo SEQN như nào để không bị mất người? cho tôi biết sau mỗi bước còn bao nhiêu người, loại bao nhiêu, vì sao loại. kiểm tra luôn có bị trùng mã không

**Đối chiếu** — Kiểm tra SEQN và đối chiếu số người còn lại từng bước. Xem [Luồng chọn mẫu](../reports/tables/chon_mau.csv).

### B04 · Tính giờ ngủ

> ví dụ ngày thường tôi ngủ từ 23h đến 6h sáng, cuối tuần từ 0h đến 8h thì WCS và SJL tính như nào? tính tay trước cho tôi xem rồi mới viết code, chú ý đoạn qua 12h đêm

**Đối chiếu** — Kết quả kiểm tra tay là 7 và 8 giờ ngủ, WCS 1 giờ, SJL 1,5 giờ. Xem [Cách tính](../notebooks/python/clean.py).

### B05 · So cách phân nhóm

> bài 2 lấy nhóm ≤ 0, bài 3 lấy nhóm < 0. nếu tôi chọn từ 0 đến dưới 1 giờ làm tham chiếu thì khác gì? những người ngủ ít hơn vào cuối tuần xếp vào đâu?

**Đối chiếu** — Kiểm tra bốn ranh giới, nhất là trường hợp WCS đúng bằng 0, 1 và 2 giờ. Xem [Nhóm WCS](../data/processed/wcs.csv).

### B06 · Chọn hồi quy

> tôi làm mối liên quan giữa ngủ bù và tiền sử đột quỵ, tại sao lại dùng logistic? giải thích cho tôi từ biến đầu vào đến OR, khoảng tin cậy và p. chưa cần viết báo cáo vội

**Đối chiếu** — Kiểm tra OR bằng cách lấy exp của hệ số hồi quy và tách p từng hệ số khỏi p chung. Xem [05 · Phương pháp](../docs/05_STATISTICAL_ANALYSIS_PLAN.md).

### B07 · Xét thiết kế khảo sát

> trong dữ liệu có trọng số phỏng vấn và trọng số khám, tôi có dùng BMI thì lấy cái nào? tầng và cụm dùng ở bước nào, nếu chỉ cho trọng số vào logistic thì đã đủ chưa?

**Đối chiếu** — Kiểm tra WTMECPRP, SDMVSTRA, SDMVPSU và số bậc tự do thiết kế. Xem [Mã R](../notebooks/R/02_logistic.R).

### B08 · So mô hình

> lập bảng cho tôi M1, M2, M3 mỗi mô hình có biến gì, thêm biến nào và vì sao. tại sao lại chọn M2 làm mô hình chính mà không chọn M3? cả 3 có chạy trên cùng số người không?

**Đối chiếu** — Đối chiếu công thức trong R và cột n trong bảng hệ số. Xem [Chẩn đoán](../reports/tables/chan_doan.csv).

### B09 · Xử lý thiếu

> từ 8.313 còn 6.661 là do thiếu những biến nào? nếu một người thiếu cả thu nhập và rượu bia thì có bị đếm 2 lần không? so sánh giúp tôi kết quả trước và sau khi bù thiếu

**Đối chiếu** — Tính số người bị loại bằng hiệu hai cỡ mẫu. Không cộng các số thiếu theo cột. Xem [Bảng thiếu](../reports/tables/thieu_bien.csv) và [bù thiếu](../reports/tables/imputation_or.csv).

### B10 · Đọc kết quả

> tỷ lệ là 1,36% và 4,96% nhìn chênh nhau khá nhiều, vậy tại sao sau điều chỉnh lại chưa đủ bằng chứng? giải thích cho tôi bằng số liệu của đề tài, p = 0,330 là của cả 4 nhóm hay của nhóm 1 đến dưới 2 giờ?

**Đối chiếu** — Đối chiếu tuổi, số ca, KTC và p riêng của nhóm mid với kiểm định chung. Xem [Wald](../reports/tables/wald.csv) và [hệ số](../reports/tables/he_so_day_du.csv).

### B11 · Đọc biểu đồ

> hướng dẫn tôi đọc hình forest plot từ đầu, chấm là gì, đoạn ngang là gì, tại sao đường dọc lại ở 1? lấy luôn nhóm ngủ bù từ 1 đến dưới 2 giờ làm ví dụ

**Đối chiếu** — Kiểm tra chấm 0,59 và KTC 0,32–1,12 có cắt đường OR = 1. Xem [Biểu đồ OR](../reports/figures/forest.png).

### B12 · Rà soát bài

> đọc lại toàn bộ bài cho tôi, từ mục tiêu đến kết luận có chỗ nào không khớp không? đặc biệt kiểm tra chỗ nào tôi viết thành nguy cơ đột quỵ trong khi dữ liệu chỉ hỏi đã từng bị chưa. chỉ rõ đoạn cần sửa và lý do

**Đối chiếu** — Đối chiếu với câu hỏi MCQ160F và giới hạn thiết kế cắt ngang. Xem [Báo cáo](../reports/final_report.md) và [sổ bằng chứng](../claims/claim_register.csv).

## C. Nhật ký phiên Codex ngày 13/12/2026

Các yêu cầu đã được rút gọn, bỏ thông tin tài khoản và đường dẫn cá nhân.

| Mã | Yêu cầu | Mục đích | Đầu ra đã dùng | Cách đối chiếu |
|---|---|---|---|---|
| C01 | Đọc hướng dẫn và template, đưa ra ý tưởng, chưa làm vội, không đoán mò | Hiểu yêu cầu trước khi làm | So sánh các hướng và giữ đề tài NHANES | Sổ tay và mẫu học phần |
| C02 | Làm toàn bộ cho nhóm hai người, tự chọn ngôn ngữ lập trình | Tận dụng nghiên cứu đang có | Python kết hợp R | So mã gốc trong ZIP và cấu trúc template |
| C03 | Lớp 173852 nhóm 19, viết tiếng Việt, chưa nộp, bắt đầu làm | Tạo dự án có thể chạy lại | Kho riêng tư, notebook, hồ sơ M1–M4 | Kiểm tra cấu trúc và chạy lại từ XPT |
| C04 | Để thông tin TV2 và phần việc thực tế cập nhật sau | Không điền thay thành viên | Bản phân công dự kiến | Xem project.yml và trạng thái rà soát |
| C05 | Để trống slide và báo cáo Word | Giữ phần tự chỉnh sửa của nhóm | Báo cáo trong kho ở dạng Markdown | Kiểm tra danh sách tệp |
| C06 | Chờ nhóm sửa xong và nhắn lại rồi mới mời giảng viên | Kiểm soát thời điểm chia sẻ | Giữ kho riêng tư | Kiểm tra quyền kho trước khi nộp |
| C07 | Bổ sung prompt theo cách hỏi của tôi, đã dùng AI trong khoảng hai tuần để làm toàn bộ đề tài | Ghi đủ phạm vi sử dụng | Cập nhật khai báo và nhật ký | Tách phần còn văn bản gốc khỏi phần diễn đạt lại |
| C08 | Notebook là NotebookLM của Google, các công cụ dùng xen kẽ nên ghi chung | Tránh gán sai từng công cụ | Một nhóm bốn công cụ cho các công đoạn nghiên cứu | So với xác nhận trong hội thoại |

Xem [khai báo sử dụng AI](../docs/AI_USAGE_DECLARATION.md) và [phân công rà soát](../docs/CONTRIBUTIONS.md).

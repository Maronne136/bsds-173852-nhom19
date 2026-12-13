# Khai báo sử dụng AI

Nhóm sử dụng AI trong **toàn bộ quá trình thực hiện đề tài**, từ đặt câu hỏi nghiên cứu, đọc tài liệu và chọn biến đến viết mã, xử lý dữ liệu, phân tích thống kê, lập bảng, vẽ hình, diễn giải và soạn thảo báo cáo. Trong khoảng hai tuần tính đến ngày 13/12/2026, nhóm dùng xen kẽ Google NotebookLM, Google Gemini, ChatGPT và Claude. Nhóm không lưu đủ thông tin để xác định phiên bản mô hình, ngày cụ thể hoặc công cụ tương ứng với từng lượt hỏi.

| Công cụ | Thời gian | Mục đích và phần việc | Cách đối chiếu | Giới hạn hoặc lỗi phát hiện |
|---|---|---|---|---|
| NotebookLM, Gemini, ChatGPT, Claude | Khoảng hai tuần đến 13/12/2026 | So sánh ba bài báo, xác định khoảng trống, xây dựng câu hỏi, mục tiêu và giả thuyết | So bài gốc, bảng kết quả, DOI và nhóm tham chiếu | Các bài dùng nhóm chuẩn khác nhau. Bài về SJL không có ước lượng WCS trực tiếp |
| Cùng bốn công cụ | Cùng giai đoạn | Chọn bảng NHANES, ghép dữ liệu, tính giờ ngủ, WCS, SJL và xử lý thiếu | So sổ mã CDC, đếm người theo từng điều kiện, kiểm tra ca ngủ qua đêm | Một người có thể thiếu nhiều biến, vì vậy tổng số ô thiếu khác số người bị loại |
| Cùng bốn công cụ | Cùng giai đoạn | Xây dựng mã Python và R, hồi quy logistic, kiểm định Wald, bù thiếu và phân tích độ nhạy | Chạy lại mô hình và đối chiếu hệ số, sai số chuẩn, trọng số và bậc tự do | p chung của WCS và p cho một nhóm trả lời hai câu hỏi khác nhau |
| Cùng bốn công cụ | Cùng giai đoạn | Lập bảng, biểu đồ, viết phần kết quả, bàn luận và kết luận | So số liệu trong bài với bảng tính và câu hỏi MCQ160F | Thiết kế cắt ngang không xác định nguy cơ tương lai hay tác dụng phòng ngừa |
| OpenAI Codex | 13/12/2026 | Chuyển nghiên cứu sang mẫu GitHub, đọc lại nguồn, viết notebook và mã ghép XPT, đối chiếu R với Python, thêm đánh giá theo cụm, hoàn thiện hồ sơ | So từng bước với bản phân tích cũ, chạy kiểm thử của mẫu và GitHub Actions | Lần đọc XPT đầu giữ nhầm 1.260 người do số 0 được đọc thành số dương rất nhỏ. Đã sửa và kiểm tra lại ở biểu mẫu 08 |
| OpenAI Codex | 13/12/2026 | Bổ sung khai báo AI và hệ thống hóa các câu hỏi | Đối chiếu tài liệu làm việc và hội thoại, ghi riêng ví dụ phục dựng | Không có đầy đủ lịch sử gốc từ bốn công cụ |

## Phạm vi kiểm chứng

- **Đã kiểm tra bằng công cụ.** Từ 15.560 bản ghi ban đầu, quy trình chọn lại 8.313 người đủ tiêu chuẩn và 6.661 người đủ biến. Python đối chiếu hệ số WCS và SJL với R. Các số liệu chính có đường dẫn trong [sổ bằng chứng](../claims/claim_register.csv).
- **Cần thành viên xác nhận.** Đọc trực tiếp bảng và phần phương pháp của từng bài báo, kiểm tra diễn giải từng kết luận, chạy lại trên máy khác và xác nhận đóng góp thực tế. Chưa ghi nhận các bước này là đã hoàn tất.
- **Nguồn nhật ký.** [Nhật ký prompt](../prompts/PROMPT_LOG.md) phân biệt câu hỏi gốc còn lưu, ví dụ diễn đạt lại và yêu cầu trong phiên Codex. Hai thành viên chịu trách nhiệm về nội dung cuối cùng khi nộp bài.

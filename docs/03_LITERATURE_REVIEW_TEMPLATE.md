# 03. Tổng quan y văn

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

Ngày 13/12/2026, tìm có mục tiêu trên web giới hạn ở PubMed với NHANES AND “weekend catch-up sleep” AND stroke, rồi Porcacchia AND NHANES AND “sleep health domains”. Đối chiếu ba bài trực tiếp nhất trong tài liệu nhóm. Ưu tiên người trưởng thành, có kết cục đột quỵ và đo WCS hoặc thời điểm ngủ. Đây là tổng quan có chọn lọc, không phải tổng quan hệ thống.

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

Nhóm dùng xen kẽ Google NotebookLM, Gemini, ChatGPT và Claude để đọc ba bài, so sánh phương pháp, kết quả và xác định khoảng trống. Khi chuẩn hóa hồ sơ, nhóm dùng thêm Codex để tìm bản ghi PubMed và đối chiếu PDF với bảng số liệu. Sáu câu hỏi gốc còn lưu được trích tại mục A của [nhật ký](../prompts/PROMPT_LOG.md).

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

Đã đối chiếu bằng công cụ giữa PubMed và nội dung PDF nhóm cung cấp. Vị trí cần kiểm tra lại được ghi trong bảng. DOI tồn tại không bảo đảm diễn giải đúng. Nhóm chưa xác nhận bước rà soát thủ công của từng người.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI)

| Tác giả, năm | Thiết kế và cỡ mẫu | Phương pháp | Kết quả liên quan | Hạn chế | DOI |
|---|---|---|---|---|---|
| [Porcacchia và cs., 2026](https://pubmed.ncbi.nlm.nih.gov/42491884/) | Cắt ngang, NHANES 2017–3/2020, 7.365 người trong phân tích đột quỵ | Hồi quy logistic về năm khía cạnh giấc ngủ | Khó ngủ và buồn ngủ ban ngày có liên quan đến tiền sử đột quỵ. Cỡ mẫu theo kết cục ở trang PDF 4 | Không ước lượng riêng WCS | 10.1055/s-0046-1824545 |
| [Fei, Li và Li, 2026](https://pubmed.ncbi.nlm.nih.gov/42566614/) | Cắt ngang, hai giai đoạn 2017–2020 và 2021–2023, 11.134 người | Logistic và spline | Trang PDF 4, WCS dương so với ≤0 giờ có OR 0,78 (0,62–0,97). Nhóm 2 đến dưới 3 giờ có OR 0,60 (0,39–0,94) | Gộp ngủ ít hơn và ngủ bằng nhau vào tham chiếu | 10.1097/MD.0000000000050117 |
| [Jian và cs., 2025](https://pubmed.ncbi.nlm.nih.gov/41061839/) | Cắt ngang, NHANES 2017–2020, 9.096 người | Logistic và spline | Trang PDF 4, nhóm 1 đến dưới 2 giờ so với dưới 0 giờ có OR 0,50 (0,34–0,73). Kiểm định phi tuyến p = 0,110 | Chưa đủ bằng chứng xác định ngưỡng tối ưu | 10.1016/j.jstrokecerebrovasdis.2025.108466 |

**Khoảng trống** (điều y văn chưa trả lời)

Các mẫu có thể trùng người vì dùng chung chu kỳ NHANES. Không coi ba phân tích là ba lần xác nhận độc lập. Nhóm giữ riêng WCS âm, dùng 0 đến dưới 1 giờ làm chuẩn và so sánh mô hình trước và sau thêm SJL trên cùng mẫu. Không trực tiếp đối chiếu độ lớn OR nếu định nghĩa các nhóm khác nhau.

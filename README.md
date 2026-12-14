# Ngủ bù cuối tuần và tiền sử đột quỵ ở người trưởng thành

**NHANES 2017 – tháng 3/2020 · Lớp 173852 · Nhóm 19 · M4**

[Báo cáo Word](reports/Nhom_19_Bao_cao_ngu_bu_cuoi_tuan_va_dot_quy.docx) · [Slide thuyết trình][slide-nhom-19] · [Báo cáo Markdown](reports/final_report.md) · [Kế hoạch phân tích](docs/05_STATISTICAL_ANALYSIS_PLAN.md) · [Bảng bằng chứng](claims/claim_register.csv) · [Hồ sơ tiến độ](reports/progress/STATUS.md)

[slide-nhom-19]: <reports/slides/Báo cáo cuối kì phương pháp thống kê.pptx>

| Thư mục | Nội dung |
|---|---|
| [docs](docs/) | Tám biểu mẫu, khai báo AI, phân công và giấy phép gốc |
| [data](data/) | Mã tải dữ liệu, dữ liệu tổng hợp đã làm sạch, từ điển biến và nguồn |
| [notebooks](notebooks/) | Ba notebook theo thứ tự 01–03 và mã Python, R đi kèm |
| [prompts](prompts/PROMPT_LOG.md) | Câu hỏi gốc, ví dụ diễn đạt lại và nhật ký phiên Codex |
| [claims](claims/claim_register.csv) | 22 kết luận và đường dẫn đến bằng chứng |
| [reports](reports/) | Báo cáo, bảng, hình, [tình huống thảo luận](reports/CASE_STUDY.md), tiến độ và thư mục slide |
| [releases](releases/) | [Ghi chú phiên bản](releases/v1.0.0.md) và gói mã nguồn |

## 1. Mục tiêu nghiên cứu

Ở người từ 20 tuổi, odds có tiền sử đột quỵ có khác nhau theo mức ngủ bù cuối tuần (WCS) sau khi xét thời lượng ngủ ngày làm việc, độ lệch giờ ngủ (SJL) và yếu tố gây nhiễu không?

Trong 6.661 người đủ dữ liệu, 323 người báo đã từng bị đột quỵ. Nhóm ngủ thêm 1 đến dưới 2 giờ có OR hiệu chỉnh 0,59 (KTC 95% 0,32–1,12) so với 0 đến dưới 1 giờ. Kiểm định chung bốn nhóm cho p = 0,330. **Chưa đủ bằng chứng về khác biệt sau hiệu chỉnh.**

![OR và khoảng tin cậy theo mức ngủ bù](reports/figures/forest.png)

## 2. Mô tả dữ liệu

Ghép 10 bảng [NCHS/CDC](https://wwwn.cdc.gov/nchs/nhanes/search/DataPage.aspx?Cycle=2017-2020) vào khung 15.560 người. Trong 8.313 người đủ tiêu chuẩn, 6.661 người đủ toàn bộ biến. Phân tích tính đến trọng số khám, tầng và cụm. [Kiểm toán](docs/02_DATA_AUDIT_TEMPLATE.md) · [Danh mục nguồn](data/manifest.yml) · [Biến](data/variables.md).

Chỉ sử dụng cho thống kê theo [NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html). Git chỉ lưu bảng tổng hợp, mã nguồn và tài liệu. Không tải dữ liệu cá nhân, bảng Excel đã ghép hoặc thư mục thư viện lên GitHub.

## 3. Quy trình thực hiện

1. Tải XPT từ CDC, xác minh SHA-256 và tính duy nhất của SEQN.
2. [01 · Làm sạch](notebooks/01_cleaning.ipynb) tính thời lượng qua nửa đêm, tạo WCS và SJL, kiểm tra số người còn lại ở từng bước.
3. [02 · Khám phá](notebooks/02_eda.ipynb) đối chiếu tỷ lệ có trọng số và đặc điểm người tham gia.
4. [03 · Suy luận](notebooks/03_inference.ipynb) khớp lại mô hình chính bằng Python, so hệ số và sai số chuẩn với R, kiểm tra Wald và đánh giá nội bộ theo cụm.
5. [Bảng](reports/tables) và [hình](reports/figures) hỗ trợ [diễn giải](docs/06_MODEL_EVALUATION_TEMPLATE.md). Tên M1–M3 trong bảng hệ số là tên mô hình, độc lập với các mốc nộp M1–M4.

## 4. Cài đặt và thực thi

Chạy kiểm tra tại máy bằng các lệnh dưới đây. Cần Git, Python 3.12 hoặc 3.13 và Internet ở lần tải đầu. Chạy tại thư mục có `run.py`. Trên máy dùng `python3` hoặc `py -3.12`, thay tên lệnh `python` tương ứng.

```bash
python run.py setup
python run.py data
python run.py analysis
python run.py check M4
python run.py report
```

**Chế độ mặc định** dùng các bảng R đã lưu cho các mô hình phụ và phép bù thiếu. Python tính lại mô hình chính, đối chiếu với bảng R và tạo ba hình. Nếu đã tải sẵn XPT, đặt biến môi trường `NHANES_XPT` trỏ đến thư mục chứa 10 tệp P_ trước lệnh data. Nếu dùng ZIP, giải nén rồi chạy `git init` trước khi tải dữ liệu để bộ kiểm tra áp dụng .gitignore.

**Chạy lại toàn bộ từ nguồn** cần thêm R, đã thử với R 4.6.2. Trong R, cài `install.packages(c("survey","mice","mitml"))`. Các phiên bản đã dùng là 4.5, 3.20.0 và 0.4-5. Đảm bảo gọi được Rscript hoặc đặt biến `RSCRIPT` tới tệp thực thi. Sau setup và data, trong PowerShell chạy

```powershell
$env:NHANES_FULL="1"
python run.py analysis
Remove-Item Env:NHANES_FULL
python run.py check M4
```

Trên Linux/macOS dùng `NHANES_FULL=1 python run.py analysis`. Chế độ đầy đủ tính lại 30 bộ bù và có thể mất vài phút. Hạt giống phân nhóm 42, bù thiếu 20261210. Kiểm tra cấu trúc, liên kết và số liệu bằng `python run.py test`. Xem [kế hoạch tái lập](docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md).

## 5. Giới hạn của nghiên cứu

Giờ ngủ hiện tại có thể đã thay đổi sau đột quỵ. Dữ liệu tự báo cáo, loại người thiếu thông tin và số ca ít ở vài nhóm làm hạn chế diễn giải. Mô hình không xác định tác dụng phòng ngừa hay nguy cơ tương lai. Kiểm tra độc lập của thành viên còn lại và kê khai đóng góp được theo dõi trong [bản phân công](docs/CONTRIBUTIONS.md).

Dự án sử dụng [mẫu học phần BSDS](https://github.com/fossbk-spec/bsds-project-template) của fossbk-spec. Nhóm đã điều chỉnh cấu trúc và nội dung cho NHANES. Mã của mẫu dùng [MIT](docs/LICENSE), biểu mẫu gốc dùng [CC BY 4.0](docs/LICENSE-docs). Giấy phép của mẫu không thay thế điều khoản của CDC. Xem [khai báo AI](docs/AI_USAGE_DECLARATION.md) và [nhật ký](prompts/PROMPT_LOG.md).

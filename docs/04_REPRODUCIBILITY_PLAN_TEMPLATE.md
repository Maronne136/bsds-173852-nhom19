# 04. Kế hoạch tái lập

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

Nhóm sử dụng kho công khai tạo từ mẫu fossbk-spec. Theo [hướng dẫn của mẫu](https://github.com/fossbk-spec/bsds-project-template/blob/main/CONTRIBUTING.md), nhóm hai người có thể cập nhật main. Tách thay đổi theo phân tích, tài liệu và kiểm tra. Khi chỉnh sửa sau rà soát, dùng nhánh ‘review/nhan-xet’ và ghi thay đổi trước khi gộp.

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

Python 3.12.16 và [các phiên bản đã dùng](../requirements.txt). Bản đầy đủ dùng R 4.6.2, survey 4.5, mice 3.20.0, mitml 0.4-5. [Môi trường R](../reports/tables/phien_ban_MI.txt) ghi thư viện phụ thuộc.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

TV1 phụ trách mã, TV2 dự kiến rà soát [từ điển CSV](../data/data_dictionary.csv) và [biến phân tích](../data/variables.md). Mỗi thay đổi cột phải cập nhật cả manifest.

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

Xem [README](../README.md). Sau setup và data, chạy analysis theo thứ tự 01 làm sạch, 02 mô tả, 03 suy luận. Chế độ mặc định tính lại M2 bằng Python và đọc bảng R kèm theo. NHANES_FULL=1 tính lại cả 30 bộ bù trước khi đối chiếu.

**Hạt giống ngẫu nhiên** (mặc định 42)

42 cho phân chia cụm và bootstrap. Giữ 20261210 cho mice để so sánh được với bản phân tích gốc. Không chọn seed theo p.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

Ngày 13/12/2026, Codex chạy lại từ XPT và đối chiếu với bản do nhóm cung cấp. Dòng phân tích khớp sau sắp SEQN. Sai khác tuyệt đối hệ số WCS và SJL dưới 10⁻⁸, sai khác SE dưới 0,000002. Đây là kiểm tra bằng phần mềm. Chưa có xác nhận chạy trên máy thứ hai bởi thành viên độc lập.

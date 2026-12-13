# 02. Kiểm toán dữ liệu

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

Mười bảng SAS XPORT công khai. Khóa SEQN duy nhất, không rỗng trong từng bảng. [Bảng kiểm kê](../reports/tables/inventory.csv) ghi cả số byte và SHA-256.

| Tệp | Bản ghi | Số biến | Byte |
|---|---:|---:|---:|
| P_DEMO.xpt | 15560 | 29 | 3614720 |
| P_MCQ.xpt | 14986 | 63 | 7562560 |
| P_SLQ.xpt | 10195 | 11 | 777200 |
| P_BMX.xpt | 14300 | 22 | 2520640 |
| P_BPQ.xpt | 10195 | 11 | 899520 |
| P_DIQ.xpt | 14986 | 28 | 3361520 |
| P_OCQ.xpt | 10195 | 6 | 490960 |
| P_SMQ.xpt | 11137 | 16 | 1428560 |
| P_ALQ.xpt | 8965 | 10 | 719360 |
| P_PAQ.xpt | 9693 | 17 | 1321440 |

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

[NHANES trước đại dịch](https://wwwn.cdc.gov/nchs/nhanes/search/DataPage.aspx?Cycle=2017-2020), NCHS/CDC, Hoa Kỳ. Tải trực tiếp bộ P_ đã kết hợp từ 2017 đến tháng 3/2020. Ghép trái vào P_DEMO, kiểm tra quan hệ một–một. Không sử dụng bảng trầm cảm vì không có biến tương ứng trong phương trình.

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

Tuân thủ [thỏa thuận dữ liệu công khai NCHS](https://www.cdc.gov/nchs/policy/data-user-agreement.html). Chỉ phân tích và báo cáo thống kê, không tìm danh tính. Kho giữ mã tải và bảng tổng hợp, không cấp lại giấy phép cho bản ghi cá nhân. Xem [manifest](../data/manifest.yml).

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

NCHS loại định danh trực tiếp trong tệp công khai. SEQN chỉ dùng để ghép. Mã này, giờ ngủ và hồ sơ từng người không được đưa lên Git. Không tuyên bố đã kiểm định độc lập toàn bộ nguy cơ tái định danh.

## FAIR

**Findable** (định danh, DOI, mô tả)

Mỗi bảng có mã P_, chu kỳ, liên kết nguồn và chữ ký SHA-256. Có thể thay phần mở rộng .xpt bằng .htm để xem sổ mã của CDC.

**Accessible** (cách truy cập, điều kiện)

Tải qua HTTPS không cần tài khoản. Khi ngoại tuyến có thể trỏ NHANES_XPT đến bản sao đã tải. Chương trình dừng nếu tệp không khớp bản kiểm kê.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

XPORT đọc bằng pandas, xuất CSV UTF-8. Đổi giờ phút sang phút từ nửa đêm, thời lượng sang giờ. Xem [từ điển biến](../data/variables.md).

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Có mốc khảo sát, điều kiện sử dụng, phiên bản gói, quy tắc ghép và mô hình. Không thể suy ra độ chính xác giờ ngủ riêng của từng người từ phiếu tự báo cáo.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

[Thiếu ở nguồn sau ghép](../reports/tables/missing_raw.csv) tính trên 15.560 người trước khi xử lý mã từ chối. [Thiếu sau mã hóa](../reports/tables/thieu_bien.csv) tính trên 8.313 người đủ tiêu chuẩn. Thiếu thu nhập 1.138 (13,69%), rượu bia 538 (6,47%), BMI 151 (1,82%). Có 369 người chỉ thiếu biến rượu bia. Các nhóm thiếu chồng lấp.

Một số câu hỏi chỉ áp dụng cho độ tuổi hay nhóm đủ điều kiện nhất định. Không coi mọi ô trống là ngẫu nhiên hoàn toàn (MCAR). Bù thiếu giả định MAR theo thông tin quan sát được. Nếu xác suất từ chối còn phụ thuộc thu nhập thật thì MNAR vẫn có thể xảy ra. Không bù kết cục hoặc giờ ngủ.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

Kiểm tra định dạng đồng hồ, mã đặc biệt và ca ngủ qua nửa đêm. Trong 8.313 người, cả hai thời lượng tính từ giờ phút đều lệch không quá 15 phút so với biến CDC làm tròn. [Phạm vi](../reports/tables/ranges.csv) gồm BMI 14,2–92,3 kg/m² và WCS từ −6 đến 9 giờ. Giữ BMI dương đã công bố, không tự cắt ngọn. Thử lại với cả hai giấc ngủ dài 4–12 giờ. Số 0 XPORT có thể được đọc thành 5,4 × 10⁻⁷⁹. Mã trả trị tuyệt đối dưới 10⁻⁶⁵ về 0 trước khi lọc trọng số.

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

Xem [luồng chọn mẫu](../reports/tables/chon_mau.csv). Từ 15.560, loại lần lượt 1.260 không đạt điều kiện thiết kế, 5.756 dưới 20 tuổi, 15 thiếu kết cục, 182 thiếu mốc giờ và 34 ngoài khoảng thời lượng. Còn 8.313, trong đó loại thêm 1.652 thiếu ít nhất một biến điều chỉnh để còn 6.661. Số người bị loại tính tuần tự.

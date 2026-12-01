# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH02", "KH01"], 2)| ["KH01"]| []| Sai| ["KH01"] / ["KH01"]|
| 2 | (["KH01", "kh01 ", " KH01"], 2)| ["KH01"]| []| Sai| ["KH01"] / ["KH01"]|
| 3 | (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)| ["KH02", "KH09"]| ["KH09", "KH02"]| Sai| ["KH02", "KH09"] / ["KH02", "KH09"]|
| 4 | (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)| ["KH01", "KH03"]| []| Sai| ["KH01", "KH03"] / ["KH01", "KH03"]|
| 5 | ([], 2)| []| []| Đúng| [] / []|
| 6 | (["kh02", "KH01", " KH02 "], 1)| ["KH01", "KH02"]| []| Sai| ["KH01", "KH02"] / ["KH01", "KH02"]|

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | (["KH01", "KH02", "KH01"], 2)| Dòng 10: buyers.count(b) > min_orders| Đề yêu cầu "từ min_orders đơn trở lên" (>=), mã AI dùng > nên bỏ sót khách có đúng min_orders đơn|
| 2 | (["KH01", "kh01 ", " KH01"], 2)| Dòng 9–10: duyệt & đếm trực tiếp trên buyers| Không chuẩn hóa chữ hoa và xóa khoảng trắng thừa|
| 3 | (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)| Dòng 12: return result| Không sắp xếp result tăng dần theo mã khách, giữ nguyên thứ tự xuất hiện đầu tiên|

### Chạy tay lỗi 1
Dữ liệu: buyers = ["KH01", "KH02", "KH01"], min_orders = 2

Lượt 1 (b = "KH01"): count("KH01") = 2 → 2 > 2 Sai → result = []
Lượt 2 (b = "KH02"): count("KH02") = 1 → 1 > 2 Sai → result = []
Lượt 3 (b = "KH01"): count("KH01") = 2 → 2 > 2 Sai → result = []
Trả về [] (sai; đúng phải là ["KH01"]).

### Chạy tay lỗi 2
Dữ liệu: buyers = ["KH01", "KH02", "KH01"], min_orders = 2

Lượt 1 (b = "KH01"): count("KH01") = 2 → 2 > 2 Sai → result = []
Lượt 2 (b = "KH02"): count("KH02") = 1 → 1 > 2 Sai → result = []
Lượt 3 (b = "KH01"): count("KH01") = 2 → 2 > 2 Sai → result = []
Trả về [] (sai; đúng phải là ["KH01"]).

### Chạy tay lỗi 3
Dữ liệu: buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], min_orders = 2

Lượt 1 (b = "KH09"): count("KH09") = 3 > 2 và chưa có trong result → result = ["KH09"]
Lượt 2–3 (b = "KH09"): đã có trong result → bỏ qua
Lượt 4 (b = "KH02"): count("KH02") = 3 > 2 và chưa có trong result → result = ["KH09", "KH02"]
Lượt 5–6 (b = "KH02"): đã có trong result → bỏ qua
Trả về ["KH09", "KH02"] (sai thứ tự; đúng phải là ["KH02", "KH09"]).

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: n^2

Số lần so sánh của `in result`: tối đa n(n - 1) / 2 khi mọi khách thỏa mãn, 0 khi không khách nào thỏa mãn

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: ... giây (Python ..., máy ...)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa| Chuẩn hóa strip().upper() sang list mới trước khi duyệt, không sửa list gốc|
| `buyers.count(b) > min_orders` | Sửa| Đổi thành cleaned.count(b) >= min_orders|
| `b not in result` và `append` | Giữ| Tránh trùng mã khách trong result|
| Giá trị trả về `result` | Sửa| Thêm result.sort() để xếp tăng dần|
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ| Sai: thực tế là O(n²) thời gian và O(n) bộ nhớ phụ|

## 5. Giải pháp thứ hai

Ý tưởng:huẩn hóa sang list mới cleaned, gọi cleaned.sort() để các đơn cùng khách nằm liền kề, rồi duyệt 1 lượt đếm từng đoạn liên tiếp >= min_orders

Mã giả

cleaned = [b.strip().upper() cho mỗi b trong buyers]

sắp xếp cleaned tăng dần

duyệt 1 lượt đếm số phần tử giống nhau liên tiếp:

      nếu count >= min_orders -> thêm vào result

trả về result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2)| O(n log n)|
| Bộ nhớ phụ (Big-O) | O(n)| O(n)|
| Thời gian đo với 50.000 đơn | | |
| Dễ đọc | Rất ngắn, dễ đọc| Rõ ràng|
| Phù hợp với 100 đơn / 50.000 đơn | Ổn với 100 / Quá chậm với 50.000| Tốt cho cả 100 và 50.000|

Giải pháp chọn cho báo cáo quý và lý do: Giải pháp thứ hai vì nhanh hơn hàng trăm lần với 50.000 đơn (O(n log n) so với O(n²)) và mở rộng tốt khi dữ liệu tăng.

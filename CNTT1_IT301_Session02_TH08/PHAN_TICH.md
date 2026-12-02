# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|| 1. Xem lô voucher | Không có (hoặc chọn tùy chọn xem danh sách / tổng giá trị lô) | Danh sách các voucher dạng `mã \| giá_trịk` cùng tổng giá trị toàn bộ lô (`total_value`, đơn vị nghìn đồng) | `"Danh sách voucher trống"` (nếu lô chưa có phần tử nào) |
| 2. Phát thêm voucher (`issue`) | Mã voucher (`str`), Giá trị (`str` chuyển sang `int` thuộc `(10, 20, 50, 100)`) | Xác nhận phát thành công voucher `[mã, giá_trị]` vào cuối lô (cho phép phát trùng mã) | `"Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ"`<br>`"Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"` |
| 3. Tìm mã voucher phát trùng | Không có (hoặc chọn chạy theo Giải pháp 1 / Giải pháp 2) | Danh sách các bộ `(mã, số_lần_xuất_hiện)` của các mã lặp $\ge 2$ lần, sắp xếp tăng dần theo mã | `"Không có mã voucher nào bị phát trùng"` (nếu tất cả các mã đều chỉ xuất hiện 1 lần) |
| 4. Đo hiệu năng (`benchmark`) | Không nhập thêm (chạy tự động trên `make_big_vouchers(n)` với `n = 1.000, 2.000, 4.000`) | Bảng so sánh thời gian thực thi (đơn vị `ms`) của Giải pháp 1 và Giải pháp 2 theo từng kích thước `n` | Không có bẫy nhập liệu (dữ liệu giả lập sinh tự động) |
| Menu chính | Lựa chọn chức năng (`str`: `"1"`, `"2"`, `"3"`, `"4"`, `"5"` để thoát) | Điều hướng vào chức năng tương ứng hoặc thoát chương trình | `"Lựa chọn không hợp lệ, vui lòng nhập lại"` |

## 2. Luồng chương trình
1. **Khởi tạo:** Nạp lô voucher mẫu ban đầu từ `make_vouchers()` (tạo bản sao độc lập từ `SAMPLE_VOUCHERS` để tránh làm thay đổi dữ liệu gốc).
2. **Vòng lặp Menu chính:** Hiển thị các chức năng quản lý & kiểm tra voucher, đọc lựa chọn từ người dùng (`input().strip()`).
3. **Điều hướng & Xử lý ngoại lệ:**
   - **Chọn 1 (Xem lô & tổng giá trị):** Duyệt in từng voucher trong lô và gọi `total_value(vouchers)` để hiển thị tổng giá trị (nghìn đồng).
   - **Chọn 2 (Phát thêm voucher):** Nhận `code_text` và `value_text`, gọi `issue(vouchers, code_text, value_text)` trong khối `try...except ValueError`. Hàm kiểm tra độ dài 8 ký tự chữ/số bắt đầu bằng `"LZ"` và giá trị nằm trong `(10, 20, 50, 100)`; nếu hợp lệ thì thêm vào cuối lô, nếu sai thì bắt ngoại lệ và in thông báo lỗi (lô giữ nguyên).
   - **Chọn 3 (Tìm mã phát trùng):** Gọi `find_duplicates_v2(vouchers)` (hoặc `v1`) để lọc các mã xuất hiện từ 2 lần trở lên, sắp xếp tăng dần theo mã và in kết quả.
   - **Chọn 4 (So sánh hiệu năng):** Gọi `benchmark([1000, 2000, 4000])` để đo thời gian chạy của hai giải pháp bằng `timeit` và in bảng đối chiếu.
   - **Chọn 5:** Thoát vòng lặp và kết thúc chương trình.
## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1
Dùng danh sách phụ `seen` để đánh dấu các mã đã xét qua nhằm tránh ghi nhận lặp lại. Nếu `count >= 2` và mã chưa có trong `seen`, thêm bộ `(i, count)` vào danh sách kết quả, sau đó dùng `sorted(..., key=lambda x: x[0])` để sắp xếp tăng dần theo tên mã mà không làm thay đổi `vouchers` gốc.
### Giải pháp 2
Khi duyệt từng voucher, lấy `code = i[0]`; nếu `code` đã tồn tại trong `counts` thì tăng bộ đếm lên `1`, ngược lại khởi tạo bằng `1`. Sau khi đếm xong, duyệt qua các khóa trong `counts`, lấy những mã có `counts[code] >= 2` đưa vào danh sách `(code, counts[code])` rồi dùng `sorted(..., key=lambda x: x[0])` để sắp xếp tăng dần theo mã.
## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | Chậm: O(n^2) do lồng `.count()` bên trong vòng lặp `for` (thời gian tăng khoảng 4 lần khi `n` tăng gấp đôi) | Rất nhanh: O(n + k \log k) (trung bình $O(n)$ cho bước đếm, tra cứu dict O(1), thời gian chỉ tăng khoảng 2 lần khi `n` tăng gấp đôi) |
| Bộ nhớ phụ | O(n) (tạo thêm list `codes` chứa $n$ phần tử, list `seen` và list kết quả) | O(k) với k \le n là số mã duy nhất (chỉ lưu mỗi mã một khóa trong `dict` `counts`, không cần nhân bản toàn bộ list mã) |
| Độ dễ đọc | Dễ hiểu trực quan theo tư duy đếm thủ công, nhưng điều kiện kiểm tra `seen` và `len(lst)` dễ rối khi viết | Rất mạch lạc, tách bạch rõ ràng 2 bước: (1) đếm tần suất bằng `dict`, (2) lọc và sắp xếp |
| Dễ bảo trì | Khó mở rộng; nếu cần thống kê thêm thông tin (như tổng tiền bị phát trùng theo từng mã) phải quét lại nhiều lần | Dễ bảo trì và mở rộng; chỉ cần sửa cấu trúc giá trị lưu trong `dict` mà vẫn giữ nguyên 1 lượt duyệt |
| Phù hợp lô 200.000 mã | **Không phù hợp** gây treo máy | **Phù hợp** chạy nhanh hơn mất khoang vài mili giây|

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 89.5234| 1.5636|
| 2.000 | 218.1025| 1.2669|
| 4.000 | 872.7260| 2.8547|

Lựa chọn và lý do:
lựa chọn giải pháp 2 do chạy nhanh hơn trung bình xấp xỉ trăm lần so với cách 1 
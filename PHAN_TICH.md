# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem quầy thuốc | Không có | Mỗi thuốc: i. mã | tên | số hộp hộp; cuối danh sách in size, capacity và số lần chép | Quầy rỗng vẫn in Đang lưu 0/1 ô, đã chép 0 lần |
| Nhập thuốc | Mã LC + 3 chữ số, tên, số hộp nguyên dương | Mã đã có: cộng hộp; mã mới: thêm cuối danh sách | Mã sai: Mã thuốc phải có dạng LC và 3 chữ số; số hộp sai: Số hộp phải là số nguyên dương; tên mới để trống: Tên thuốc không được để trống |
| Tra cứu | Mã thuốc | Vị trí, tên, số hộp và số lần so sánh | Không có mã: Không có thuốc này (so sánh <k> mã). |
| Bán thuốc | Mã thuốc, số hộp nguyên dương | Trừ tồn kho; bán hết vẫn giữ thuốc với số lượng 0 | Mã không tồn tại: Không có thuốc <MÃ>; số lượng sai: Số hộp phải là số nguyên dương; bán quá tồn: Không đủ hàng: còn <n> hộp |
| Thoát | Chọn 5 | Đã đóng quầy. Chúc sức khỏe! | Menu khác 1–5 hoặc nhập chữ: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Mã và tên được bỏ khoảng trắng ở hai đầu; mã được chuyển sang chữ hoa. Nhập thuốc có mã đã có sẽ bỏ qua tên và chỉ cộng số hộp.

## 2. Luồng chương trình

1. Tạo DrugArray sức chứa 1, nạp ba thuốc mẫu, sau đó đặt copies và checks về 0.
2. In menu và nhận lựa chọn đến khi chọn 5.
3. Chức năng 1 duyệt từ chỉ số 0 đến size - 1; không đọc các ô trống.
4. Chức năng 2 xác thực mã và số lượng. Tìm mã: nếu có thì cộng số hộp, nếu chưa có thì kiểm tra tên và thêm vào mảng.
5. Chức năng 3 đặt checks về 0, tìm lần lượt từng thuốc và in vị trí cùng số phép so sánh.
6. Chức năng 4 tìm thuốc, xác thực lượng bán, kiểm tra tồn kho rồi mới trừ số hộp. Lỗi không làm thay đổi tồn kho.
7. Lỗi dữ liệu được bắt ở menu và in thành Lỗi: <thông báo>, vòng lặp tiếp tục.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | Size sau khi thêm | Capacity sau khi thêm | Copies tích lũy |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Mỗi lần tăng vùng lưu trữ, chương trình chép size phần tử cũ. Với n lần thêm, tổng số lần chép nhỏ hơn 2n; vì vậy thêm trung bình là O(1), dù lần thêm làm đầy mảng có thể tốn O(n).

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| Đọc hoặc gán theo chỉ số | O(1) | Truy cập trực tiếp một ô |
| Thêm một phần tử thông thường | O(1) | Gán vào ô cuối còn trống |
| Thêm khi phải tăng capacity | O(n) | Chép các phần tử đang có |
| Thêm n phần tử, trung bình mỗi lần | O(1) | Tổng số phần tử chép nhỏ hơn 2n |
| Tìm mã | O(n) | Có thể phải so sánh tất cả thuốc |
| Tạo danh sách items() | O(n) | Đọc lần lượt size phần tử |


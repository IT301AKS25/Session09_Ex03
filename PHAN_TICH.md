# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng     | Input            | Output khi hợp lệ                 | Trường hợp lỗi                                                                        |
| ------------- | ---------------- | --------------------------------- | ------------------------------------------------------------------------------------- |
| Xem toàn bộ   | Lựa chọn 1       | Danh sách khách và tổng số khách  | Menu phụ sai: Lựa chọn không hợp lệ.                                                  |
| Xem một trang | Vị trí bắt đầu   | Tối đa 3 khách kèm vị trí         | Không phải số nguyên: Vị trí phải là số nguyên; ngoài phạm vi: Vị trí phải từ 1 đến n |
| Đặt cọc       | Mã khách         | Mã khách và vị trí cuối danh sách | Mã sai định dạng hoặc trùng                                                           |
| Chèn ưu tiên  | Mã khách, vị trí | Mã khách và vị trí được chèn      | Mã sai, mã trùng, vị trí sai                                                          |
| Hủy suất      | Vị trí           | Mã khách và vị trí đã hủy         | Danh sách trống hoặc vị trí sai                                                       |
| Thoát         | Lựa chọn 5       | Thông báo thoát chương trình      | Không có                                                                              |

### Các thông báo lỗi

- Mã không hợp lệ: `Mã khách phải có dạng KH và 3 chữ số`
- Mã trùng: `Khách <mã> đã có trong danh sách`
- Vị trí không phải số nguyên: `Vị trí phải là số nguyên`
- Vị trí ngoài phạm vi: `Vị trí phải từ 1 đến <giới hạn>`
- Hủy danh sách trống: `Danh sách đặt cọc đang trống`
- Menu sai: `Lựa chọn không hợp lệ.`

## 2. Luồng chương trình

### Khởi tạo

1. Tạo danh sách liên kết đơn bằng make_list().
2. Khởi tạo head và tail.
3. Thêm các khách KH101 đến KH105.

### Chức năng xem danh sách

1. Người dùng chọn xem toàn bộ hoặc xem một trang.
2. Nếu chọn toàn bộ, duyệt từ head và in danh sách, tổng số khách.
3. Nếu chọn một trang, kiểm tra vị trí bắt đầu.
4. Duyệt đến vị trí bắt đầu.
5. Lấy tối đa 3 khách và trả về kết quả.

### Chức năng đặt cọc

1. Nhập mã khách.
2. Chuẩn hóa mã thành chữ hoa và bỏ khoảng trắng.
3. Kiểm tra định dạng mã.
4. Kiểm tra mã đã tồn tại.
5. Tính vị trí cuối danh sách.
6. Gọi add_last() để thêm khách.
7. Trả về mã khách và vị trí.

### Chức năng chèn khách ưu tiên

1. Nhập mã khách và vị trí.
2. Kiểm tra mã trước.
3. Tính số khách hiện tại.
4. Kiểm tra vị trí từ 1 đến n + 1.
5. Gọi insert_at(position - 1, code).
6. Cập nhật head hoặc tail nếu cần.
7. Trả về kết quả.

### Chức năng hủy suất

1. Kiểm tra danh sách có rỗng không.
2. Tính số khách hiện tại.
3. Kiểm tra vị trí từ 1 đến n.
4. Gọi remove_at(position - 1).
5. Cập nhật head hoặc tail nếu cần.
6. Trả về mã khách và vị trí.

## 3. Sơ đồ con trỏ khi chèn và hủy

### 3.1. Chèn vào đầu

Trước:

head
|
A -> B -> C -> None
|
tail

Sau khi chèn X:

head
|
X -> A -> B -> C -> None
|
tail

Thay đổi:

- new_node.next = head
- head = new_node
- tail không thay đổi.
- Nếu danh sách rỗng, head và tail cùng trỏ tới X.

### 3.2. Chèn vào giữa

Trước:

A -> B -> C -> None
|
current

Chèn X sau B:

A -> B -> X -> C -> None

Thay đổi:

- new_node.next = current.next
- current.next = new_node
- head và tail không thay đổi.

### 3.3. Chèn vào cuối

Trước:

A -> B -> C -> None
|
tail

Sau:

A -> B -> C -> X -> None
|
tail

Thay đổi:

- new_node.next = None
- tail.next = new_node
- tail = new_node.

### 3.4. Hủy vị trí cuối

Trước:

A -> B -> C -> None
|
tail

Sau:

A -> B -> None
|
tail

Thay đổi:

- Tìm node đứng trước node cuối.
- current.next = None
- tail = current.

Nếu xóa node duy nhất:

- head = None
- tail = None.

## 4. Số node đi qua và Big-O

Gọi n là số node hiện tại, k là vị trí cần thao tác (đếm từ 1).

| Phương thức      | Số node đi qua   | Big-O                           |
| ---------------- | ---------------- | ------------------------------- |
| count            | n                | O(n)                            |
| get(k - 1)       | k                | O(k), tối đa O(n)               |
| insert_at(k - 1) | k - 1            | O(k), tối đa O(n)               |
| remove_at(k - 1) | k - 1            | O(k), tối đa O(n)               |
| page(k)          | k - 1 + tối đa 3 | O(n) trong trường hợp tổng quát |
| add_last         | Không cần duyệt  | O(1)                            |

Lưu ý: Các hàm nghiệp vụ có thể cần gọi count() để kiểm tra giới hạn, vì vậy tổng thời gian thực tế của một thao tác có thể là O(n).

## 5. So với list Python

### Chèn ở vị trí 1

Danh sách liên kết đơn:

- Chỉ cần tạo node mới.
- Cho node mới trỏ tới head cũ.
- Cập nhật head.
- Không phải di chuyển các node khác.
- Thời gian O(1).

List Python:

- Phải dịch chuyển các phần tử hiện tại sang phải.
- Có thể phải cấp phát lại vùng nhớ.
- Thời gian O(n).

### Kết luận

Danh sách liên kết đơn phù hợp khi cần thêm hoặc xóa node ở đầu mà không phải dịch chuyển các phần tử.

Tuy nhiên, truy cập theo vị trí phải duyệt từ head nên chậm hơn list Python.

Việc duy trì tail giúp thêm node vào cuối với độ phức tạp O(1).


"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS."""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số node bằng cách duyệt từ head."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        """Thêm node vào cuối danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị tại chỉ số index."""
        if not isinstance(index, int) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        position = 0

        while current is not None:
            if position == index:
                return current.value

            current = current.next
            position += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn node tại chỉ số index."""
        if not isinstance(index, int) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Chèn vào đầu
        if index == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node
            return

        # Tìm node đứng trước vị trí cần chèn
        current = self.head

        for _ in range(index - 1):
            if current is None:
                raise IndexError("Chỉ số ngoài phạm vi")
            current = current.next

        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node.next = current.next
        current.next = new_node

        # Chèn vào cuối thì cập nhật tail
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node tại chỉ số index và trả về giá trị."""
        if not isinstance(index, int) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xóa node đầu
        if index == 0:
            if self.head is None:
                raise IndexError("Chỉ số ngoài phạm vi")

            removed = self.head
            self.head = self.head.next

            # Nếu danh sách hết phần tử
            if self.head is None:
                self.tail = None

            return removed.value

        # Tìm node đứng trước node cần xóa
        current = self.head

        for _ in range(index - 1):
            if current is None:
                raise IndexError("Chỉ số ngoài phạm vi")
            current = current.next

        if current is None or current.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        removed = current.next
        current.next = removed.next

        # Xóa node cuối thì lùi tail
        if current.next is None:
            self.tail = current

        return removed.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Chuẩn hóa và kiểm tra mã khách."""
    code = text.strip().upper()

    # Kiểm tra định dạng KH + 3 chữ số
    if (
        len(code) != 5
        or code[:2] != "KH"
        or not all("0" <= char <= "9" for char in code[2:])
    ):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # Kiểm tra mã đã tồn tại
    current = customers.head

    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next

    return code


def parse_position(text, largest):
    """Chuyển vị trí nhập thành số nguyên hợp lệ."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    """Thêm khách đặt cọc vào cuối danh sách."""
    code = check_code(customers, text)

    position = customers.count() + 1
    customers.add_last(code)

    return code, position


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí được chọn."""
    # Kiểm tra mã trước vị trí
    code = check_code(customers, text)

    largest = customers.count() + 1
    position = parse_position(position_text, largest)

    customers.insert_at(position - 1, code)

    return code, position


def cancel_at(customers, position_text):
    """Hủy suất đặt cọc theo vị trí."""
    if customers.head is None:
        raise ValueError("Danh sách đặt cọc đang trống")

    largest = customers.count()
    position = parse_position(position_text, largest)

    code = customers.remove_at(position - 1)

    return code, position


def page(customers, start_text):
    """Lấy tối đa 3 khách từ vị trí bắt đầu."""
    largest = customers.count()
    start = parse_position(start_text, largest)

    result = []
    current = customers.head
    position = 1

    # Đi đến vị trí bắt đầu
    while position < start:
        current = current.next
        position += 1

    # Lấy tối đa PAGE_SIZE khách
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1

    return result

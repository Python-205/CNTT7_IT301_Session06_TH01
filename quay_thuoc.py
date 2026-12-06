"""Nghiệp vụ quầy thuốc Long Châu lưu thuốc bằng mảng động tự cài."""

import re


class DrugArray:
    """Mảng động có capacity ban đầu là 1 và tăng gấp đôi khi đầy."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        """Trả về số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Trả về số ô hiện có."""
        return self._capacity

    def get(self, i):
        """Lấy phần tử tại chỉ số hợp lệ."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self):
        """Tạo vùng lưu trữ gấp đôi và chép các thuốc hiện có."""
        new_capacity = self._capacity * 2
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self.copies += self._size
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm thuốc vào cuối; nếu đầy thì tăng gấp đôi capacity."""
        if self._size == self._capacity:
            self._resize()
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Tìm mã không phân biệt hoa thường và đếm từng lần so sánh."""
        wanted = str(code).strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == wanted:
                return i
        return None

    def items(self):
        """Trả về bản sao các thuốc, không bao gồm ô trống."""
        result = []
        for i in range(self._size):
            result.append(self._data[i])
        return result


SAMPLE = [
    ["LC101", "Panadol Extra", 24],
    ["LC102", "Berberin", 15],
    ["LC103", "Vitamin C 500mg", 40],
]


def make_shelf():
    """Tạo quầy có sẵn ba thuốc mẫu."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = 0
    shelf.checks = 0
    return shelf


def _quantity(qty_text):
    """Đổi số hộp sang số nguyên dương."""
    try:
        qty = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số hộp phải là số nguyên dương")
    if qty <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return qty


def receive(shelf, code, name, qty_text):
    """Nhập thuốc mới hoặc cộng số hộp cho thuốc đã có."""
    normalized_code = str(code).strip().upper()
    if re.fullmatch(r"LC\d{3}", normalized_code) is None:
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")

    qty = _quantity(qty_text)
    position = shelf.find(normalized_code)
    if position is not None:
        item = shelf.get(position)
        item[2] += qty
        return "cộng", item

    normalized_name = str(name).strip()
    if not normalized_name:
        raise ValueError("Tên thuốc không được để trống")
    item = [normalized_code, normalized_name, qty]
    shelf.append(item)
    return "thêm", item


def sell(shelf, code, qty_text):
    """Bán số hộp hợp lệ của một thuốc và trả về thuốc sau khi bán."""
    normalized_code = str(code).strip().upper()
    if re.fullmatch(r"LC\d{3}", normalized_code) is None:
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")

    position = shelf.find(normalized_code)
    if position is None:
        raise ValueError(f"Không có thuốc {normalized_code}")

    qty = _quantity(qty_text)
    item = shelf.get(position)
    if qty > item[2]:
        raise ValueError(f"Không đủ hàng: còn {item[2]} hộp")
    item[2] -= qty
    return item


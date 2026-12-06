"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""

from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """In danh sách thuốc và thông tin capacity."""
    for i in range(shelf.size()):
        code, name, qty = shelf.get(i)
        print(f"{i + 1}. {code} | {name} | {qty} hộp")
    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def main():
    """Chạy vòng lặp menu cho đến khi người dùng chọn thoát."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            qty_text = input("Số hộp: ")
            try:
                action, item = receive(shelf, code, name, qty_text)
                if action == "thêm":
                    print(f"Đã thêm mới {item[0]}: còn {item[2]} hộp.")
                else:
                    print(f"Đã cộng thêm {item[0]}: còn {item[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Mã thuốc cần tra: ")
            shelf.checks = 0
            position = shelf.find(code)
            if position is None:
                print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
            else:
                item = shelf.get(position)
                print(
                    f"Vị trí {position + 1}: {item[1]}, còn {item[2]} hộp "
                    f"(so sánh {shelf.checks} mã)."
                )
        elif choice == "4":
            code = input("Mã thuốc cần bán: ")
            qty_text = input("Số hộp: ")
            try:
                item = sell(shelf, code, qty_text)
                print(f"Đã bán {item[0]}: còn {item[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()


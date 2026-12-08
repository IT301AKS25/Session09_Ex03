
"""Chương trình menu dòng lệnh đặt cọc CellphoneS."""

from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""
    customers = make_list()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            choice = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        match choice:

            # Chức năng 1: Xem danh sách
            case 1:
                print("1. Toàn bộ  2. Một trang 3 khách")
                choice_show = input("Chọn cách xem: ").strip()

                if choice_show == "1":
                    print(customers.to_text())
                    print(f"Tổng: {customers.count()} khách")

                elif choice_show == "2":
                    start_text = input("Từ vị trí: ")

                    try:
                        result = page(customers, start_text)

                        for position, code in result:
                            print(f"{position}. {code}")

                    except ValueError as error:
                        print(f"Lỗi: {error}")

                else:
                    print("Lựa chọn không hợp lệ.")

            # Chức năng 2: Khách đặt cọc
            case 2:
                code_text = input("Mã khách: ")

                try:
                    code, position = deposit(customers, code_text)
                    print(
                        f"Đã nhận cọc của {code}, vị trí {position}."
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")

            # Chức năng 3: Chèn khách ưu tiên
            case 3:
                code_text = input("Mã khách: ")
                position_text = input("Vị trí muốn chèn: ")

                try:
                    code, position = prioritize(
                        customers, code_text, position_text
                    )
                    print(f"Đã chèn {code} vào vị trí {position}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            # Chức năng 4: Hủy suất theo vị trí
            case 4:
                position_text = input("Vị trí muốn hủy: ")

                try:
                    code, position = cancel_at(
                        customers, position_text
                    )
                    print(
                        f"Đã hủy suất của {code} (vị trí {position})."
                    )

                except ValueError as error:
                    print(f"Lỗi: {error}")

            # Chức năng 5: Thoát
            case 5:
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    value = input(prompt)
    try:
        return int(value)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def format_route(route):
    """Định dạng lộ trình với số thứ tự bắt đầu từ 1."""
    return " -> ".join(f"{index}. {stop}" for index, stop in enumerate(route, 1))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice not in {"1", "2", "3", "4", "5"}:
            if choice.isdigit():
                print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        try:
            if choice == "1":
                print(format_route(route))
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            elif choice == "4":
                print("1. Đảo ngược")
                print("2. Bắt đầu từ điểm thứ k")
                action = input("Chọn cách sắp lại (1-2): ").strip()
                if action == "1":
                    swaps = reverse_route(route)
                    print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
                elif action == "2":
                    pos = read_pos("Bắt đầu từ điểm thứ: ")
                    swaps = rotate_route(route, pos)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                else:
                    print("Lựa chọn không hợp lệ.")
            else:
                print("Chúc tài xế giao hàng thuận lợi!")
                break
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from nang_hang import TIERS, add_passenger, make_waitlist, priority_list, upgrade


def print_menu():
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_priority(waitlist):
    for number, passenger in enumerate(priority_list(waitlist), 1):
        code, name, tier, points, check_in = passenger
        print(f"{number}. {code} {name} | {tier} | {points} điểm | {check_in}")


def receive_passenger(waitlist):
    code = input("Mã hành khách: ")
    name = input("Tên: ")
    tier = input("Hạng thẻ: ")
    points_text = input("Điểm tích lũy: ")
    check_in = input("Giờ check-in (HH:MM): ")
    try:
        points = int(points_text)
    except ValueError:
        points = None
    success, message = add_passenger(waitlist, code, name, tier, points, check_in)
    print(message if success else f"Lỗi: {message}")


def give_upgrade(waitlist):
    if not waitlist:
        print("Lỗi: Danh sách chờ đang trống")
        return waitlist
    seats_text = input("Số ghế trống: ")
    try:
        seats = int(seats_text)
    except ValueError:
        seats = 0
    success, _upgraded, remaining, message = upgrade(waitlist, seats)
    if not success:
        print(f"Lỗi: {message}")
        return waitlist
    print(message)
    return remaining


def main():
    waitlist = make_waitlist()
    print_menu()
    while True:
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            show_priority(waitlist)
        elif choice == "2":
            receive_passenger(waitlist)
        elif choice == "3":
            waitlist = give_upgrade(waitlist)
        elif choice == "4":
            break
        else:
            print("Lỗi: Chức năng phải từ 1 đến 4")
        print("\n[menu chính]")
        print_menu()


if __name__ == "__main__":
    main()

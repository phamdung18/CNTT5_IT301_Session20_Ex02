import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from nang_hang import add_passenger, make_waitlist, priority_list, upgrade


def run_checks():
    waitlist = make_waitlist()
    original = list(waitlist)
    ordered = priority_list(waitlist)
    assert [passenger[0] for passenger in ordered] == [
        "VN1003", "VN1007", "VN1004", "VN1002", "VN1005", "VN1001", "VN1006"
    ]
    assert waitlist == original

    assert add_passenger(waitlist, "vn1008", "Long", "VÀNG", 88000, "06:30") == (
        True, "Đã thêm VN1008"
    )
    assert add_passenger(waitlist, "bad", "Long", "Vàng", 1, "07:00")[1] == (
        "Mã hành khách phải có dạng VN và 4 chữ số"
    )
    assert add_passenger(waitlist, "VN1002", "Bình", "Vàng", 1, "06:00")[1] == (
        "Hành khách đã trong danh sách chờ: VN1002"
    )

    success, upgraded, remaining, message = upgrade(waitlist, 2)
    assert success and [item[0] for item in upgraded] == ["VN1003", "VN1007"]
    assert message == "Còn 6 hành khách chờ"
    assert [item[0] for item in remaining] == [
        "VN1004", "VN1002", "VN1005", "VN1001", "VN1006", "VN1008"
    ]
    print("4 mục kiểm tra đều đạt")


if __name__ == "__main__":
    run_checks()

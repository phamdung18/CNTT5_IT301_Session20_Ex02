import re


TIERS = ["Bạch kim", "Vàng", "Titan", "Bạc", "Thường"]
TIER_RANK = {tier: rank for rank, tier in enumerate(TIERS)}


def make_waitlist():
    """Tạo danh sách chờ mẫu cho chuyến VN220."""
    return [
        ("VN1003", "Chi", "Bạch kim", 150000, "07:20"),
        ("VN1007", "Khánh", "Vàng", 120000, "07:05"),
        ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
        ("VN1002", "Bình", "Vàng", 88000, "06:55"),
        ("VN1005", "Giang", "Titan", 61000, "06:10"),
        ("VN1001", "An", "Bạc", 52000, "06:40"),
        ("VN1006", "Hà", "Thường", 0, "06:05"),
    ]


def normalize_tier(tier):
    if not isinstance(tier, str):
        return None
    normalized = tier.strip().casefold()
    for known_tier in TIERS:
        if known_tier.casefold() == normalized:
            return known_tier
    return None


def check_code(code):
    return isinstance(code, str) and re.fullmatch(r"VN\d{4}", code, re.IGNORECASE) is not None


def check_time(check_in):
    if not isinstance(check_in, str) or re.fullmatch(r"\d{2}:\d{2}", check_in) is None:
        return False
    hour, minute = map(int, check_in.split(":"))
    return 0 <= hour <= 23 and 0 <= minute <= 59


def priority_key(passenger):
    code, _name, tier, points, check_in = passenger
    return TIER_RANK[tier], -points, check_in, code


def priority_list(waitlist):
    """Trả bản sao đã xếp ưu tiên, không sửa waitlist."""
    return sorted(waitlist, key=priority_key)


def add_passenger(waitlist, code, name, tier, points, check_in):
    """Kiểm tra và thêm hành khách; trả (thành công, thông báo)."""
    code = code.upper() if isinstance(code, str) else code
    if not check_code(code):
        return False, "Mã hành khách phải có dạng VN và 4 chữ số"
    if any(passenger[0] == code for passenger in waitlist):
        return False, f"Hành khách đã trong danh sách chờ: {code}"
    if not isinstance(name, str) or not name.strip():
        return False, "Tên hành khách không được để trống"
    canonical_tier = normalize_tier(tier)
    if canonical_tier is None:
        return False, "Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường"
    if isinstance(points, bool) or not isinstance(points, int) or not 0 <= points <= 10000000:
        return False, "Điểm tích lũy phải là số nguyên từ 0 đến 10000000"
    if not check_time(check_in):
        return False, "Giờ check-in phải có dạng HH:MM"

    waitlist.append((code, name.strip(), canonical_tier, points, check_in))
    return True, f"Đã thêm {code}"


def upgrade(waitlist, seats):
    """Cấp ghế cho người đầu danh sách ưu tiên, giữ thứ tự đăng ký người còn lại."""
    count = len(waitlist)
    if count == 0:
        return False, [], list(waitlist), "Danh sách chờ đang trống"
    if isinstance(seats, bool) or not isinstance(seats, int) or not 1 <= seats <= count:
        return False, [], list(waitlist), f"Số ghế phải từ 1 đến {count}"

    selected_codes = {passenger[0] for passenger in priority_list(waitlist)[:seats]}
    upgraded = [passenger for passenger in priority_list(waitlist) if passenger[0] in selected_codes]
    remaining = [passenger for passenger in waitlist if passenger[0] not in selected_codes]
    return True, upgraded, remaining, f"Còn {len(remaining)} hành khách chờ"

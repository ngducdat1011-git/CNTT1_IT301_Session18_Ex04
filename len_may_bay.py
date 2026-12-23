"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = str(text).strip().upper()
    match = re.fullmatch(r"(\d{1,2})([A-F])", seat)
    if match is None or not 1 <= int(match.group(1)) <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return int(match.group(1)), match.group(2)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized = str(name).strip().casefold()
    for rank, group_name in enumerate(GROUPS):
        if normalized == group_name.casefold():
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_code = str(ticket).strip().upper()
    if re.fullmatch(r"VJ\d{4}", ticket_code) is None:
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")

    rank = group_rank(group)
    normalized_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    for passenger in passengers:
        old_row, old_letter = parse_seat(passenger[2])
        if (old_row, old_letter) == (row, letter):
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([ticket_code, normalized_group, normalized_seat])
    return ticket_code


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Sao chép từng bản ghi để kết quả không dùng chung các phần tử con.
    ordered = [passenger[:] for passenger in passengers]

    def passenger_key(passenger):
        row, letter = parse_seat(passenger[2])
        return (group_rank(passenger[1]), -row, letter)

    # Insertion sort tăng dần theo khóa: nhóm, hàng đảo chiều, chữ ghế.
    for index in range(1, len(ordered)):
        current = ordered[index]
        current_key = passenger_key(current)
        position = index - 1
        while position >= 0 and passenger_key(ordered[position]) > current_key:
            ordered[position + 1] = ordered[position]
            position -= 1
        ordered[position + 1] = current

    return ordered


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    count = len(passengers)
    value = str(k_text).strip()
    if not value.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {count}")
    number = int(value)
    if number < 1 or number > count:
        raise ValueError(f"Số khách phải từ 1 đến {count}")

    ordered = boarding_order(passengers)
    invited = [passenger[0] for passenger in ordered[:number]]
    invited_set = set(invited)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in invited_set]
    return invited

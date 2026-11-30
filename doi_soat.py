"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Chuan hoa sang list moi, sap xep tang dan roi so sanh. Thoi gian O(n log n), khong gian phu O(n)."""
    if len(ours) != len(carrier):
        return False
    if not ours:
        return True

    clean_ours = sorted(normalize_code(code) for code in ours)
    clean_carrier = sorted(normalize_code(code) for code in carrier)
    return clean_ours == clean_carrier


def same_orders_v2(ours, carrier):
    """Chuan hoa roi ghep cap tung ma, co list danh dau vi tri da dung. Thoi gian O(n^2), khong gian phu O(n)."""
    if len(ours) != len(carrier):
        return False
    if not ours:
        return True

    clean_ours = [normalize_code(code) for code in ours]
    clean_carrier = [normalize_code(code) for code in carrier]
    used = [False] * len(clean_carrier)

    for code in clean_ours:
        matched = False
        for i in range(len(clean_carrier)):
            if not used[i] and clean_carrier[i] == code:
                used[i] = True
                matched = True
                break
        if not matched:
            return False

    return True


def reconcile_message(ours, carrier):
    """Kiem tra so luong va list rong truoc, sau do dung giai phap 1 de doi soat. Thoi gian O(n log n)."""
    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."
    if not ours:
        return "Chưa có đơn để đối soát."
    if same_orders_v1(ours, carrier):
        return f"Khớp {len(ours)} đơn."
    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)

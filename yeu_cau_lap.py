"""Phát hiện yêu cầu đặt xe bị gửi lặp trên ứng dụng Xanh SM."""


def normalize(request):
    """Có sẵn. Yêu cầu chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return request.strip().upper()


def first_repeat_v1(requests):
    """Giải pháp 1: cặp (vị trí lần đầu, vị trí lặp) của yêu cầu lặp sớm nhất (vị trí đếm từ 1), không có thì None."""
    # Chuẩn hóa một lần rồi so sánh từng cặp; thời gian O(n^2), bộ nhớ phụ O(n).
    normalized_requests = []
    for request in requests:
        normalized_requests.append(normalize(request))

    for repeated_index in range(len(normalized_requests)):
        for first_index in range(repeated_index):
            if normalized_requests[repeated_index] == normalized_requests[first_index]:
                return first_index + 1, repeated_index + 1
    return None


def first_repeat_v2(requests):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    # Dict ghi vị trí gặp đầu tiên; mỗi yêu cầu tra cứu trung bình O(1), tổng thời gian O(n).
    first_positions = {}
    for current_index in range(len(requests)):
        normalized_request = normalize(requests[current_index])
        if normalized_request in first_positions:
            return first_positions[normalized_request], current_index + 1
        first_positions[normalized_request] = current_index + 1
    return None


def repeat_message(requests):
    """Dòng thông báo cho nhóm hỗ trợ."""
    repeated_pair = first_repeat_v2(requests)
    if repeated_pair is None:
        return f"Không có yêu cầu lặp trong {len(requests)} yêu cầu."

    first_position, repeated_position = repeated_pair
    repeated_request = normalize(requests[repeated_position - 1])
    return f"Yêu cầu thứ {repeated_position} ({repeated_request}) lặp lại yêu cầu thứ {first_position}."


if __name__ == "__main__":
    requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]
    print(first_repeat_v1(requests), first_repeat_v2(requests))
    print(repeat_message(requests))
    print(repeat_message(["KH001>NOIBAI", "KH001>MYDINH", "KH002>NOIBAI"]))
    print(repeat_message([]))
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    print(repeat_message(big))

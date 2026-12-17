# Phân tích và thiết kế: yêu cầu đặt xe lặp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `first_repeat_v1` | List chuỗi yêu cầu | Tuple (vị trí đầu, vị trí lặp), đếm từ 1; nếu không lặp thì None | Chuẩn hóa chữ thường và khoảng trắng trước khi so sánh; list rỗng, một phần tử và danh sách không lặp đều trả None |
| `first_repeat_v2` | List chuỗi yêu cầu | Cùng kiểu và kết quả với giải pháp 1 | Dùng mã đã chuẩn hóa để nhận ra yêu cầu viết khác kiểu; chọn vị trí lặp nhỏ nhất |
| `repeat_message` | List chuỗi yêu cầu | Chuỗi báo vị trí lặp và mã đã chuẩn hóa, hoặc thông báo không có lặp kèm số yêu cầu | Danh sách rỗng báo 0 yêu cầu; nếu nhiều mã lặp thì báo mã có vị trí lặp xuất hiện sớm nhất |

## 2. Giải pháp 1

Ý tưởng:

Chuẩn hóa từng yêu cầu một lần rồi lưu vào list mới. Với mỗi yêu cầu, lần lượt so sánh nó với các yêu cầu đứng trước; gặp cặp giống nhau đầu tiên thì trả vị trí. Cách này mất O(n²) thời gian trong trường hợp không có yêu cầu lặp và dùng O(n) bộ nhớ cho list đã chuẩn hóa.

Minh họa trên ví dụ ở mục 1:

List sau chuẩn hóa là KH001>NOIBAI, KH002>HOANKIEM, KH003>MYDINH, KH002>HOANKIEM, KH001>NOIBAI. Tới yêu cầu thứ 2 chưa có cặp để so. Yêu cầu thứ 3 so với yêu cầu 1 và 2, đều khác. Yêu cầu thứ 4 so với yêu cầu 1 thì khác, so với yêu cầu 2 thì giống; trả về (2, 4) và dừng.

Mã giả:

Chuẩn hóa tất cả yêu cầu vào một list mới.

Với mỗi vị trí lặp từ đầu tới cuối:

    So sánh yêu cầu ở vị trí đó với từng yêu cầu đứng trước.

    Nếu giống nhau thì trả vị trí đầu và vị trí lặp.

Nếu duyệt hết mà không giống nhau thì trả None.

## 3. Giải pháp 2

Ý tưởng:

Dùng dict lưu vị trí đầu tiên của mỗi yêu cầu đã chuẩn hóa. Khi duyệt từng yêu cầu, kiểm tra mã đó đã có trong dict chưa; nếu có thì trả vị trí cũ và vị trí hiện tại. Tra dict trung bình O(1), tổng thời gian trung bình O(n), bộ nhớ phụ O(n).

Minh họa trên ví dụ ở mục 1:

Sau yêu cầu 1, dict lưu KH001>NOIBAI ở vị trí 1. Sau yêu cầu 2, thêm KH002>HOANKIEM ở vị trí 2. Sau yêu cầu 3, thêm KH003>MYDINH ở vị trí 3. Yêu cầu thứ 4 chuẩn hóa thành KH002>HOANKIEM, tìm thấy vị trí 2 trong dict và trả (2, 4).

Mã giả:

Tạo dict rỗng.

Với mỗi yêu cầu theo thứ tự:

    Chuẩn hóa yêu cầu.

    Nếu yêu cầu đã có trong dict thì trả vị trí đã lưu và vị trí hiện tại.

    Nếu chưa có thì lưu vị trí hiện tại.

Nếu duyệt hết thì trả None.

## 4. Đo thời gian và số thao tác

Đo bằng timeit một lần cho từng kích thước với các yêu cầu không lặp. Bộ đếm của giải pháp 1 tăng mỗi lần so sánh hai chuỗi; bộ đếm của giải pháp 2 tăng mỗi lần tra dict.

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---:|---:|---:|---:|---:|
| 2.000 | 0,050466 | 0,000305 | 1.999.000 | 2.000 |
| 4.000 | 0,205769 | 0,000708 | 7.998.000 | 4.000 |
| 8.000 | 0,793402 | 0,001546 | 31.996.000 | 8.000 |

Phiên bản Python và máy đo: Python 3.14.6, Windows 64 bit.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²), so từng cặp yêu cầu | O(n) trung bình, mỗi yêu cầu tra dict một lần |
| Bộ nhớ phụ (Big-O) | O(n) cho list yêu cầu đã chuẩn hóa | O(n) cho dict lưu vị trí đầu tiên |
| Kết quả đo | 8.000 yêu cầu mất khoảng 0,793 giây và 31.996.000 phép so sánh | 8.000 yêu cầu mất khoảng 0,001546 giây và 8.000 lượt tra dict |
| Dễ đọc, dễ bảo trì | Cách so từng cặp dễ hiểu nhưng hai vòng lặp lồng nhau làm thời gian tăng nhanh | Dict lưu vị trí đầu tiên khá trực tiếp; cần nhớ không ghi đè vị trí cũ |
| Phù hợp với bối cảnh | Không phù hợp với hàng trăm nghìn yêu cầu mỗi phút | Phù hợp hơn vì duyệt tuyến tính và tìm lặp ở cuối vẫn nhanh |

Giải pháp được chọn và lý do:

repeat_message dùng giải pháp 2. Dữ liệu có thể lên đến 200.000 yêu cầu và mã lặp có thể nằm cuối danh sách. Giải pháp 2 vẫn duyệt mỗi yêu cầu một lần trung bình, trong khi giải pháp 1 phải so sánh hàng tỷ cặp ở kích thước đó.

## 6. Chạy tay

Giải pháp 1 chuẩn hóa list trước: KH001>NOIBAI, KH002>HOANKIEM, KH003>MYDINH, KH002>HOANKIEM, KH001>NOIBAI.

| Yêu cầu | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1: KH001>NOIBAI | Chưa có yêu cầu đứng trước để so; list đã chuẩn hóa có phần tử thứ nhất | Dict: KH001>NOIBAI ở vị trí 1 |
| 2: KH002>HOANKIEM | So với yêu cầu 1, khác; tổng 1 phép so sánh | Không tìm thấy trong dict; thêm vị trí 2 |
| 3: KH003>MYDINH | So với yêu cầu 1 và 2, đều khác; thêm 2 phép so sánh, tổng 3 | Không tìm thấy trong dict; thêm vị trí 3 |
| 4: KH002>HOANKIEM | So với yêu cầu 1 thì khác; so với yêu cầu 2 thì giống; trả (2, 4), thêm 2 phép so sánh, tổng 5 | Đã có trong dict ở vị trí 2; trả (2, 4), tổng 4 lượt tra dict |

Yêu cầu thứ 5 chưa được xử lý vì cả hai giải pháp đã tìm thấy yêu cầu lặp sớm nhất tại vị trí 4.

Số phép so sánh trên ví dụ: giải pháp 1 là 5 phép so sánh chuỗi, giải pháp 2 là 4 lượt tra dict. Với dữ liệu không lặp, n yêu cầu, giải pháp 1 có n(n-1)/2 phép so sánh; giải pháp 2 có n lượt tra dict.

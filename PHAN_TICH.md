# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / thông báo lỗi |
|---|---|---|---|
| 1. Xem thứ tự | Không có; dùng danh sách khách đang chờ | In từng khách theo thứ tự: số thứ tự, mã vé, nhóm, ghế | Danh sách rỗng: Không còn khách chờ. Chỉ sắp xếp trên bản sao, không đổi danh sách gốc. |
| 2. Check-in | Mã vé, nhóm, ghế (chuỗi) | Thêm bản ghi đã chuẩn hóa; in Đã check-in VJxxxx | Mã vé sai: Mã vé phải có dạng VJ và 4 chữ số; trùng mã: Hành khách đã check-in: <mã>; nhóm sai: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; ghế sai: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; ghế trùng: Ghế <ghế> đã có người. |
| 3. Mời khách | Số khách k (chuỗi) | Lấy k khách đầu theo thứ tự lên máy bay, xóa khỏi danh sách chờ; in Mời lên máy bay: <mã>, <mã> | k không phải số nguyên, k = 0 hoặc k lớn hơn số khách: Số khách phải từ 1 đến <n>. Khi mời hết, danh sách trở thành rỗng. |
| 4. Thoát | Chọn 4 | In Còn <n> khách chờ. Tạm biệt! và kết thúc | Lựa chọn ngoài 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. rồi quay lại menu. |

Chuẩn hóa dữ liệu trước khi lưu: mã vé viết hoa; tên nhóm theo đúng một trong ba cách viết chuẩn; ghế viết hoa. Mã vé phải khớp VJ và đúng bốn chữ số. Ghế gồm số hàng 1-40 và một chữ A-F. So sánh mã vé, nhóm và ghế không phân biệt kiểu chữ.

## 2. Luồng chương trình

1. Tạo danh sách ban đầu bằng make_passengers().
2. In menu, đọc lựa chọn.
3. Nếu chọn 1: gọi boarding_order(), in danh sách mới; không thay đổi danh sách check-in.
4. Nếu chọn 2: đọc mã vé, nhóm, ghế; gọi check_in(). Nếu dữ liệu sai, bắt ValueError, in Lỗi: ... và tiếp tục menu.
5. Nếu chọn 3: đọc k; gọi board(). Hàm tự kiểm tra k, sắp xếp bản sao, lấy k mã đầu và xóa đúng các khách đó khỏi danh sách gốc. Nếu sai, in lỗi và tiếp tục menu.
6. Nếu chọn 4: in số khách còn chờ và thoát. Lựa chọn khác in thông báo không hợp lệ rồi lặp lại.

## 3. Khóa so sánh ba tiêu chí

Với mỗi khách, tạo khóa:

(hạng_nhóm, số_hàng, chữ_ghế)

- Hạng nhóm: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2. Số nhỏ đứng trước.
- Số hàng lấy dấu âm để hàng lớn hơn có giá trị âm nhỏ hơn và được xếp trước (ví dụ hàng 31 trước hàng 12).
- Chữ ghế giữ thứ tự tăng dần A, B, C, D, E, F.

So sánh tuple theo thứ tự từ trái sang phải sẽ đảm bảo ưu tiên nhóm trước, rồi hàng giảm dần, cuối cùng chữ ghế tăng dần. Ví dụ (2, -31, 'A') đứng trước (2, -31, 'F').

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Mã giả
Tạo bản sao sâu ordered từ danh sách passengers
Với i từ 1 đến n - 1:
    current = ordered[i]
    key = khóa(current)
    j = i - 1
    Trong khi j >= 0 và khóa(ordered[j]) > key:
        ordered[j + 1] = ordered[j]   # dịch phần tử lớn hơn sang phải
        j = j - 1
    ordered[j + 1] = current
Trả ordered

Mỗi vòng lặp coi đoạn bên trái đã được sắp xếp, lấy phần tử tiếp theo và chèn vào đúng vị trí. Thuật toán chỉ dịch phần tử khi khóa lớn hơn khóa hiện tại, do đó thứ tự tương đối của các khóa bằng nhau được giữ nguyên.

### Lưu đồ
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách khách]
    B --> C[i = 1]
    C --> D{i < n?}
    D -- Không --> K[Trả danh sách đã xếp]
    D -- Có --> E[Lưu khách i và khóa]
    E --> F[j = i - 1]
    F --> G{j >= 0 và khóa khách j > khóa hiện tại?}
    G -- Có --> H[Dịch khách j sang j+1; j = j-1]
    H --> G
    G -- Không --> I[Chèn khách tại j+1]
    I --> J[i = i+1]
    J --> D
    K --> L([Kết thúc])


### Chạy tay trên 6 khách mẫu

Ký hiệu: Mã vé (nhóm, hàng, chữ). Thứ tự ban đầu là thứ tự check-in:

VJ1001 (2, 12, C), VJ1002 (1, 2, A), VJ1003 (2, 31, F), VJ1004 (0, 18, B), VJ1005 (2, 31, A), VJ1006 (1, 1, C).

| Bước | Phần tử được chèn | Danh sách sau bước chèn |
|---|---|---|
| Ban đầu | — | 1001 |
| i = 1 | 1002 | 1002, 1001 |
| i = 2 | 1003 | 1002, 1003, 1001 |
| i = 3 | 1004 | 1004, 1002, 1003, 1001 |
| i = 4 | 1005 | 1004, 1002, 1005, 1003, 1001 |
| i = 5 | 1006 | 1004, 1002, 1006, 1005, 1003, 1001 |

Ở bước cuối, VJ1006 thuộc SkyBoss nên được chèn sau VJ1002 (cùng nhóm nhưng hàng 1 thấp hơn hàng 2) và trước các khách nhóm Thường. Trong nhóm Thường, hàng 31 đứng trước hàng 12; cùng hàng 31 thì ghế 31A đứng trước 31F.

Kết quả cuối: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001.

Insertion sort có thời gian tốt nhất O(n) khi dữ liệu gần như đã xếp; trung bình và xấu nhất O(n²). Bản sao danh sách cần O(n) bộ nhớ phụ.

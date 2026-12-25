# Phân tích Vietnam Airlines Upgrade Waitlist CLI

## 1. Input/Output và luồng chương trình

- `make_waitlist()` trả `list[tuple]`, mỗi tuple có dạng `(mã, tên, hạng, điểm, giờ_check_in)`.
- `priority_list(waitlist)` nhận danh sách chờ và trả một list mới theo ưu tiên. Danh sách gốc không bị sửa, kể cả khi danh sách rỗng.
- `add_passenger(...)` nhận danh sách chờ và năm trường dữ liệu, trả `(thành_công, thông_báo)`. Khi hợp lệ, hành khách được thêm vào cuối danh sách đăng ký; khi lỗi, danh sách không đổi. Các lỗi được kiểm tra theo thứ tự mã, trùng mã, tên, hạng, điểm, giờ.
- `upgrade(waitlist, seats)` trả `(thành_công, danh_sách_được_cấp, danh_sách_còn_lại, thông_báo)`. Với số ghế hợp lệ, người đầu danh sách ưu tiên được chọn; danh sách còn lại giữ thứ tự đăng ký. Danh sách truyền vào không bị sửa.
- `main.py` đọc lựa chọn và dữ liệu, gọi các hàm nghiệp vụ, in kết quả rồi quay lại menu. Hàm nghiệp vụ không gọi `input()` hoặc `print()`.

## 2. Khóa tuple và chạy tay

Khóa của một hành khách là:

```python
(TIER_RANK[tier], -points, check_in, code)
```

Python so tuple từ trái sang phải. Hạng có số nhỏ hơn được ưu tiên; đổi dấu điểm làm điểm lớn hơn có khóa nhỏ hơn; giờ chuỗi `HH:MM` được so tăng dần; mã là tiêu chí cuối cùng.

| Mã | Khóa |
|---|---|
| VN1003 | `(0, -150000, "07:20", "VN1003")` |
| VN1007 | `(1, -120000, "07:05", "VN1007")` |
| VN1004 | `(1, -88000, "06:30", "VN1004")` |
| VN1002 | `(1, -88000, "06:55", "VN1002")` |
| VN1005 | `(2, -61000, "06:10", "VN1005")` |
| VN1001 | `(3, -52000, "06:40", "VN1001")` |
| VN1006 | `(4, 0, "06:05", "VN1006")` |

Thứ tự đúng là `VN1003, VN1007, VN1004, VN1002, VN1005, VN1001, VN1006`. VN1004 đứng trước VN1002 vì cùng hạng và điểm nhưng check-in 06:30 sớm hơn 06:55.

Nếu so tên hạng như chuỗi, thứ tự từ điển không phải thứ tự nghiệp vụ: ví dụ `Bạc` có thể đứng trước `Bạch kim`, và `Thường` có thể đứng trước `Vàng`. Nếu dùng khóa `(hạng, điểm, giờ)` cùng `reverse=True`, mọi tiêu chí đều bị đảo: điểm thấp lên trước và giờ check-in muộn lên trước. Chỉ hạng cần thứ tự số, chỉ điểm cần đổi dấu; không dùng `reverse=True`.

## 3. Các bẫy dữ liệu

- Hạng nhập không phân biệt hoa thường được chuẩn hóa về tên trong `TIERS`, sau đó tra `TIER_RANK` bằng dictionary.
- Khi nhiều tiêu chí bằng nhau, khóa tiếp tục so giờ rồi mã.
- `priority_list` dùng `sorted`, tạo list mới; không dùng `list.sort()` và không đổi list gốc.
- Khi cấp ghế, người được chọn dựa trên bản sao ưu tiên nhưng `remaining` lọc từ danh sách đăng ký ban đầu, nên người còn lại giữ thứ tự đăng ký.
- Danh sách rỗng báo `Danh sách chờ đang trống`; số ghế phải nằm trong khoảng 1 đến số người đang chờ.

## 4. Luồng xử lý thêm và cấp ghế

```text
Chọn chức năng
  ├─ 1: tạo priority_list và in từng người
  ├─ 2: nhập dữ liệu -> kiểm tra theo thứ tự -> thêm hoặc in Lỗi
  ├─ 3: nếu rỗng báo lỗi; ngược lại kiểm tra số ghế,
  │     chọn k người đầu ưu tiên, tạo remaining theo thứ tự đăng ký
  └─ 4: kết thúc
```

## 5. Độ phức tạp

Với `n` hành khách, `priority_list` dùng `sorted` nên có độ phức tạp thời gian O(n log n) và bộ nhớ phụ O(n) cho list mới. Tra `TIER_RANK[tier]` là O(1) trung bình vì dictionary dùng bảng băm.

`upgrade` gọi sắp xếp ưu tiên nên có thời gian O(n log n), sau đó lọc danh sách còn lại O(n), và bộ nhớ phụ O(n). Việc giữ thứ tự đăng ký không cần sắp xếp lại phần còn lại.

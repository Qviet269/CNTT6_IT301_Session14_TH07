# Phân tích và thiết kế: tìm vé Vexere

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tìm chuyến còn chỗ | `origin` (`str`), `dest` (`str`) | `Còn chỗ: VX101 (4 chỗ), VX104 (12 chỗ)` | `Không có chuyến còn chỗ từ <đi> đến <đến>` (khi không có chuyến, mọi chuyến 0 chỗ như VX103, hoặc đi ngược chiều Sa Pa → Hà Nội khác Hà Nội → Sa Pa) |
| 2. Giữ chỗ | `trip_text` (`str`), `qty_text` (`str`) | `Đã giữ chỗ trên <MÃ>. Còn <k> chỗ.` | `Lỗi: Chuyến <MÃ> chỉ còn <k> chỗ` (vượt số chỗ còn lại); `Lỗi: Số vé phải từ 1 đến 5` (ngoài 1-5, số âm, chữ, rỗng); `Lỗi: Không có chuyến <MÃ>` (mã không tồn tại) |
| 3. Chọn giải pháp | `sub_choice` (`str`: `"1"` hoặc `"2"`) | `Đang dùng giải pháp 1.` hoặc `Đang dùng giải pháp 2.` (giữ nguyên chuyến và số chỗ) | `Lựa chọn không hợp lệ.` (nhập khác `"1"` và `"2"`) |
| 4. Đo so sánh | Không (dùng `SIZES = (2000, 4000, 8000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Không có |
| 5. Thoát | Không | `Đã đóng quầy bán vé. Tạm biệt!` | Không có |
| Menu chính sai | Chuỗi khác `"1"`..`"5"` (`str`) | In lại menu | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `station = make_station(SearchV1)` gồm 6 chuyến mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `choice == "1"`: đọc điểm đi, điểm đến; gọi `find_message(station, origin, dest)` và in kết quả.
   - `choice == "2"`: đọc mã chuyến, số vé; gọi `book_ticket(station, trip_text, qty_text)` trong `try/except ValueError`. Hợp lệ in `Đã giữ chỗ trên <MÃ>. Còn <k> chỗ.`, lỗi in `Lỗi: <thông báo>`.
   - `choice == "3"`: đọc lựa chọn phụ (`"1"` hoặc `"2"`), gọi `switch(station, cls)` lấy dữ liệu từ `snapshot()` của đối tượng cũ nạp sang đối tượng mới để giữ nguyên số chỗ.
   - `choice == "4"`: gọi `benchmark(SIZES)` và in bảng thời gian chạy (ms).
   - `choice == "5"`: in `Đã đóng quầy bán vé. Tạm biệt!` và thoát vòng lặp.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Số đo trên máy của bạn

Số đo tham khảo từ đề bài (Python 3.13):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 2000 | 185.2 | 6.1 |
| 4000 | 875.5 | 13.1 |
| 8000 | 3208.4 | 28.4 |

*(Khi chạy `python main.py` chọn chức năng 4 trên máy cá nhân, số đo thực tế sẽ thay đổi tùy cấu hình phần cứng và phiên bản Python.)*

## 4. Giải pháp 1

- **Ý tưởng**: Lưu toàn bộ chuyến trong một `list` duy nhất `self._trips`. Mỗi khi tìm hoặc đặt vé đều duyệt tuần tự toàn bộ `list`.
- **Hình dữ liệu sau khi tạo quầy mẫu (`make_station`)**:
  ```python
  [
      ["VX101", ("hà nội", "sa pa"), 4],
      ["VX102", ("hà nội", "hải phòng"), 20],
      ["VX103", ("hà nội", "sa pa"), 0],
      ["VX104", ("hà nội", "sa pa"), 12],
      ["VX105", ("sa pa", "hà nội"), 9],
      ["VX106", ("hà nội", "ninh bình"), 2],
  ]
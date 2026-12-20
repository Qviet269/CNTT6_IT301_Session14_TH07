"""Chương trình menu dòng lệnh tìm vé Vexere. Chạy: python main.py"""
from tim_ve import SearchV1, SearchV2, make_station, find_message, book_ticket, switch, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VEXERE - TÌM VÉ XE KHÁCH =====")
    print("1. Tìm chuyến còn chỗ")
    print("2. Giữ chỗ")
    print("3. Chọn giải pháp tìm kiếm")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    station = make_station(SearchV1)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            origin = input("Điểm đi: ")
            dest = input("Điểm đến: ")
            print(find_message(station, origin, dest))

        elif choice == "2":
            trip_text = input("Mã chuyến: ")
            qty_text = input("Số vé: ")
            try:
                trip_id, remaining = book_ticket(station, trip_text, qty_text)
                print(f"Đã giữ chỗ trên {trip_id}. Còn {remaining} chỗ.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            sub_choice = input("Chọn giải pháp (1 hoặc 2): ").strip()
            if sub_choice == "1":
                switch(station, SearchV1)
                print("Đang dùng giải pháp 1.")
            elif sub_choice == "2":
                switch(station, SearchV2)
                print("Đang dùng giải pháp 2.")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, t1_ms, t2_ms in benchmark(SIZES):
                print(f"{n} | {t1_ms:.1f} | {t2_ms:.1f}")

        elif choice == "5":
            print("Đã đóng quầy bán vé. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

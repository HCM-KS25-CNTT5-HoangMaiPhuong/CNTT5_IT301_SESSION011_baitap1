"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo bản nháp với tin nhắn ban đầu "Chào anh Hùng"
    draft = Draft()
    for initial_word in ("Chào", "anh", "Hùng"):
        type_word(draft, initial_word)

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            # Thoát an toàn nếu luồng nhập kết thúc đột ngột
            break

        try:
            if choice == "1":
                # Xem nội dung tin nhắn hiện tại
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "2":
                # Gõ thêm một từ vào cuối tin nhắn
                raw_word = input("Từ: ")
                type_word(draft, raw_word)
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "3":
                # Xóa từ cuối cùng của tin nhắn
                deleted_word = delete_word(draft)
                print(f'Đã xóa "{deleted_word}". Tin nhắn: {draft.text()}')
            elif choice == "4":
                # Hoàn tác thao tác gần nhất
                action_type, word = undo(draft)
                print(f'Đã hoàn tác ({action_type} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "5":
                # Làm lại thao tác vừa hoàn tác
                action_type, word = redo(draft)
                print(f'Đã làm lại ({action_type} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "6":
                # Lưu bản nháp và kết thúc chương trình
                print("Đã lưu bản nháp. Tạm biệt!")
                break
            else:
                # Lựa chọn menu nằm ngoài phạm vi 1-6
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            # Bắt mọi lỗi nghiệp vụ để chương trình không bị dừng đột ngột
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            # Thoát an toàn nếu luồng nhập kết thúc đột ngột khi đang nhập từ
            break


if __name__ == "__main__":
    main()

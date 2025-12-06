#contacts.py
# khai báo danh sách danh bạ cục bộ phonebook = []
def main():
    """Hiển thị menu chức năng và chạy chương trình."""
    print("--- ỨNG DỤNG QUẢN LÝ DANH BẠ ---")
    print("1. Thêm liên hệ mới")      # Feature 1
    print("2. Hiển thị danh bạ")      # Feature 2
    print("3. Tìm kiếm liên hệ")      # Feature 3
    print("4. Thoát")
    
    while True:
        choice = input("Vui lòng chọn chức năng (1-4): ")
        if choice == '1':
            print("Đang thực hiện Thêm liên hệ mới...")
            # Gọi hàm xử lý cho Feature 1 ở Bước 3
        elif choice == '2':
            print("Đang thực hiện Hiển thị danh bạ...")
            # Gọi hàm xử lý cho Feature 2 ở Bước 4
        elif choice == '3':
            print("Đang thực hiện Tìm kiếm liên hệ...")
            # Gọi hàm xử lý cho Feature 3 ở Bước 5
        elif choice == '4':
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

# Điểm khởi chạy của chương trình
if __name__ == "__main__":
    main()
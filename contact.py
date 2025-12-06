# 1. Khai báo biến danh sách toàn cục
phonebook = [] 

def main():
    while True:
        # Hiển thị menu chức năng
        print("\n--- MENU ---")
        print("1. Thêm liên hệ mới")
        print("2. Thoát")
        
        choice = input("Chọn: ")
        
        if choice == '1':
            print("Đang chuẩn bị thực hiện chức năng Thêm liên hệ...")
        elif choice == '2':
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
    
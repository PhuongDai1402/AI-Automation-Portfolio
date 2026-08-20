# === HỆ THỐNG BẢO DƯỠNG PHƯƠNG TIỆN TUẦN TRA ===
print("=== HỆ THỐNG BẢO DƯỠNG PHƯƠNG TIỆN TUẦN TRA ===\n")

# Khởi tạo danh sách xe ban đầu
ds_xe = []

# 1. Nhập xe ban đầu vào danh sách xe
while True:
    xe_tuan_tra = input("Nhập tên xe (Nếu nhập xong thì bấm ENTER): ").strip()
    if xe_tuan_tra == "":
        break
    if xe_tuan_tra in ds_xe:
        print("Xe đã có trong danh sách. Vui lòng nhập laị xe khác!")
    else:
        ds_xe.append(xe_tuan_tra)
print ("\n Danh sách xe hiện tại: ") 
def hien_thi_ds():
    if len(ds_xe) == 0:
        print("Danh sách xe đang trống")
    else:
        for i in range(len(ds_xe)):
            print(f"{i+1}. {ds_xe[i]}")
hien_thi_ds()    

# 2. Hiển thị menu lựa chọn
def menu():
    print("\n---- MENU QUẢN LÍ XE ---")
    print("1. Thêm xe vào danh sách")
    print("2. Xóa xe ra khỏi danh sách")
    print("3. Sửa xe trong danh sách")
    print("4. Hiển thị danh sách xe")
    print("5. Thoát")

while True:
    menu()
    chon_menu = input("Nhập lựa chọn trong Menu ( Chọn 1-5): ").strip()
    # Kiểm tra nhập đúng hay không
    if chon_menu == "":
        print("Bạn chưa nhập lựa chọn. Vui lòng nhập lại!")
        continue
    if chon_menu not in ["1","2","3","4","5"]:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lựa chọn từ 1-5!")
        continue
    
    if chon_menu == "1":
        # Chọn 1. Thêm xe
        while True:
            xe_them = input("Nhập tên xe muốn thêm vào danh sách: ").strip()
            if xe_them == "":
                print("Tên xe không được bỏ trống. Vui lòng nhập lại!")
            elif xe_them in ds_xe:
                print("Tên xe đã có trong danh sách. Vui Lòng nhập lại!")
            else:
                ds_xe.append(xe_them)
                print(f"Đã thêm {xe_them} vào danh sách!\n")
                print ("Danh sách xe hiện tại: ") 
                hien_thi_ds()
                break

    elif chon_menu == "2":
        # chọn 2. Xóa xe
        while True:
            xoa_xe = input("Nhập tên xe muốn xóa khỏi danh sách: ").strip()
            if xoa_xe not in ds_xe:
                print("Tên xe không có trong danh sách. Hãy nhập lại!")
            else:
                ds_xe.remove(xoa_xe)
                print(f"Đã xóa {xoa_xe} ra khỏi danh sách.\n")
                print ("Danh sách xe hiện tại: ") 
                hien_thi_ds()
                break
    
    elif chon_menu == "3":
        # chọn 3. Sửa tên xe trong danh sách
        while True:
            xe_cu = input("Nhập tên xe cần sửa tên: ").strip()
            if xe_cu not in ds_xe:
                print("Tên xe không có trong danh sách. Hãy nhập lại!")
            else:
                while True:
                    xe_moi = input("Nhập tên mới cho xe: ").strip()
                    if xe_moi == "":
                        print("Tên xe không được để trống. Hãy nhập lại!")
                    elif xe_moi in ds_xe:
                        print("Tên xe đã có trong danh sách. Hãy nhập tên khác!")
                    else:
                        vi_tri_xe = ds_xe.index(xe_cu)
                        ds_xe[vi_tri_xe] = xe_moi
                        print (f"Đã sửa tên xe: {xe_cu} thành tên xe: {xe_moi}\n") 
                        print ("Danh sách xe hiện tại: ") 
                        hien_thi_ds()
                        break
                break

    elif chon_menu == "4":
        # chọn 4. Hiển thị danh sách xe
        print("--- DANH SÁCH XE ---\n")
        hien_thi_ds()
    else:
        print("--- KẾT THÚC CHƯƠNG TRÌNH! THANK YOU ---")
        break

# HỆ THỐNG QUẢN LÝ KHO THIẾT BỊ - PHIÊN BẢN MENU TƯƠNG TÁC

print("=== HỆ THỐNG QUẢN LÝ KHO THIẾT BỊ ===\n")

# KHỞI TẠO DANH SÁCH KHO BAN ĐẦU
kho_thiet_bi = []

# 1. Nhập ban đầu các thiết bị từ bàn phím
while True:
    thiet_bi = input("Nhập tên thiết bị (hoặc nhấn Enter để kết thúc nhập): ")
    if thiet_bi == "":
        break
    if thiet_bi in kho_thiet_bi:
        print("Thiết bị này đã có trong kho! Vui lòng nhập tên thiết bị khác.")
    else:
        kho_thiet_bi.append(thiet_bi)
print(f"Kho hiện tại: {kho_thiet_bi}\n")

# GIẢI THÍCH: Ở bước trên, bạn có thể nhập lần lượt tên các thiết bị, nếu nhập trùng sẽ yêu cầu nhập lại.
# Nhấn Enter khi nhập xong để kết thúc.

# 2. Hiển thị menu lựa chọn
def menu():
    print("\n----- MENU QUẢN LÝ KHO -----")
    print("1. Thêm thiết bị vào kho")
    print("2. Xóa thiết bị khỏi kho")
    print("3. Sửa tên thiết bị trong kho")
    print("4. Hiển thị danh sách thiết bị")
    print("5. Thoát")

while True:
    menu()
    lua_chon = input("Nhập lựa chọn (1-5): ").strip()
    # Kiểm tra lựa chọn hợp lệ hay không (phải là 1,2,3,4,5)
    if lua_chon not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1 đến 5.")
        continue

    if lua_chon == "1":
        # Thêm thiết bị mới
        while True:
            ten_moi = input("Nhập tên thiết bị muốn thêm: ").strip()
            if ten_moi == "":
                print("Tên thiết bị không được để trống! Vui lòng nhập lại.")
            elif ten_moi in kho_thiet_bi:
                print("Thiết bị đã tồn tại trong kho! Vui lòng nhập thiết bị khác.")
            else:
                kho_thiet_bi.append(ten_moi)
                print(f"Đã thêm: {ten_moi}. Kho hiện tại: {kho_thiet_bi}")
                break

    elif lua_chon == "2":
        # Xóa thiết bị
        while True:
            ten_xoa = input("Nhập tên thiết bị muốn xóa: ").strip()
            if ten_xoa not in kho_thiet_bi:
                print("Thiết bị không tồn tại trong kho! Hãy nhập lại.")
            else:
                kho_thiet_bi.remove(ten_xoa)
                print(f"Đã xóa: {ten_xoa}. Kho hiện tại: {kho_thiet_bi}")
                break

    elif lua_chon == "3":
        # Sửa tên thiết bị
        while True:
            ten_cu = input("Nhập tên thiết bị muốn sửa: ").strip()
            if ten_cu not in kho_thiet_bi:
                print("Không tìm thấy thiết bị này! Nhập lại tên thiết bị cần sửa.")
            else:
                while True:
                    ten_moi = input("Nhập tên mới cho thiết bị: ").strip()
                    if ten_moi == "":
                        print("Tên thiết bị không được để trống!")
                    elif ten_moi in kho_thiet_bi:
                        print("Tên này đã tồn tại trong kho! Vui lòng nhập tên khác.")
                    else:
                        vi_tri = kho_thiet_bi.index(ten_cu)
                        kho_thiet_bi[vi_tri] = ten_moi
                        print(f"Sửa thành công. Kho hiện tại: {kho_thiet_bi}")
                        break
                break

    elif lua_chon == "4":
        # Hiển thị kho
        print(f"Danh sách thiết bị hiện tại: {kho_thiet_bi}")

    elif lua_chon == "5":
        print("Kết thúc chương trình! Xin cảm ơn.")
        break

# GIẢI THÍCH:
# - Chương trình dùng vòng lặp while để hiển thị menu và đón nhận lệnh từ người dùng.
# - Với mỗi tác vụ thêm/xóa/sửa, chương trình kiểm tra dữ liệu nhập vào có hợp lệ không (có/là trống/ký tự trùng/có trong kho).
# - Nếu nhập sai, luôn thông báo lỗi và yêu cầu nhập lại đến khi đúng mới thực hiện lệnh.
# - Toàn bộ thao tác đều cập nhật và hiển thị lại kho thiết bị sau khi thực hiện.
# - Chọn 5 để thoát chương trình.
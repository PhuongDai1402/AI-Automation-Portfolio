import time
# Thiết lập mật khẩu đúng của hệ thống
mat_khau_chuan = "AnNinh2026"

print("=== HỆ THỐNG XÁC THỰC TRUY CẬP ===")

# Sử dụng while True để tạo một vòng lặp vô hạn (chờ người dùng gõ đúng )
while True:
    mat_khau_nhap = input(" Nhập mật khẩu an ninh (hoặc gõ ' thoat' để dừng): ")
    # Kiểm tra nếu người dùng muốn chủ động thoát
    if mat_khau_nhap == "thoat":
        print("Đã hủy bỏ quyền truy cập.")
        break # Thoát khỏi vòng lặp ngay lập tức
    # Kiểm tra mật khẩu 
    if mat_khau_nhap == mat_khau_chuan:
        print("Mật khẩu chính xác! Đang kết nối vào hệ thống...")
        break # Gõ đúng rồi thì bấm 'break' để dừng vòng lặp, không bắt nhập lại nữa
    else:
        print("Sai mật khẩu! Vui lòng thử lại.\n")
print("Chương trình kết thúc.\n")

#--- HỆ THỐNG GIÁM SÁT BÌNH NHIÊN LIỆU XE ĐẶC CHỦNG ---

# Tạo biến 
luong_xang_hien_tai = 100 #Tượng trưng cho 100 lít xăng đầy bình
ca = 1 # Ca Tuần tra đầu

print("=== HỆ THỐNG GIÁM SÁT BÌNH NHIÊN LIỆU BẮT ĐẦU HOẠT ĐỘNG ===")
# Sử dụng lệnh while để kiểm tra xăng trong xe
while luong_xang_hien_tai > 0:
    print(f"\n--- Ca tuần tra {ca} ---")
    # Kiểm tra xăng mỗi 1 ca đi tuần tra, ước tính 1 ca cần 15 lít xăng
    luong_xang_hien_tai -= 15
    print(f"Xe đang tuần tra. Lượng xăng còn lại: {luong_xang_hien_tai} lít")
    # Dừng 1 giây để mô phỏng xe đang di chuyển
    time.sleep(1)
    # Kiểm tra thông báo khẩn cấp 
    if luong_xang_hien_tai <= 20:
        print ("CẢNH BÁO: Xăng xuống mức nguy hiểm! Xe phải quay về trạm/đổ xăng gấp!")
        break # Ngắc vòng lặp ngay lập tức vì sẽ hết xăng giữa đường
    ca +=1 # Tiếp tục ca tiếp theo
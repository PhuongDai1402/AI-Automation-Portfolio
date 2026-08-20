# 1. Khởi tạo danh sách các chiến sĩ trực ca sáng 
ds_truc_ban = ["Nguyễn Văn Lộc", "Trần Đình Hải", "Phạm Văn Tâm"]

# 2. Thêm một chiến sĩ mới vào danh sách bằng lệnh append
ds_truc_ban.append("Lê Hoàng Nam")

# 3. Xem tổng số lượng người trực hôm nay bằng hàm len()
tong_so_nguoi = len(ds_truc_ban)
print(f"=== DANH SÁCH TRỰC BAN HÔM NAY ({tong_so_nguoi} chiến sĩ) ===")

# 4. Sử dụng vòng lặp for (ngày 15) để in danh sách ra một cách tự động 
stt = 1
for chien_si in ds_truc_ban:
    print(f"{stt}. Đồng chí: {chien_si}")
    stt +=1

# 5. Lấy đích danh người trực đầu ca ra để bàn giao nhiệm vụ (Vị trí số 0)
print(f"\n[Hệ thống] Bàn giao công cụ hỗ trợ cho người đầu danh sách: {ds_truc_ban[0]}")

# HỆ THỐNG QUẢN LÝ CÔNG CỤ HỖ TRỢ TẠI KHO
print("\n=== HỆ THỐNG QUẢN LÝ CÔNG CỤ HỖ TRỢ TẠI KHO ===")

# 1. Khởi tạo danh sách công cụ hỗ trợ 
kho_vu_khi = ["Súng ngắn", "Gậy cao su", "Bộ đàm"]

# 2. Nhập thêm công cụ từ bàn phím
kho_vu_khi.append ( input ("Nhập thêm công cụ hổ trợ vào kho: "))

# 3.In danh sách tự động
so_tt = 1
for cong_cu in kho_vu_khi:
    print(f"{so_tt}. {cong_cu}")
    so_tt += 1

# 4. Kiểm tra xem "Còng số 8" có trong kho hay không
ten_cong_cu = input("Nhập tên công cụ cần kiểm tra: ")

if ten_cong_cu in kho_vu_khi:
    print(f"{ten_cong_cu} có trong kho.")
else:
    print(f"{ten_cong_cu} không có trong kho.")
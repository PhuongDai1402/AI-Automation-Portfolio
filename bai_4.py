#Khai báo biến kiểu số (không dùng dấu ngoặc kép)
luong_co_ban = 2340000 # Kiểu int
he_so_luong = 4.20 # Kiểu float
so_ngay_truc_ngoai_gio =4
tien_boi_duong_1_ngay = 150000

#Thực hiện các phép toán
tong_luong_chinh = luong_co_ban * he_so_luong
tien_phu_cap = so_ngay_truc_ngoai_gio * tien_boi_duong_1_ngay
thuc_linh = tong_luong_chinh + tien_phu_cap

#In kết quả (Sử dụng tính năng f-string mà AI đã chỉ ở bài 3)
print(f"Lương chính: {tong_luong_chinh} VNĐ")
print(f"Tiền phụ cấp: {tien_phu_cap} VNĐ")
print(f"Thực lĩnh: {thuc_linh} VNĐ")

#Bài toán quản lý khí tài
tong_so_dan = 500
so_chien_si = 12
print(f"Kiểu dữ liệu của biến tong_so_dan là: {type(tong_so_dan)}")
print(f"Mỗi chiến sĩ được chia đều: {tong_so_dan//so_chien_si} viên")
print(f"Số đạn còn lại: {tong_so_dan%so_chien_si} viên")

#khai báo các tiêu chuẩn thực tế
chieu_cao_chien_si = 1.75 #mét
diem_the_luc = 8.5

#Thực hiện so sánh (Kết quả trả về sẽ tự động là True hoặc False)
dat_tieu_chuan_chieu_cao = chieu_cao_chien_si>=1.70
dat_tieu_chuan_the_luc = diem_the_luc> 8.0

#In kết quả kiểm tra ra màn hình
print (f"Kết quả đạt chiều cao: {dat_tieu_chuan_chieu_cao}")
print(f"Kết quả đạt thể lực: {dat_tieu_chuan_the_luc}")

# Kiểm tra kiểu dữ liệu bằng lệnh type() đã biết ở bài 4
print (f"Kiểu dữ liệu của biến này là: {type(dat_tieu_chuan_chieu_cao)}")

print(".....................................")
print(" Bài tập thực hành kiểm tra độ an toàn thông tin")
dung_luong_o_c = 15
so_lan_nhap_mat_khau_sai = 4
may_tinh_con_bo_nho = dung_luong_o_c<20
tai_khoan_bi_khoa = so_lan_nhap_mat_khau_sai>=5
print(f"Máy tính còn bộ nhớ không: {may_tinh_con_bo_nho}")
print(f"Tài khoản có bị khóa không: {tai_khoan_bi_khoa}")
ket_qua_so_sanh = 'MatKhau123' == 'matkhau123'
print(f"Hai chuỗi 'MatKhau123' và 'matkhau123' có bằng nhau không: {ket_qua_so_sanh}")
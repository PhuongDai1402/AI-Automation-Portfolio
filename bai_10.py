#=== Bài 10: Input ===

# 1. Nhập thông tin (Tất cả đều nhận vào là kiểu Chuỗi)
ho_ten = input("Nhập họ và tên chiến sỹ: ")
nam_sinh_chuoi = input("Nhập năm sinh (Ví dụ: 2004): ")

# 2. Ép kiểu từ Chuỗi sang Số nguyên để tính toán
nam_sinh_so = int(nam_sinh_chuoi)

# 3. Tính toán tuổi (lưu ý năm hiện tại là 2026)
tuoi = 2026 - nam_sinh_so

# 4. In kết quả ra màn hình
print (f"Báo cáo: Đồng chí {ho_ten} năm nay {tuoi} tuổi")

#Hệ thống tính điểm rèn luyện thể lực 
# Nhập thông tin
diem_chay_100m = input("Nhập điểm chạy 100m: ")
diem_co_tay_xa_don = input("Nhập điểm co tay xà đơn: ")

# Kiểm tra lỗi khi nhập chữ thay vì số
try:
    diem_chay_100m_f = float(diem_chay_100m)
    diem_co_tay_xa_don_f = float(diem_co_tay_xa_don)
except ValueError:
    print("LỖI: Bạn phải nhập số cho điểm! Không được nhập chữ hoặc ký tự khác.")
    print("Cách khắc phục: Vui lòng chỉ nhập số, ví dụ: 7.5 hoặc 8")
else:
    #Tính toán điểm thể lực trung bình
    diem_the_luc_trung_binh = (diem_chay_100m_f + diem_co_tay_xa_don_f) / 2

    # In ra kết quả có sử dụng if - else
    if diem_the_luc_trung_binh >= 5.0:
        print ("Đồng chí Đạt tiêu chuẩn")
    else:
        print("Đồng chí KHÔNG ĐẠT. Cần rèn luyện thêm")

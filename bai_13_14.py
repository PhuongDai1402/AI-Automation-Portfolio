# ========================================================
# DỰ ÁN TRỢ LÝ SÀNG LỌC THỂ LỰC CHIẾN SỸ
#=========================================================

#BƯỚC 1: NHẬP DỮ LIỆU TỪ BÀN PHÍM
# - Nhập họ và tên chiến sỹ
# - Nhập chiều cao (m) -> nhớ ép kiểu sang Số thực (float)
# - Nhập cân nặng (kg) -> nhớ ép kiểu sang Số thực (float)

# BƯỚC 2: TÍNH TOÁN CHỈ SỐ BMI
# Áp dụng công thức: bmi = can_nang / (chieu_cao * chieu_cao)

# BƯỚC 3: PHÂN LOẠI LOGIC (IF - ELIF - ELSE)
# Nếu BMI < 18.5: Phân loại "GẦY"
# Nếu 18.5 <= BMI <25.0: Phân loại "BÌNH THƯỜNG (ĐẠT)"
# Nếu BMI >= 25.0: Phân loại " THỪA CÂN / BÉO PHÌ"

# BƯỚC 4: XUẤT BÁO CÁO KẾT QUẢ (F-STRING)
# - In ra bảng tổng hợp thông tin và lời khuyên rèn luyện 

# CODE CHƯƠNG TRÌNH
# --- Thực hiện Bước 1: Nhập liệu ---
ho_ten = input("Nhập họ tên chiến sỹ: ")
chieu_cao = float(input("Nhập chiều cao (Ví dụ: 1.75): ")) 
can_nang = float(input("Nhập cân nặng (Ví dụ: 68): "))

# --- Thực hiện Bước 2: Tính BMI ---
# Sử dụng phép lũy thừa ** 2 cho chiều cao hoặc nhân hai lần chieu_cao * chieu_cao
bmi = can_nang / (chieu_cao ** 2)

# Chạy chương trình sử dụng if - elif - else
if bmi < 18.5:
    phan_loai = "GẦY"
    loi_khuyen = "Cần bổ sung dinh dưỡng và tập luyện điều độ."
elif bmi < 25:
    phan_loai = "BÌNH THƯỜNG"
    loi_khuyen = "Tiếp tục duy trì tập luyện hằng ngày."
else:
    phan_loai = "THỪA CÂN / BÉO PHÌ"
    loi_khuyen = "Cần tập luyện kết hợp chế độ ăn hợp lý."

# Xuất Báo cáo
print("\n===== BÁO CÁO KẾT QUẢ =====")
print(f"Họ tên      : {ho_ten.upper()}")
print(f"Chiều cao   : {chieu_cao} m")
print(f"Cân nặng    : {can_nang} kg")
print(f"BMI         : {bmi:.2f}")
print(f"Phân loại   : {phan_loai}")
print(f"Lời khuyên  : {loi_khuyen}")













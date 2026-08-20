# Giả lập một dòng dữ liệu thô nhận được từ hệ thống
dong_nhat_ky = "CA_TRUONG:Nguyễn Văn Lộc | NHIỆM_VỤ:Tuần tra phòng chống tội phạm | TRẠNG_THÁI:Hoàn thành"

# 1. Sử dụng lệnh .split() để đặt dòng này thành 3 phần dựa vào dấu gạch đứng "|"
cac_phan = dong_nhat_ky.split("|")

print("--- HỆ THỐNG PHÂN TÍCH VĂN BẢN TỰ ĐỘNG ---")
print(f"Mảng sau khi chặt: {cac_phan}\n")

# 2. Duyệt từng phần để lấy chính xác thông tin sau dấu hai chấm ":"
for phan in cac_phan:
    # Cắt nhỏ tiếp từng phần bằng dấu ":"
    thong_tin = phan.split(":")

    ten_nhan = thong_tin[0].strip() # Ví dụ: CA_TRUONG
    gia_tri = thong_tin[1].strip() # Ví dụ: Nguyễn Văn Lộc

    print(f"-> Nhãn dữ liệu: {ten_nhan} ===> Giá trị: {gia_tri}")

# Bài tập: Tách tên file thô

# 1. Tạo biến
ten_file_tho = "BaoCao_Nam1_NguyenVanLoc.txt"

# 2. Bỏ đuôi .txt
ten_file = ten_file_tho.replace(".txt", "")

# 3. Tách chuỗi theo dấu "_"
cac_phan_file = ten_file.split("_")

# 4. In tên học viên
print(f"Tên của học viên là: {cac_phan_file[-1]}")
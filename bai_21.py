import csv
import os

ten_file_csv = "nhat_ky_hoc_vien.csv"

# Kiểm tra xem file đã tồn tại chưa để ghi dòng Tiêu đề (Header)
file_chua_ton_tai = not os.path.exists(ten_file_csv)

# 1. Mở file bằng chế độ 'a' (Ghi tiếp) và thiết lập newline='' để không bị thừa dòng trống
with open(ten_file_csv, mode='a', newline='', encoding='utf-8') as f:
    # Khởi tạo công cụ ghi file CSV
    writer = csv.writer(f)

    # Nếu file mới tinh, ghi dòng tiêu đề cột trước
    if file_chua_ton_tai:
        writer.writerow(["Họ và Tên", "Chuyên ngành", "Năm học"])
    
    # 2. Ghi thêm một dòng dữ liệu mới của đồng chí vào file
    writer.writerow(["Dương Phương Đại", "Thi hành án hình sự", "Năm 1"])

print(f"-> Đã ghi tiếp dữ liệu vào file thành công: {ten_file_csv}")

# 3. Đọc dữ liệu từ file CSV ra để kiểm tra cấu trúc bảng
print("\n--- DỮ LIỆU TRONG FILE CSV HIỆN TẠI ---")
with open(ten_file_csv, mode='r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)
    for dong in reader:
        print(f"Học viên: {dong[0]} | Ngành: {dong[1]} | Khóa: {dong[2]}")
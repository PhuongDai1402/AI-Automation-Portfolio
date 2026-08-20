import os

# Kiểm tra sự tồn tại của file 'bao_cao_an_ninh.txt' trong cùng thư mục với file code này
ten_file = "bao_cao_an_ninh.txt"
if os.path.exists(ten_file):
    print("Đã tìm thấy tài liệu báo cáo !")
else:
    print("Cảnh báo : Tài liệu báo cáo chưa được tạo!")
    # Tạo file mới và ghi nội dung vào file
    with open(ten_file, "w", encoding="utf-8") as f:
        f.write(" Báo cáo khởi tạo tự động năm 2026")
    print("Đã tự động tạo file và ghi nội dung ban đầu vào tài liệu báo cáo.")
    
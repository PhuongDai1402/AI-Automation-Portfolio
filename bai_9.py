# Phân loại thi đua chiến sỹ

# Tạo biến
diem_thi_dua = 8.2

# Câu lệnh if elif else và in ra kết quả
if diem_thi_dua >= 8.5:
    print(" Xếp loại: Xuất sắc")
elif diem_thi_dua >= 7.0:
    print ("Xếp loại: Khá")
elif diem_thi_dua >= 5.0:
    print (" Xếp loại: Trung bình")
else:
    print ("Xếp loại: Không đạt (Cần cố gắng)")

# Chương trình kiểm tra nồng độ cồn để xử lý vi phạm giao thông
# Tạo biến 
nong_do_con = 0.3

# Câu lệnh if - elif - else và in ra kết quả
if nong_do_con < 0:
    print(" Dữ liệu không hợp lệ")
elif nong_do_con == 0:
    print("An toàn. Mời đồng chí tiếp theo")
elif nong_do_con < 0.25:
    print("Vi phạm mức 1. Lập biên bản")
else:
    print("Vi phạm mức độ nghiêm trọng. Lập biên bản")

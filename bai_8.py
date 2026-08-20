# Cấu hình nhiệt độ giới hạn
nhiet_do_may = 85.0

# Câu lệnh điều kiện 
if nhiet_do_may > 80.0:
    print ("CẢNH BÁO: Nhiệt độ máy quá cao!")
    print ("Đề nghị bật tản nhiệt và đóng bớt các tab không cần thiết!")
print("Kết thúc kiểm tra hệ thống.")

# ==Xem xét điểm rèn luyện của chiến sỹ==
#Tạo biến
diem_ren_luyen = 7.5

#Câu lệnh và in ra kết quả
if diem_ren_luyen >= 7.0:
    print ("Đồng chí đạt danh hiệu Chiến sỹ Thi đua!")
    if diem_ren_luyen < 5.0:
        print(" Cần phải cố gắng hơn trong đợt thi đua tới")
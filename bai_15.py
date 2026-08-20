print ("--- HỆ THỐNG KIỂM TRA VÒNG LẶP  ---")

# Ví dụ 1: Lặp lại 1 câu thông báo 3 lần
for i in range(3):
    print(f"Lần thứ {i}: Chiến sỹ chú ý, nghiêm")
print("-" * 30)

# Ví dụ 2: Ứng dụng đếm ngược kích hoạt thiết bị
print("Chuẩn bị phát lệnh hành quân trong...")
for giay in range(5, 0, -1): # Chạy từ 5 về 1, mỗi lần giảm 1 đơn vị
    print(f"Còn {giay} giây...")

print("XUẤT PHÁT\n")

# --- HỆ THỐNG KIỂM TRA TUẦN TRA CA ĐÊM ---
print("-" * 30)
print("--- HỆ THỐNG KIỂM TRA TUẦN TRA CA ĐÊM ---")
for u in range(1, 5):
    if u == 3:
        print(f"Kiểm tra vong gác số {u}: Phát hiện mục tiêu nghi vấn")
    else:
        print(f"Kiểm tra vong gác số {u}: Tình hình bình thường") 
# Khai báo thông số hệ thống
ten_may = "Lenovo lecoo fighter 7000"
dung_luong_ram = 16
ram_da_dung = 9
nhiet_do_cpu = 78.5
co_card_do_hoa_roi = True

# Tính toán và kiểm tra điều kiện
ram_con_trong = dung_luong_ram - ram_da_dung
nhiet_do_an_toan = nhiet_do_cpu < 85
du_dieu_kien_ai = (ram_con_trong >= 8) and co_card_do_hoa_roi and nhiet_do_an_toan

# In kết quả giám sát
print("=== HỆ THỐNG GIÁM SÁT HIỆU NĂNG ===")
print(f"Tên hệ thống: {ten_may}")
print(f"Dung lượng RAM còn trống: {ram_con_trong} GB")
print(f"Trạng thái nhiệt độ CPU: {nhiet_do_cpu} °C")
print(f"Đủ điều kiện vận hành AI Automation: {du_dieu_kien_ai}")

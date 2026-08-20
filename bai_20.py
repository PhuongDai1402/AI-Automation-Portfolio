import datetime

# 1. lấy thời gian hiện tại của hệ thống (Năm 2026)
thoi_gian_hien_tai = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 2. Giả lập một thông điệp từ AI Agent hoặc hệ thống
thong_bao_he_thong = "AI Agent kết nối thành công tới Database SQL"
noi_dung_log = f"[{thoi_gian_hien_tai}] STATUS: {thong_bao_he_thong}\n"

# 3. Tiến hành ghi dữ liệu này vào file text
ten_file_log = "nhat_ky_he_thong.txt"

with open(ten_file_log, "w", encoding="utf-8") as f:
    f.write(noi_dung_log)

print(f"-> Đã tự động tạo và ghi nhật ký vào file: {ten_file_log}")

# 4. Đọc ngược lại file vừa ghi đê kiểm tra 
print("\n--- ĐỌC NỘI DUNG FILE VỪA GHI ---")
with open(ten_file_log, "r", encoding="utf-8") as f:
    noi_dung_doc_duoc = f.read()
    print(noi_dung_doc_duoc)

# ---- BÀI TẬP THỰC HÀNH: Xuất tài liệu thành file text ---
print("\n--- BÀI TẬP THỰC HÀNH: Xuất tài liệu thành file text ---")

# 1. Tạo list 
ds_hoc_vien = ["Nguyễn Văn A", "Trần Thị B", "Lê Văn C"]

# 2. Ghi dữ liệu vào file text
ten_file = "danh_sach.txt"

with open(ten_file, "w", encoding="utf-8") as f:
    for i in range(len(ds_hoc_vien)):
        f.write(ds_hoc_vien[i] + "\n")
print(" Đã ghi dữ vào file thành công!")
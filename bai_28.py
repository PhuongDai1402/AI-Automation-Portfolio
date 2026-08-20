import sqlite3

print("--- HỆ THỐNG TỰ ĐỘNG NẠP DỮ LIỆU TỪ FILE VÀO SQL ---")

# 1. Kết nối tới Database học viên
ket_noi = sqlite3.connect("quan_ly_hoc_vien.db")
con_tro = ket_noi.cursor()

# 2. Mở file text chứa dữ liệu thô của khách hàng
ten_file_nguon = "danh_sach_nhap.txt"

try:
    with open(ten_file_nguon, "r", encoding="utf-8") as file:

        # Đọc từng dòng trong file
        for dong in file:

            # Loại bỏ khoảng trắng thừa
            dong_sach = dong.strip()

            # Bỏ qua dòng trống
            if not dong_sach:
                continue

            # Tách dữ liệu theo dấu phẩy
            du_lieu = dong_sach.split(",")

            # Làm sạch dữ liệu
            ma_hv = du_lieu[0].strip()
            ho_ten = du_lieu[1].strip()
            chuyen_nganh = du_lieu[2].strip()
            nam_hoc = int(du_lieu[3].strip())

            # Thêm mới hoặc cập nhật nếu mã học viên đã tồn tại
            con_tro.execute("""
                INSERT INTO hoc_vien
                (ma_hoc_vien, ho_ten, chuyen_nganh, nam_hoc)
                VALUES (?, ?, ?, ?)

                ON CONFLICT(ma_hoc_vien)
                DO UPDATE SET
                    ho_ten = excluded.ho_ten,
                    chuyen_nganh = excluded.chuyen_nganh,
                    nam_hoc = excluded.nam_hoc;
            """, (ma_hv, ho_ten, chuyen_nganh, nam_hoc))

            print(f"✅ Đã thêm hoặc cập nhật học viên: {ho_ten}")

    # Lưu thay đổi xuống ổ đĩa
    ket_noi.commit()

    print("\n[Hoàn thành] Đã xử lý xong toàn bộ file nguồn.")

except FileNotFoundError:
    print(f"❌ Lỗi: Không tìm thấy file nguồn '{ten_file_nguon}' trên hệ thống!")

finally:
    # Đóng kết nối an toàn
    ket_noi.close()
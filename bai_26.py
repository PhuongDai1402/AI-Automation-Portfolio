import sqlite3

# 1. Kết nối với Database (Nếu file chưa tồn tại, Python sẽ tự động đẻ ra file này)
ket_noi = sqlite3.connect("quan_ly_hoc_vien.db")

# 2. Tạo một "Con trỏ" (Cursor) để viết và thực thi lệnh SQL
con_tro = ket_noi.cursor()

# 3. Viết lệnh SQL để Tạo Bảng có tên là ' hoc_vien' nếu nó chưa tồn tại
con_tro.execute("""
CREATE TABLE IF NOT EXISTS hoc_vien (
    ma_hoc_vien TEXT PRIMARY KEY,
    ho_ten TEXT NOT NULL,
    chuyen_nganh TEXT,
    nam_hoc INTEGER
)
""")

# 4. Viết lệnh SQL để THÊM DỮ LIỆU của đồng chí vào bảng (INSERT)
try:
    con_tro.execute("""
    INSERT INTO hoc_vien (ma_hoc_vien, ho_ten, chuyen_nganh, nam_hoc)
    VALUES ('T34_001', 'Nguyễn Văn Lộc', 'Thi hành án hình sự', 1)
    """)
    # Bắt buộc phải có lệnh comit() để xác nhận lưu dữ liệu ở ổ đĩa
    ket_noi.commit()
    print("[SQL] Đã được thêm học viên mới vào Database thành công!")
except sqlite3.IntegrityError:
    print("CẢNH BÁO [SQL]: Mã học viên này đã tồn tại, không thể chèn trùng!")

# 5. Đọc toàn bộ dữ liệu trong bảng hoc_vien
print("\n===== DANH SÁCH HỌC VIÊN =====")

con_tro.execute("SELECT * FROM hoc_vien")

# Lấy tất cả các dòng dữ liệu
danh_sach_hoc_vien = con_tro.fetchall()

# In từng dòng
for ma_hoc_vien, ho_ten, chuyen_nganh, nam_hoc in danh_sach_hoc_vien:
    print(f"Mã học viên : {ma_hoc_vien}")
    print(f"Họ tên      : {ho_ten}")
    print(f"Chuyên ngành: {chuyen_nganh}")
    print(f"Năm học     : {nam_hoc}")
    print("-" * 40)

# 6. Đóng kết nối để an toàn dữ liệu
ket_noi.close()
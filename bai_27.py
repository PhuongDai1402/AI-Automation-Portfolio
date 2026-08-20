import sqlite3

# 1. Kết nối Database
ket_noi = sqlite3.connect("quan_ly_hoc_vien.db")
con_tro = ket_noi.cursor()

print("--- HỆ THỐNG ĐIỀU KHIỂN DATABASE NÂNG CAO ---")

# LƯU Ý: Để thuận tiện cho việc thử nghiệm Ngày 27, ta chèn thêm 1 học viên phụ
try:
    con_tro.execute("INSERT INTO hoc_vien VALUES ('T34_002', 'Trần Văn A', 'Cảnh sát vũ trang', 1)")
    ket_noi.commit()
except sqlite3.IntegrityError:
    pass

# ==========================================================
# HÀNH ĐỘNG 1: TRUY VẤN CÓ ĐIỀU KIỆN (Chỉ tìm đồng chí Lộc)
# ==========================================================
print("\n[Hành động 1] Tìm kiếm học viên theo mã 'T34_001':")
con_tro.execute("SELECT ho_ten, chuyen_nganh FROM hoc_vien WHERE ma_hoc_vien = 'T34_001'")
ket_qua = con_tro.fetchone() # fetchone() chỉ lấy đúng 1 dòng đầu tiên tìm được

if ket_qua:
    print(f"-> Kết quả tìm thấy: Tên: {ket_qua[0]} | Chuyên ngành: {ket_qua[1]}")
else:
    print("-> Không tìm thấy học viên tương ứng.")

# ==========================================================
# HÀNH ĐỘNG 2: CẬP NHẬT DỮ LIỆU (Tự động lên lớp cho học viên)
# ==========================================================
print("\n[Hành động 2] Tiến hành cập nhật: Nguyễn Văn Lộc lên Năm 2...")
con_tro.execute("""
    UPDATE hoc_vien 
    SET nam_hoc = 2 
    WHERE ma_hoc_vien = 'T34_001'
""")
ket_noi.commit() # Bắt buộc phải commit để lưu thay đổi

# ==========================================================
# HÀNH ĐỘNG 3: XÓA DỮ LIỆU (Xóa học viên phụ Trần Văn A)
# ==========================================================
print("\n[Hành động 3] Tiến hành xóa học viên phụ 'T34_002' ra khỏi hệ thống...")
con_tro.execute("DELETE FROM hoc_vien WHERE ma_hoc_vien = 'T34_002'")
ket_noi.commit()

# ==========================================================
# HÀNH ĐỘNG 4: CẬP NHẬT DỮ LIỆU (Tự động lên lớp cho học viên)
# ==========================================================
con_tro.execute("""
    UPDATE hoc_vien
    SET chuyen_nganh = 'Chuyên gia AI Automation'
    WHERE nam_hoc = 2
""")
print("\n[Hành động 4] Tiến hành cập nhật: Nguyễn Văn Lộc lên Năm 2...")
ket_noi.commit()
# ==========================================================
# KIỂM TRA LẠI TOÀN BỘ BẢNG SAU KHI XỬ LÝ
# ==========================================================
print("\n===== BẢNG DỮ LIỆU HIỆN TẠI TẬP TRUNG =====")
con_tro.execute("SELECT * FROM hoc_vien")
for dong in con_tro.fetchall():
    print(f"Mã: {dong[0]} | Tên: {dong[1]} | Ngành: {dong[2]} | Năm: {dong[3]}")

# Đóng kết nối an toàn
ket_noi.close()
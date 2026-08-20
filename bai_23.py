# Giả lập dữ liệu thô do khách hàng nhập lỗi (thừa dấu cách, chữ hoa thường lung tung)
ten_chien_si_tho = "   nguyễn văn lộc     "
ma_so_tho = "csnd-2026-tha"

# 1. Làm sạch tên: Cắt khoảng trắng và viết hoa toàn bộ
ten_sach = ten_chien_si_tho.strip().upper()

# 2. Chuẩn hóa mã số: Chuyển thành chữ in hoa và thay đổi dấu gạch ngang bằng dấu gạch dưới
ma_so_sach = ma_so_tho.upper().replace("-", "_")

# --- LÀM SẠCH DỮ LIỆU SĐT ---
# Dữ liệu đầu vào
sdt_tho = "0912-345-678   "

# Làm sạch
sdt_sach = sdt_tho.strip().replace("-", "")

print("--- HỆ THỐNG CHUẨN HÓA DỮ LIỆU TỰ ĐỘNG ---")
print(f"Dữ liệu thô : '{ten_chien_si_tho}' | Mã: '{ma_so_tho}' | SDT: '{sdt_tho}'")
print(f"Dữ liệu sạch : '{ten_sach}' | Mã: '{ma_so_sach}' | SDT: '{sdt_sach}'")




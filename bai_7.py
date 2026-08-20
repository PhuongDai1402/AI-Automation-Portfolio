import hashlib
import secrets

ho_ten = "Duong Phuong Dai"
nam_sinh = 2024
ma_so_dinh_danh = "9999"
mat_khau_tao_tu_dong = ho_ten[:3] + str(nam_sinh) + ma_so_dinh_danh[-2:]

# --- Phần 1: So sánh plaintext (chỉ để học logic) ---
print("=== XÁC THỰC PLAINTEXT (không dùng trong thực tế) ===")
print(f"Mật khẩu tạo tự động: {mat_khau_tao_tu_dong}")

mat_khau_nhap_vao = "Duo202499"
xac_thuc_thanh_cong = mat_khau_tao_tu_dong == mat_khau_nhap_vao
print(f"Trạng thái đăng nhập hệ thống: {xac_thuc_thanh_cong}")

# --- Phần 2: Minh họa hash + salt (cách gần với thực tế hơn) ---
print(".....................................")
print("=== MINH HỌA HASH MẬT KHẨU ===")

# Mỗi user có salt riêng, lưu cùng hash trong DB
salt_trong_db = secrets.token_hex(8)

# "Đăng ký": băm mật khẩu + salt, chỉ lưu hash (không lưu mật khẩu gốc)
mat_khau_hash_trong_db = hashlib.sha256(
    (salt_trong_db + mat_khau_tao_tu_dong).encode("utf-8")
).hexdigest()

print(f"Mật khẩu gốc (KHÔNG lưu vào DB): {mat_khau_tao_tu_dong}")
print(f"Salt lưu trong DB: {salt_trong_db}")
print(f"Hash lưu trong DB: {mat_khau_hash_trong_db}")

# "Đăng nhập": băm lại mật khẩu nhập vào, so sánh với hash đã lưu
mat_khau_nhap_hash = hashlib.sha256(
    (salt_trong_db + mat_khau_nhap_vao).encode("utf-8")
).hexdigest()
xac_thuc_bang_hash = mat_khau_nhap_hash == mat_khau_hash_trong_db
print(f"Đăng nhập đúng mật khẩu (so sánh hash): {xac_thuc_bang_hash}")

# Thử mật khẩu sai
mat_khau_sai = "sai_mat_khau"
mat_khau_sai_hash = hashlib.sha256(
    (salt_trong_db + mat_khau_sai).encode("utf-8")
).hexdigest()
print(f"Đăng nhập sai mật khẩu (so sánh hash): {mat_khau_sai_hash == mat_khau_hash_trong_db}")

# Lưu ý: hashlib.sha256 ở đây chỉ để minh họa.
# Hệ thống thật dùng bcrypt hoặc Argon2 (chậm hơn, khó bẻ hơn).

from importlib import import_module
import pandas as pd
import sqlite3
from sqlalchemy import create_engine

print("--- HỆ THỐNG ELT (ĐỌC - XỬ - ĐẨY DỮ LIỆU) TỰ ĐỘNG ---")

# 1. Bước Đọc: Dùng Pandas đọc file dữ liệu thô (ví dụ file CSV học viên)
ten_file_nguon = "nhat_ky_hoc_vien.csv"

try:
    df = pd.read_csv(ten_file_nguon)
    print(f"\n[1] Đã đọc thành công file nguồn. Tổng số dòng dữ liệu: {len(df)}")

    # 2. Bước Xử lý (Cleaning): Gỉả lập việc AI hoặc code lọc/chuẩn hóa dữ liệu
    # Ví dụ: Thêm một cột trạng thái mới cho toàn bộ bảng
    df['Trang_Thai'] = "Đã đồng bộ hệ thống"

    print("[2] Đã tự động xử lý và làm sạch dữ liệu qua Pandas.")

    # 3. Bước Đẩy (Load): Tạo cầu nối SQLAlchemy tới Database SQlite của chúng ta
    # Cấu trúc kết nối: 'sqlite:///ten_database.db'
    duong_dan_db = "sqlite:///quan_ly_hoc_vien.db" 
    engine = create_engine(duong_dan_db)
    # Đổ toàn bộ DataFrame 'df' thẳng vào bảng SQL có tên là 'hoc_vien'
    # if_exists='append' nghĩa là ném tiếp vào bảng cũ, index=False để bỏ cột thừa 
    df.to_sql('hoc_vien', con=engine, if_exists='append', index=False)

    print(f"\n[3] Thành công tuyệt đối! Toàn bộ dữ liệu từ Pandas đã được bơm thẳng vào SQL Database.")

except FileNotFoundError:
    print(f"⚠️ Cảnh báo: Không tìm thấy file '{ten_file_nguon}' trên ổ đĩa!")
except Exception as e:
    print(f"❌ Lỗi phát sinh trong quá trình đồng bộ: {e}")
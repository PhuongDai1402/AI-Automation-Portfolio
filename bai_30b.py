import pandas as pd
from sqlalchemy import create_engine

print("--- HỆ THỐNG ELT (ĐỌC - XỬ - ĐẨY DỮ LIỆU) TỰ ĐỘNG ---")

# ==========================
# BƯỚC 1: ĐỌC DỮ LIỆU TỪ FILE CSV
# ==========================

ten_file_nguon = "nhat_ky_hoc_vien.csv"

try:
    # Đọc file CSV
    df = pd.read_csv(ten_file_nguon)

    print(f"\n[1] Đã đọc thành công file nguồn.")
    print(f"    Tổng số học viên: {len(df)}")

    # ==========================
    # BƯỚC 2: XỬ LÝ DỮ LIỆU
    # ==========================

    # Đổi tên cột để thống nhất với Database
    df = df.rename(columns={
        "Họ và Tên": "ho_ten",
        "Chuyên ngành": "chuyen_nganh",
        "Năm học": "nam_hoc"
    })

    # Tạo mã học viên tự động
    df["ma_hoc_vien"] = [
        f"T34_{i:03d}" for i in range(1, len(df) + 1)
    ]

    # Thêm cột trạng thái
    df["trang_thai"] = "Đã đồng bộ hệ thống"

    # Đưa các cột về đúng thứ tự
    df = df[
        [
            "ma_hoc_vien",
            "ho_ten",
            "chuyen_nganh",
            "nam_hoc",
            "trang_thai"
        ]
    ]

    print("[2] Đã chuẩn hóa dữ liệu thành công.")

    # ==========================
    # BƯỚC 3: KẾT NỐI SQLITE
    # ==========================

    engine = create_engine("sqlite:///quan_ly_hoc_vien.db")

    # ==========================
    # BƯỚC 4: ĐẨY DỮ LIỆU VÀO DATABASE
    # ==========================

    df.to_sql(
        name="hoc_vien",
        con=engine,
        if_exists="replace",      # Xóa bảng cũ và tạo bảng mới
        index=False
    )

    print("\n[3] Đã đồng bộ dữ liệu thành công vào SQLite Database!")

    print("\n===== DỮ LIỆU ĐÃ ĐỒNG BỘ =====")
    print(df)

except FileNotFoundError:
    print(f"\nKhông tìm thấy file '{ten_file_nguon}'.")

except Exception as e:
    print(f"\nLỗi phát sinh: {e}")
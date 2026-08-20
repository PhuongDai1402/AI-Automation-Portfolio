import pandas as pd
from sqlalchemy import create_engine

print("--- HỆ THỐNG ETL THỰC TẾ: TỰ ĐỘNG SINH MÃ KHÔNG TRÙNG LẶP ---")

# =============================
# 1. ĐỌC DỮ LIỆU TỪ FILE NGUỒN
# =============================

ten_file_nguon = "nhat_ky_hoc_vien.csv"

try:
    df = pd.read_csv(ten_file_nguon)

    print(
        f"\n[1] Đã đọc thành công file nguồn."
        f" Tổng số dòng mới: {len(df)}"
    )

    # =============================
    # 2. KẾT NỐI DATABASE
    # =============================

    duong_dan_db = "sqlite:///quan_ly_hoc_vien.db"

    engine = create_engine(duong_dan_db)

    try:
        # Lấy mã học viên lớn nhất đang có
        query_check = """
            SELECT ma_hoc_vien
            FROM hoc_vien
            ORDER BY ma_hoc_vien DESC
            LIMIT 1
        """

        with engine.connect() as ket_noi:
            df_existing = pd.read_sql(
                query_check,
                ket_noi
            )

        if not df_existing.empty:

            # Ví dụ: T34_007
            ma_cuoi = df_existing.iloc[0]["ma_hoc_vien"]

            # Lấy số 007
            so_cuoi = int(ma_cuoi.split("_")[1])

            # Mã tiếp theo
            so_bat_dau = so_cuoi + 1

            print(
                f"[2] Database đã có dữ liệu."
                f" Mã tiếp theo: T34_{so_bat_dau:03d}"
            )

        else:

            so_bat_dau = 1

            print(
                "[2] Bảng dữ liệu đang trống,"
                " bắt đầu sinh mã từ T34_001."
            )

    except Exception:

        # Nếu bảng chưa tồn tại
        so_bat_dau = 1

        print(
            "[2] Bảng dữ liệu chưa tồn tại hoặc trống,"
            " bắt đầu sinh mã từ T34_001."
        )

    # =============================
    # 3. XỬ LÝ DỮ LIỆU
    # =============================

    # Đổi tên cột CSV
    df = df.rename(columns={
        "Họ và Tên": "ho_ten",
        "Chuyên ngành": "chuyen_nganh",
        "Năm học": "nam_hoc"
    })

    # Sinh mã học viên
    df["ma_hoc_vien"] = [
        f"T34_{i:03d}"
        for i in range(
            so_bat_dau,
            so_bat_dau + len(df)
        )
    ]

    # Thêm trạng thái
    df["trang_thai"] = "Đồng bộ an toàn"

    # Sắp xếp các cột
    df = df[
        [
            "ma_hoc_vien",
            "ho_ten",
            "chuyen_nganh",
            "nam_hoc",
            "trang_thai"
        ]
    ]

    print(
        "[3] Đã hoàn thành quá trình"
        " biến đổi (Transform) dữ liệu."
    )

    # =============================
    # 4. ĐẨY DỮ LIỆU VÀO DATABASE
    # =============================

    df.to_sql(
        name="hoc_vien",
        con=engine,
        if_exists="append",
        index=False
    )

    print(
        f"\n[4] Thành công!"
        f" Đã thêm {len(df)} dòng dữ liệu mới."
    )

    # =============================
    # 5. HIỂN THỊ DỮ LIỆU
    # =============================

    print("\n===== DỮ LIỆU MỚI ĐƯỢC THÊM =====")

    print(df)

except FileNotFoundError:

    print(
        f"\n❌ Lỗi: Không tìm thấy file"
        f" '{ten_file_nguon}'."
    )

except Exception as e:

    print(
        f"\n❌ Lỗi phát sinh trong hệ thống ETL: {e}"
    )
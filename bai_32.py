import os
import sqlite3
import pandas as pd
from google import genai

print("--- HỆ THỐNG ĐỌC DATABASE + SẮP XẾP + AI ---")

try:

    # ==================================================
    # 1. KẾT NỐI DATABASE
    # ==================================================

    duong_dan_db = "quan_ly_hoc_vien.db"

    ket_noi = sqlite3.connect(duong_dan_db)

    print("\n[1] Đã kết nối Database thành công.")

    # ==================================================
    # 2. TRUY VẤN DỮ LIỆU TỪ BẢNG HOC_VIEN
    # ==================================================

    cau_lenh_sql = """
    SELECT *
    FROM hoc_vien
    """

    df = pd.read_sql_query(
        cau_lenh_sql,
        ket_noi
    )

    print(
        f"[2] Đã lấy được {len(df)} học viên từ Database."
    )

    # ==================================================
    # 3. ĐÓNG KẾT NỐI DATABASE
    # ==================================================

    ket_noi.close()

    # ==================================================
    # 4. TẠO CỘT SỐ NĂM HỌC
    # ==================================================

    df["so_nam_hoc"] = (
        df["nam_hoc"]
        .str.extract(r"(\d+)")
        .astype(int)
    )

    # ==================================================
    # 5. TÁCH TÊN CUỐI ĐỂ SẮP XẾP
    # ==================================================

    df["ten"] = (
        df["ho_ten"]
        .str.split()
        .str[-1]
    )

    # ==================================================
    # 6. SẮP XẾP
    # ==================================================

    df = df.sort_values(
        by=[
            "so_nam_hoc",
            "ten",
            "ho_ten"
        ],
        ascending=[
            True,
            True,
            True
        ]
    )

    # Đánh lại số thứ tự
    df = df.reset_index(drop=True)

    # ==================================================
    # 7. HIỂN THỊ KẾT QUẢ
    # ==================================================

    print("\n[3] DỮ LIỆU SAU KHI SẮP XẾP:")

    print(
        df[
            [
                "ma_hoc_vien",
                "ho_ten",
                "chuyen_nganh",
                "nam_hoc"
            ]
        ].to_string(index=False)
    )

    # ==================================================
    # 8. CHUẨN BỊ DỮ LIỆU GỬI CHO AI
    # ==================================================

    thong_tin_dau_vao = df[
        [
            "ma_hoc_vien",
            "ho_ten",
            "chuyen_nganh",
            "nam_hoc"
        ]
    ].to_string(index=False)

    prompt_cho_ai = f"""
Bạn là một trợ lý AI chuyên xử lý dữ liệu học viên.

Dưới đây là dữ liệu thật được lấy trực tiếp
từ cơ sở dữ liệu SQLite:

{thong_tin_dau_vao}

Hãy:

1. Kiểm tra lại thứ tự năm học từ Năm 1 đến Năm 2.
2. Trong từng năm học, sắp xếp học viên theo tên.
3. Hiển thị lại danh sách rõ ràng.
4. Không tự thêm hoặc thay đổi thông tin học viên.
5. Loại bỏ các học viên trùng khớp nhau
"""

    # ==================================================
    # 9. KẾT NỐI GEMINI
    # ==================================================

    api_key = os.environ.get("GEMINI_API_KEY")
    api_key = "key_cua_ban"

    if not api_key:
        raise ValueError(
            "Chưa tìm thấy GEMINI_API_KEY."
        )

    client = genai.Client(
        api_key=api_key
    )

    print(
        "\n[4] Đang gửi dữ liệu Database cho Gemini..."
    )

    # ==================================================
    # 10. GỬI DỮ LIỆU CHO GEMINI
    # ==================================================

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt_cho_ai
    )

    # ==================================================
    # 11. HIỂN THỊ AI
    # ==================================================

    print(
        "\n==== KẾT QUẢ XỬ LÝ TỪ GEMINI ===="
    )

    print(response.text)

    print("=" * 60)


except FileNotFoundError:

    print(
        "\n❌ Không tìm thấy Database "
        "'quan_ly_hoc_vien.db'."
    )

except ValueError as e:

    print(f"\n❌ Lỗi cấu hình: {e}")

except Exception as e:

    print(
        f"\n❌ Lỗi phát sinh: {e}"
    )
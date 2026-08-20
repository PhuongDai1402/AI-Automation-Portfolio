import os
import json
import sqlite3
import pandas as pd
from google import genai
from pydantic import BaseModel, Field

print("--- HỆ THỐNG AI STRUCTURED OUTPUT (ÉP DỮ LIỆU JSON CHUẨN) ---")

# ==========================
# BƯỚC 1: ĐỊNH HÌNH CẤU TRÚC DỮ LIỆU MONG MUỐN (DÙNG PYDANTIC)
# ==========================
# Ta định nghĩa trước khuôn mẫu mà AI phải trả về cho từng học viên
class HocVienPhanTich(BaseModel):
    ma_hoc_vien: str = Field(description="Mã của học viên, ví dụ T34_001")
    ho_ten: str = Field(description="Họ và tên đầy đủ của học viên")
    danh_gia_nang_luc: str = Field(description="Nhận xét ngắn gọn về năng lực hoặc chuyên ngành")

# Khuôn mẫu tổng thể cho danh sách kết quả
class DanhSachBaoCao(BaseModel):
    danh_sach: list[HocVienPhanTich]
    tong_so_hoc_vien: int

# ==========================
# BƯỚC 2: KẾT NỐI VÀ LẤY DỮ LIỆU TỪ SQL
# ==========================
duong_dan_db = "quan_ly_hoc_vien.db"
ket_noi = sqlite3.connect(duong_dan_db)
df = pd.read_sql_query("SELECT * FROM hoc_vien LIMIT 3", ket_noi) # Lấy thử 3 học viên đầu tiên
ket_noi.close()

# Chuyển dữ liệu sang chuỗi để đưa vào Prompt
du_lieu_tho = df[["ma_hoc_vien", "ho_ten", "chuyen_nganh", "nam_hoc"]].to_string(index=False)

# ==========================
# BƯỚC 3: CẤU HÌNH GỌI AI KÈM RÀNG BUỘC JSON SCHEMA
# ==========================
os.environ["GEMINI_API_KEY"] = "ky_cua_ban"
client = genai.Client()

prompt_cho_ai = f"""
Hãy đọc danh sách học viên sau và đưa ra đánh giá năng lực ngắn gọn cho từng người:
{du_lieu_tho}
"""

print("\n[AI] Đang xử lý và ép cấu trúc phản hồi về dạng JSON chuẩn...")

try:
    # Sử dụng cấu hình response_schema để ép AI trả về đúng khuôn mẫu Pydantic đã định nghĩa
    response = client.models.generate_content(
        model='gemini-3.6-flash',
        contents=prompt_cho_ai,
        config={
            'response_mime_type': 'application/json',
            'response_schema': DanhSachBaoCao,
        },
    )

    print("\n===== CHUỖI JSON AI TRẢ VỀ =====")
    print(response.text)

    # Chuyển chuỗi JSON thành Dictionary Python
    du_lieu_json = json.loads(response.text)

    print("\n===== TRUY CẬP DỮ LIỆU TỪ DICTIONARY =====")

    print("Tổng số học viên:", du_lieu_json["tong_so_hoc_vien"])

    for hoc_vien in du_lieu_json["danh_sach"]:
        print("\nMã học viên:", hoc_vien["ma_hoc_vien"])
        print("Họ tên:", hoc_vien["ho_ten"])
        print("Đánh giá:", hoc_vien["danh_gia_nang_luc"])

except Exception as e:
    print(f"\n❌ Lỗi gọi AI Structured Output: {e}")
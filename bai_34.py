import os
import json
import sqlite3
import pandas as pd
from google import genai
from pydantic import BaseModel, Field

print("--- KHỞI ĐỘNG HỆ THỐNG AI AGENT TỰ ĐỘNG HÓA TOÀN DIỆN ---")

# ==========================
# BƯỚC 1: ĐỊNH NGHĨA KHUÔN MẪU JSON CHO AI
# ==========================
class DanhGiaChiTiet(BaseModel):
    ma_hoc_vien: str = Field(description="Mã định danh học viên")
    ho_ten: str = Field(description="Họ tên học viên")
    nhan_xet: str = Field(description="Đánh giá chi tiết năng lực")
    muc_do_hoan_thien: str = Field(description="Xếp loại: Xuất sắc, Khá hoặc Cần cố gắng")

class BaoCaoTongThe(BaseModel):
    danh_sach_phan_tich: list[DanhGiaChiTiet]
    tong_so_luong: int

# ==========================
# BƯỚC 2: AI AGENT TỰ ĐỘNG ĐỌC DỮ LIỆU TỪ SQL DATABASE
# ==========================
print("\n[AI Agent] Đang kết nối vào cơ sở dữ liệu SQLite để lấy thông tin...")
duong_dan_db = "quan_ly_hoc_vien.db"
ket_noi = sqlite3.connect(duong_dan_db)
df_sql = pd.read_sql_query("SELECT * FROM hoc_vien", ket_noi)
ket_noi.close()

if df_sql.empty:
    print("⚠️ Cảnh báo: Database hiện tại đang trống, không thể chạy Agent!")
else:
    print(f"-> Đã trích xuất thành công {len(df_sql)} bản ghi từ Database.")

    # Chuyển dữ liệu DataFrame thành chuỗi text để đưa vào Prompt cho AI
    du_lieu_tho = df_sql.to_string(index=False)

    # ==========================
# BƯỚC 3: GỌI NÃO BỘ GEMINI PHÂN TÍCH
# ==========================
    # Lấy API Key từ biến môi trường (Bảo mật tuyệt đối theo khuyến nghị)
    # (Nếu đồng chí chưa set biến môi trường, có thể tạm thay bằng chuỗi key trực tiếp để test)
    client = genai.Client()

    prompt_agent = f"""
    Bạn là một trợ lý AI Automation chuyên nghiệp. Hãy đọc danh sách học viên từ cơ sở dữ liệu sau đây, 
    đưa ra nhận xét năng lực và xếp loại mức độ hoàn thiện cho từng người:
    {du_lieu_tho}
    """

    print("[AI Agent] Đang gửi dữ liệu sang máy chủ AI để xử lý cấu trúc...")
    
    try:
        response = client.models.generate_content(
            model='gemini-3.6-flash',
            contents=prompt_agent,
            config={
                'response_mime_type': 'application/json',
                'response_schema': BaoCaoTongThe,
            },
        )

        # ==========================
# BƯỚC 4: XỬ LÝ KẾT QUẢ VÀ TỰ ĐỘNG XUẤT RA EXCEL
# ==========================
        # Chuyển chuỗi JSON trả về thành Dictionary Python
        ket_qua_dict = json.loads(response.text)
        
        # Chuyển phần danh sách bên trong Dictionary ngược lại thành DataFrame của Pandas
        df_ket_qua = pd.DataFrame(ket_qua_dict["danh_sach_phan_tich"])

        # Xuất file báo cáo Excel tự động hoàn toàn
        ten_file_bao_cao = "Bao_Cao_AI_Agent_Tu_Dong.xlsx"
        df_ket_qua.to_excel(ten_file_bao_cao, index=False)

        print(f"\n[AI Agent] 🎉 HOÀN THÀNH XUẤT SẮC NHIỆM VỤ!")
        print(f"-> Tổng số học viên AI đã phân tích: {ket_qua_dict['tong_so_luong']}")
        print(f"-> Đã tự động sinh file báo cáo Excel: {ten_file_bao_cao}")
        print("=" * 55)

    except Exception as e:
        print(f"\n❌ Lỗi vận hành AI Agent: {e}")
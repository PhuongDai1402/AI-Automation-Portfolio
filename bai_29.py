import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

print("--- HỆ THỐNG XỬ LÝ DỮ LIỆU TỐC ĐỘ CAO VỚI PANDAS ---\n")

# 1. Đọc dữ liệu từ file 'nhat_ky_hoc_vien.csv' mà chúng ta đã tạo ở các bài trước
ten_file_vao = 'nhat_ky_hoc_vien.csv'

try:
    # Đọc file CSV và lưu vào DataFrame (df)
    df = pd.read_csv(ten_file_vao)

    # Ghi lại file CSV để cập nhật
    df.to_csv(ten_file_vao, index=False)

    # Tách họ tên thành các phần
    ten_tach = df["Họ và Tên"].str.split()

    # Tạo các cột phụ
    df["Tên"] = ten_tach.str[-1]
    df["Họ"] = ten_tach.str[0]
    df["Tên đệm"] = ten_tach.str[1:-1].str.join(" ")

    # Sắp xếp
    df = df.sort_values(
        by=["Tên", "Tên đệm", "Họ"]
    ).reset_index(drop=True)

    print(df[["Họ và Tên", "Tên"]])

    # Xóa cột phụ
    df = df.drop(columns=["Tên", "Tên đệm", "Họ"])
    # Lưu lại CSV theo thứ tự mới
    df.to_csv(ten_file_vao, index=False)

    print("\n[1] 5 dòng dữ liệu đầu tiên sau khi chỉnh sửa thông tin:")
    print(df.head())

    # 2. Thao tác dữ liệu: Lọc ra các học viên thuộc chuyên ngành "Thi hành án hình sự"
    print("\n[2] Đang tiến hành lọc dữ liệu tự động...")

    df_loc = df[df['Chuyên ngành'].str.contains('Thi hành án hình sự', na=False)]
    print(f"-> Số lượng ghi sau khi lọc: {len(df_loc)}")

    # 3. Xuất kết quả đã lọc ra một file Excel hòan toàn mới với format đặc biệt cho tiêu đề
    file_ket_qua = "Ket_Qua_Loc_Pandas.xlsx"
    df_loc.to_excel(file_ket_qua, index=False)

    # Định dạng file Excel: Header in đậm, nền xanh dương, chữ hoa và auto width
    wb = load_workbook(file_ket_qua)
    ws = wb.active

    # Định nghĩa style cho header
    header_fill = PatternFill(start_color="2196F3", end_color="2196F3", fill_type="solid") # Xanh dương
    header_font = Font(bold=True, color="FFFFFF") # In đậm, chữ trắng

    # Đổi header thành IN HOA và áp dụng style
    for col_idx, cell in enumerate(ws[1], 1):
        # Sửa nội dung header thành in hoa
        val_upper = str(cell.value).upper()
        cell.value = val_upper
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # Tự động điều chỉnh độ rộng để đọc hết chữ trong ô
    for col in ws.columns:
        max_length = 0
        col_letter = col[0].column_letter
        for cell in col:
            try:
                if cell.value:
                    cell_len = len(str(cell.value))
                    if cell_len > max_length:
                        max_length = cell_len
            except:
                pass
        adjusted_width = max_length + 2
        ws.column_dimensions[col_letter].width = adjusted_width

    wb.save(file_ket_qua)

    print(f"\n[3] Thành công! Đã xuất file báo cáo sạch ra: {file_ket_qua} với tiêu đề định dạng đặc biệt.")

except FileNotFoundError:
    print(f"Cảnh báo: Không tìm thấy file nguồn '{ten_file_vao}'. Hãy đảm bảo các bài trước đã tạo file này")
except Exception as e:
    print(f" Lỗi phát sinh trong quá trình xử lý Pandas: {e}")

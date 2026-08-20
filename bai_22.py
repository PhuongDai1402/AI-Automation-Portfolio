import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# 1. Khởi tạo một Workbook mới tinh
wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = "Báo Cáo Thể Lực"

# 2. Ghi tiêu đề cột vào dòng đầu tiên 
headers = ["Họ và Tên", "Chuyên Ngành", "Chỉ số BMI", "Kết luận"]
sheet.append(headers)

# 3. Ghi dữ liệu giả lập cào được hoặc từ hệ thống vào 
sheet.append(["Dương Phương Đại", "Thi hành án hình sự", 22.5, "BÌNH THƯỜNG"])
sheet.append(["Trần Văn A", "Cảnh sát vũ trang", 26.1, "THỪA CÂN"])

# 4. TRANG TRÍ HỆ THỐNG: Định dạng cho dòng tiêu đề (Header) trông chuyên nghiệp 
# Tạo màu nền xanh đậm (mã màu HEX) và chữ màu trắng, in đậm
mau_nen_xanh = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
chu_trang_bold = Font(name="Arial", size=11, bold=True, color="FFFFFF")
canh_giua = Alignment(horizontal="center", vertical="center")

# Duyệt các ô ở dòng 1 (dùng header) để áp dụng định dạng
for cell in sheet[1]:
    cell.fill = mau_nen_xanh
    cell.font = chu_trang_bold
    cell.alignment = canh_giua

# 5. Tự động căn chỉnh độ rộng cột (Auto-fit)
for column in sheet.columns:
    max_length = 0
    column_letter = get_column_letter(column[0].column)

    for cell in column:
        if cell.value is not None:
            max_length = max(max_length, len(str(cell.value)))

    sheet.column_dimensions[column_letter].width = max_length + 2

# 6. Lưu file Excel xuống ổ đĩa trên máy
ten_file_excel = "Bao_Cao_Automation_2026.xlsx"
wb.save(ten_file_excel)

print(f"-> Đã tự động tạo, trang trí và xuất file thành công: {ten_file_excel}")
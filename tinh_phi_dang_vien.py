import os

members = []

while True:
    ten = input("Nhập tên thành viên (hoặc nhấn Enter để kết thúc): ").strip()
    if ten == "":
        break

    # Định dạng họ tên: chỉ viết hoa các chữ đầu
    ten = " ".join([word.capitalize() for word in ten.split()])

    # Nhập thâm niên, nếu không có thì nhập 0
    while True:
        tham_nien_input = input("Nhập thâm niên (%) (nếu không có thì nhập 0): ").strip()
        if tham_nien_input == "":
            tham_nien = 0
            break
        try:
            tham_nien = int(tham_nien_input)
            if tham_nien < 0:
                print("Thâm niên không được nhỏ hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập đúng định dạng số cho thâm niên (hoặc 0 nếu không có).")
    
    # Nhập hệ số lương
    while True:
        he_so_luong_input = input("Nhập hệ số lương: ").strip()
        try:
            he_so_luong = float(he_so_luong_input)
            if he_so_luong <= 0:
                print("Hệ số lương phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập đúng định dạng số cho hệ số lương.")

    # Quy đổi thâm niên thành %
    tham_nien_phan_tram = tham_nien / 100  # chuyển sang dạng tỉ lệ
    # Tính phí đảng
    luong_thang = he_so_luong * 2530000
    tong_luong = luong_thang + (luong_thang * tham_nien_phan_tram)
    phi_dang = tong_luong * 0.01
    member = {
        "Họ tên": ten,
        "Thâm niên": tham_nien,  # Lưu trữ giá trị gốc vừa nhập (số %)
        "Hệ số lương": he_so_luong,
        "Phí đảng hằng tháng": phi_dang
    }
    members.append(member)

print("\nDanh sách các thành viên:")
for idx, member in enumerate(members, 1):
    print(f"{idx}. Họ tên: {member['Họ tên']}, Thâm niên: {member['Thâm niên']}%, Hệ số lương: {member['Hệ số lương']}, Phí đảng: {member['Phí đảng hằng tháng']:.0f} VND")

# Ghi ra file Excel (thêm mới vào file, không xóa/ghi đè)
try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, PatternFill, Font
except ImportError:
    print("Bạn cần cài đặt thư viện openpyxl để ghi tệp Excel. Cài đặt bằng: pip install openpyxl")
    exit(1)

file_name = "danh_sach_dang_vien.xlsx"
headers = ["STT", "Họ tên", "Thâm niên (%)", "Hệ số lương", "Phí đảng hằng tháng"]

def format_vnd(value):
    return "{:,.0f} VND".format(value).replace(",", ".")

# Nếu file tồn tại, mở và thêm mới, không thì tạo mới và ghi header
if os.path.isfile(file_name):
    wb = load_workbook(file_name)
    if "Danh sách Đảng viên" in wb.sheetnames:
        ws = wb["Danh sách Đảng viên"]
        # Nếu hàng đầu tiên chưa đủ 5 cột thì bổ sung STT vào, chỉnh header về dạng mới
        current_header = [cell.value for cell in ws[1]]
        if current_header[0] != "STT":
            ws.insert_cols(1)
            ws.cell(row=1, column=1).value = "STT"
            for idx in range(2, ws.max_row + 1):
                ws.cell(row=idx, column=1).value = idx - 1
else:
    wb = Workbook()
    ws = wb.active
    ws.title = "Danh sách Đảng viên"
    ws.append(headers)
    # Định dạng tiêu đề mới nếu file mới toanh
    header_fill = PatternFill(start_color="2196F3", end_color="2196F3", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=14)
    align_center = Alignment(horizontal="center", vertical="center")
    for col in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = align_center

# Ghi dữ liệu mới vào cuối file với cột STT đầu tiên
first_data_row = ws.max_row + 1
for i, member in enumerate(members, start=1 + ws.max_row - 1):
    ws.append([
        i,
        member["Họ tên"], 
        member["Thâm niên"], 
        member["Hệ số lương"], 
        format_vnd(round(member["Phí đảng hằng tháng"]))
    ])

# Định dạng căn giữa và cỡ chữ 14 cho tất cả các ô (header + dữ liệu)
align_center = Alignment(horizontal="center", vertical="center")
bold_font_14 = Font(bold=True, size=14)
font_14 = Font(size=14)

for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=len(headers)):
    for cell in row:
        cell.alignment = align_center
        if cell.row == 1:
            cell.font = Font(color="FFFFFF", bold=True, size=14)
            cell.fill = PatternFill(start_color="2196F3", end_color="2196F3", fill_type="solid")
        else:
            cell.font = font_14

# Tự động điều chỉnh độ rộng cột cho vừa nội dung
for col in ws.columns:
    max_length = 0
    column = col[0].column_letter
    for cell in col:
        try:
            value_length = len(str(cell.value))
            if value_length > max_length:
                max_length = value_length
        except:
            pass
    ws.column_dimensions[column].width = max_length + 3

# Lưu file
wb.save(file_name)
print(f"Đã lưu/ghi thêm vào file '{file_name}'")
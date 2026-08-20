# ĐỊNH NGHĨA HÀM: Hàm này có nhiệm vụ in mọi danh sách ra màn hình
# 'ds_tham_so' là cái rổ chứa dữ liệu được truyền vào hàm 
def hien_thi_danh_sach(ds_tham_so, ten_danh_sach):
    print(f"\n=== CHƯƠNG TRÌNH QUẢN LÝ: {ten_danh_sach.upper()} ===")
    if len(ds_tham_so) == 0:
        print("Báo cáo: Danh sách hiện tại đang trống!")
    else:
        for i in range(len(ds_tham_so)):
            print(f"{i + 1}. {ds_tham_so[i]}")
    print ("=" * 40)

# --- SỬ DỤNG HÀM TRONG THỰC TẾ WORKFLOW ---

# Khai báo dữ liệu kho vũ khí và danh sách xe tuần tra
kho_vu_khi19 = ["Súng ngắn CZ75", "Khóa số 8", "Bộ đàm Motorola"]
ds_xe_tuan_tra = ["Xe bán tải 01", "Xe đặc chủng 02"]

# Gọi hàm và truyền danh sách tương ứng vào (Tái sử dụng 2 lần cực kỳ gọn)
hien_thi_danh_sach(kho_vu_khi19, "Kho công cụ hổ trợ")
hien_thi_danh_sach(ds_xe_tuan_tra, "Đội xe tuần tra phân đội")

# TÍNH TOÁN CHI PHÍ DỊCH VỤ AI
# Định nghĩa hàm tính chi phí dự án cho khách hàng
def tinh_chi_phi_automation(ten_du_an, so_luong_file, gia_moi_file):
    tong_tien = so_luong_file * gia_moi_file
    print(f"Dự án: {ten_du_an}")
    print(f"-> Quy mô: {so_luong_file} file cần tự động hóa.")
    print(f"-> Tổng chi phí báo giá: {tong_tien:,} VND")
    print("-" * 40)

# Gọi hàm chạy thử với 2 dự án giả lập của khách hàng
tinh_chi_phi_automation("Cào dữ liệu bất động sản", 50, 20000)
tinh_chi_phi_automation("Quét báo cáo và đẩy vào Database", 120, 15000)
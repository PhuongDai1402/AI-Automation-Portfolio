print("--- HỆ THỐNG GIÁM SÁT TỰ ĐỘNG KHÔNG SẬP NGUỒN ---")

# Giả lập danh sách các file báo cáo cần đọc tự động 
danh_sach_file = ["bao_cao_1.txt", "file_bi_xoa.txt", "bao_cao_3.txt"]

# Tạo sẵn file thực tế để test ( chỉ tạo file 1 và 3)
with open("bao_cao_1.txt", "w", encoding="utf-8") as f: f.write("Dữ liệu file 1")
with open("bao_cao_3.txt", "w", encoding="utf-8") as f: f.write("Dữ liệu file 3")

# Chạy vòng lặp để đọc từng file
for ten_file in danh_sach_file:
    try:
        print(f"\n[Hệ thống] Đang cố đọc file: {ten_file}...")

        # Lệnh mở file (nếu gặp file_bi_xoa.txt sẽ lập tức phát sinh lỗi)
        with open(ten_file, "r", encoding="utf-8") as f:
            noi_dung = f.read()
            print(f"->Nội dung đọc được: {noi_dung}")

    except FileNotFoundError:
        # Phương án B: Nếu không tìm thấy file, in cảnh báo và bỏ qua để chạy file tiếp theo
        print(f" CẢNH BÁO: File '{ten_file}' không tồn tại trên ổ đĩa! Hệ thống tự động bỏ qua.")
   

    except Exception as e:
        # Phòng hờ các lỗi hệ thống khác ( ví dụ: mất quyền truy cập file)
        print(f" Lỗi hệ thống phát sinh: {e}")

    finally:
        print(">>> Hoàn thành ca quét file.")

print("\n[Kết luận] Toàn bộ vòng lặp đã chạy xong thành công. Hệ thống không sập giữa chừng!")
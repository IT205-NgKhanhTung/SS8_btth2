ten_shop = ""
ten_san_pham = ""
mo_ta_san_pham = ""
danh_muc_san_pham = ""
danh_sach_tu_khoa = []
danh_sach_ma_giam_gia = []

while True:
    print("\n+---------------------------------------------------+")
    print("|       HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE   |")
    print("+---------------------------------------------------+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê  |")
    print("| 2. Chuẩn hóa tên shop                            |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                  |")
    print("| 4. Tìm kiếm và Thay thế từ khóa trong mô tả sp  |")
    print("| 5. Thoát chương trình                           |")
    print("+---------------------------------------------------+")
    
    lua_chon = input("* Mời bạn chọn chức năng (1-5): ").strip()
    
    if lua_chon == "1":
        ten_shop = input("Nhập tên shop: ")
        ten_san_pham = input("Nhập tên sản phẩm: ")
        mo_ta_nhap = input("Nhập mô tả sản phẩm: ")
        
        if mo_ta_nhap.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue
            
        danh_muc_san_pham = input("Nhập danh mục sản phẩm: ")
        tu_khoa_nhap = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
        
        ten_shop_bc = ten_shop.strip()
        
        ten_sp_bc = ten_san_pham.strip()
        while "  " in ten_sp_bc:
            ten_sp_bc = ten_sp_bc.replace("  ", " ")
        ten_sp_bc = ten_sp_bc.title()
        
        mo_ta_san_pham = mo_ta_nhap.strip()
        do_dai_mo_ta = len(mo_ta_san_pham)
        
        danh_muc_bc = danh_muc_san_pham.strip()
        while "  " in danh_muc_bc:
            danh_muc_bc = danh_muc_bc.replace("  ", " ")
        danh_muc_bc = danh_muc_bc.lower()
        
        tu_khoa_bc = tu_khoa_nhap.strip()
        while "  " in tu_khoa_bc:
            tu_khoa_bc = tu_khoa_bc.replace("  ", " ")
            
        danh_sach_tu_khoa = [tk.strip() for tk in tu_khoa_nhap.split(",") if tk.strip()]
        so_luong_tu_khoa = len(danh_sach_tu_khoa)
        
        mo_ta_thuong = mo_ta_san_pham.lower()
        mo_ta_hoa = mo_ta_san_pham.upper()
        
        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"- Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {ten_shop_bc}")
        print(f"- Tên sản phẩm sau khi loại bỏ khoảng trắng thừa và viết hoa đầu chữ: {ten_sp_bc}")
        print(f"- Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {mo_ta_san_pham}")
        print(f"- Độ dài mô tả sản phẩm: {do_dai_mo_ta} ký tự")
        print(f"- Danh mục sản phẩm sau khi chuẩn hóa và chuyển thành chữ thường: {danh_muc_bc}")
        print(f"- Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {tu_khoa_bc}")
        print(f"- Số lượng từ khóa tìm kiếm: {so_luong_tu_khoa}")
        print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {mo_ta_thuong}")
        print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {mo_ta_hoa}")
        
    elif lua_chon == "2":
        ten_shop_goc = input("Nhập tên shop ban đầu: ")
        
        if ten_shop_goc.strip() == "":
            print("Tên shop không được bỏ trống")
            continue
            
        ten_shop_chuan_hoa = ten_shop_goc.strip().lower()
        while "  " in ten_shop_chuan_hoa:
            ten_shop_chuan_hoa = ten_shop_chuan_hoa.replace("  ", " ")
        ten_shop_chuan_hoa = ten_shop_chuan_hoa.replace(" ", "-")
        
        if not ten_shop_chuan_hoa.startswith("shop-"):
            ten_shop_chuan_hoa = "shop-" + ten_shop_chuan_hoa
            
        print("\n--- KẾT QUẢ CHUẨN HÓA TÊN SHOP ---")
        print(f"- Tên shop ban đầu: {ten_shop_goc}")
        print(f"- Tên shop sau khi được chuẩn hóa: {ten_shop_chuan_hoa}")
        
    elif lua_chon == "3":
        ma_giam_gia = input("Nhập mã giảm giá cần kiểm tra: ").strip()
        
        if ma_giam_gia == "":
            print("Lỗi: Mã giảm giá không được rỗng!")
            continue
        if " " in ma_giam_gia:
            print("Lỗi: Mã giảm giá không được chứa khoảng trắng!")
            continue
        if len(ma_giam_gia) < 6 or len(ma_giam_gia) > 12:
            print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự!")
            continue
        if ma_giam_gia != ma_giam_gia.upper():
            print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ!")
            continue
        if not ma_giam_gia.isalnum():
            print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số!")
            continue
        if not ma_giam_gia.startswith("SALE"):
            print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE!")
            continue
            
        print("Mã giảm giá hợp lệ")
        danh_sach_ma_giam_gia.append(ma_giam_gia)
        print(f"Danh sách mã giảm giá hiện tại: {danh_sach_ma_giam_gia}")
            
    elif lua_chon == "4":
        if mo_ta_san_pham == "":
            print("Dữ liệu mô tả trống, hãy chạy chức năng 1 trước.")
            continue
            
        tu_can_tim = input("Từ khóa cần tìm: ")
        tu_thay_the = input("Từ khóa thay thế: ")
        
        if tu_can_tim in mo_ta_san_pham:
            so_lan_xuat_hien = mo_ta_san_pham.count(tu_can_tim)
            mo_ta_san_pham = mo_ta_san_pham.replace(tu_can_tim, tu_thay_the)
            print("Thực hiện thay thế thành công dữ liệu mới -> Hiển thị mô tả sau khi thay thế:")
            print(mo_ta_san_pham)
            print(f"Hiển thị số lần từ khóa cần tìm xuất hiện trong mô tả sản phẩm: {so_lan_xuat_hien}")
        else:
            print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm.")
            
    elif lua_chon == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, mời nhập lại!")

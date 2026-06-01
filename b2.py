accounts = [
    {
        "account_id": "TK001",
        "owner": "Nguyen Van A",
        "balance": 5000000,
        "pin": "1234",
        "transactions": []
    },
    {
        "account_id": "TK002",
        "owner": "Tran Thi B",
        "balance": 3000000,
        "pin": "5678",
        "transactions": []
    }
]


def tim_tai_khoan(ma_tk):
    for acc in accounts:
        if acc["account_id"] == ma_tk:
            return acc
    return None


def xem_thong_tin():
    ma_tk = input("Nhập mã tài khoản: ")
    tai_khoan = tim_tai_khoan(ma_tk)

    if tai_khoan:
        print("\n===== THÔNG TIN TÀI KHOẢN =====")
        print("Mã TK:", tai_khoan["account_id"])
        print("Chủ tài khoản:", tai_khoan["owner"])
        print("Số dư:", f"{tai_khoan['balance']:,} VNĐ")
    else:
        print("Không tìm thấy tài khoản!")


def nap_tien():
    ma_tk = input("Nhập mã tài khoản: ")
    tai_khoan = tim_tai_khoan(ma_tk)

    if not tai_khoan:
        print("Không tìm thấy tài khoản!")
        return

    so_tien = float(input("Nhập số tiền cần nạp: "))

    if so_tien <= 0:
        print("Số tiền nạp phải lớn hơn 0!")
        return

    tai_khoan["balance"] += so_tien

    giao_dich = f"Nạp tiền: +{so_tien:,} VNĐ"
    tai_khoan["transactions"].append(giao_dich)

    print("Nạp tiền thành công!")
    print("Số dư hiện tại:", f"{tai_khoan['balance']:,} VNĐ")


def rut_tien():
    ma_tk = input("Nhập mã tài khoản: ")
    tai_khoan = tim_tai_khoan(ma_tk)

    if not tai_khoan:
        print("Không tìm thấy tài khoản!")
        return

    pin = input("Nhập mã PIN: ")

    if pin != tai_khoan["pin"]:
        print("Sai mã PIN!")
        return

    so_tien = float(input("Nhập số tiền cần rút: "))

    if so_tien <= 0:
        print("Số tiền rút phải lớn hơn 0!")
        return

    if so_tien > tai_khoan["balance"]:
        print("Số dư không đủ!")
        return

    tai_khoan["balance"] -= so_tien

    giao_dich = f"Rút tiền: -{so_tien:,} VNĐ"
    tai_khoan["transactions"].append(giao_dich)

    print("Rút tiền thành công!")
    print("Số dư còn lại:", f"{tai_khoan['balance']:,} VNĐ")


def chuyen_tien():
    tk_gui = input("Nhập tài khoản gửi: ")
    tk_nhan = input("Nhập tài khoản nhận: ")

    tai_khoan_gui = tim_tai_khoan(tk_gui)
    tai_khoan_nhan = tim_tai_khoan(tk_nhan)

    if not tai_khoan_gui or not tai_khoan_nhan:
        print("Tài khoản không tồn tại!")
        return

    if tk_gui == tk_nhan:
        print("Không thể chuyển cùng một tài khoản!")
        return

    pin = input("Nhập mã PIN tài khoản gửi: ")

    if pin != tai_khoan_gui["pin"]:
        print("Sai mã PIN!")
        return

    so_tien = float(input("Nhập số tiền chuyển: "))

    if so_tien <= 0:
        print("Số tiền chuyển phải lớn hơn 0!")
        return

    if so_tien > tai_khoan_gui["balance"]:
        print("Số dư không đủ để chuyển!")
        return

    tai_khoan_gui["balance"] -= so_tien
    tai_khoan_nhan["balance"] += so_tien

    gd_gui = f"Chuyển tiền: -{so_tien:,} VNĐ đến {tk_nhan}"
    gd_nhan = f"Nhận tiền: +{so_tien:,} VNĐ từ {tk_gui}"

    tai_khoan_gui["transactions"].append(gd_gui)
    tai_khoan_nhan["transactions"].append(gd_nhan)

    print("Chuyển tiền thành công!")


def xem_lich_su():
    ma_tk = input("Nhập mã tài khoản: ")
    tai_khoan = tim_tai_khoan(ma_tk)

    if not tai_khoan:
        print("Không tìm thấy tài khoản!")
        return

    print("\n===== LỊCH SỬ GIAO DỊCH =====")

    if len(tai_khoan["transactions"]) == 0:
        print("Chưa có giao dịch nào.")
    else:
        for gd in tai_khoan["transactions"]:
            print("-", gd)


while True:
    print("\n========== TECHCOMBANK MANAGEMENT ==========")
    print("1. Xem thông tin tài khoản")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Chuyển tiền")
    print("5. Xem lịch sử giao dịch")
    print("6. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn (1-6): ")

    if lua_chon == "1":
        xem_thong_tin()

    elif lua_chon == "2":
        nap_tien()

    elif lua_chon == "3":
        rut_tien()

    elif lua_chon == "4":
        chuyen_tien()

    elif lua_chon == "5":
        xem_lich_su()

    elif lua_chon == "6":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6.")
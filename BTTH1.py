cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("=========================================")
    print("\tSHOPEE CART MANAGEMENT SYSTEM")
    print("=========================================")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("=========================================")
    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    if choice == 1:
        print("----- CHI TIẾT GIỎ HÀNG -----")
        print(" STT |   Mã SP   |  Tên sản phẩm             |  SL  | Đơn giá     |   Thành tiền")
        print("--------------------------------------------------------------------------------")
        for i, item in enumerate(cart_items):
            print(f" {i + 1} |   {item[0]}   |     {item[1]}          |  {item[2]}  | {item[3]}     |   {item[2] * item[3]}")
        print("--------------------------------------------------------------------------------")
        print(f"=> Tổng số lượng sản phẩm trong giỏ: {len(cart_items)}")
        total_cash = 0
        for item in cart_items:
            total_cash += (item[2] * item[3])
        print(f"=> Tổng tiền thanh toán: {total_cash}")
    
    elif choice == 2:
        while True:
            id_inp = input("Mã sản phẩm: ").strip().upper()
            quantity = int(input("Số lượng: "))
            if quantity <= 0:
                print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                break

            flag = False    
            for item in cart_items:
                if id_inp == item[0]:
                    item[2] += quantity
                    flag = True
                    break
            
            if not flag:
                name_inp = input("Tên sản phẩm: ")
                price = int(input("Đơn giá: "))

                if price < 0:
                    print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                    break

                cart_items.append([id_inp, name_inp, quantity, price])
                print("Sản phẩm được thêm thành công.")
            break

    elif choice == 3:
        upt_inp = input("Mã sản phẩm: ").strip().upper()
        for item in cart_items:
            if upt_inp == item[0]:
                quantity_upt = int(input("Nhập số lượng SP mới: "))
                item[2] =  quantity_upt
                break

    elif choice == 4:
        flag = False
        upt_inp = input("Mã sản phẩm: ").strip().upper()
        for i, item in enumerate(cart_items):
            if upt_inp == item[0]:
                cart_items.pop(i)
                flag = True
                break
        if not flag:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:
        break

    else:
        print("Lựa chọn không hợp lệ")

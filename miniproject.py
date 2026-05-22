qty_laptop = 0
qty_phone = 0
qty_tablet = 0

inventory = 10

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO CÔNG NGHỆ ---")
    print("1. Xem báo cáo tồn kho (Biểu đồ *)")
    print("2. Thực hiện Nhập kho")
    print("3. Thực hiện Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = int(input('Mời bạn chọn chức năng (0-4): '))
    if choice < 0 or choice > 5:
        print('Lỗi: Chức năng không tồn tại! Vui lòng chọn từ 0 đến 4')
        continue

    if choice == 5:
        print('GOOD BYE!')
        break

    # CHỨC NĂNG 1: XEM BÁO CÁO
    elif choice == 1:
        print('\n--- BÁO CÁO TỒN KHO CHI TIẾT ---')

        print(f'1.Laptop ({qty_laptop}): ', end='')
        for i in range(qty_laptop):
            print('*', end='')
        print()

        print(f'2.Phone ({qty_phone}): ', end='')
        for i in range(qty_phone):
            print('*', end='')
        print()

        print(f'3.Tablet ({qty_tablet}): ', end='')
        for i in range(qty_tablet):
            print('*', end='')
        print()

    # CHỨC NĂNG 2: NHẬP KHO
    elif choice == 2:
        print("\n--- THỰC HIỆN NHẬP KHO ---")
        print("1-Laptop, 2-Phone, 3-Tablet")

        item = int(input('Chọn mặt hàng muốn nhập (1-3): '))

        if item < 1 or item > 3:
            print('Mặt hàng không hợp lệ! Hủy thao tác nhập kho')
            continue

        while True:
            qty = int(input('Nhập số lượng hàng muốn thêm:'))
            if qty < 0:
                print('Lỗi nghiệp vụ: Số lượng nhập không được nhỏ hơn 0! Vui lòng nhập lại')
            else:
                break
        
        if item == 1:
            qty_laptop += qty
            print(f'Đã nhập thành công {qty} Laptop')
        elif item == 2:
            qty_phone += qty
            print(f'Đã nhập thành công {qty} Phone')
        elif item == 3:
            qty_tablet += qty
            print(f'Đã nhập thành công {qty} Tablet')
        
    # CHỨC NĂNG 3: XUẤT KHO
    elif choice == 3:
        print("\n--- THỰC HIỆN XUẤT KHO ---")
        print("1-Laptop, 2-Phone, 3-Tablet")
        item = int(input('Chọn mặt hàng muốn xuất (1-3): '))

        if item < 1 or item > 3:
            print('Mặt hàng không hợp lệ! Hủy thao tác xuất kho')
            continue

        while True:
            qty = int(input('Nhập số lượng hàng muốn xuất: '))

            if qty < 0:
                print('Số lượng xuất không được nhỏ hơn 0! Vui lòng nhập lại')
            else:
                break

        if item == 1:
            if qty > qty_laptop:
                print(f'Thao tác thất bại! Không đủ hàng trong kho (Hiện có: {qty_laptop})')
            else:
                qty_laptop -= qty
                print(f'Đã xuất thành công {qty} Laptop')
        elif item == 2:
            if qty > qty_phone:
                print(f'Thao tác thất bại! Không đủ hàng trong kho (Hiện có: {qty_phone})')
            else:
                qty_phone -= qty
                print(f'Đã xuất thành công {qty} Phone')
        elif item == 3:
            if qty > qty_tablet:
                print(f'Thao tác thất bại! Không đủ hàng trong kho (Hiện có: {qty_tablet})')
            else:
                qty_tablet -= qty
                print(f'Đã xuất thành công {qty} Tablet')

    # CHỨC NĂNG 4: CẢNH BÁO TỒN KHO THẤP
    elif choice == 4:
        print("\n--- DANH SÁCH MẶT HÀNG TỒN KHO THẤP ---")
        warning = False  
        
        if qty_laptop < inventory:
            print(f'Cảnh báo: Laptop đang ở mức tồn kho thấp! Hiện tại còn: {qty_laptop}')
            warning = True
            
        if qty_phone < inventory:
            print(f'Cảnh báo: Phone đang ở mức tồn kho thấp! Hiện tại còn: {qty_phone}')
            warning = True
            
        if qty_tablet < inventory:
            print(f'Cảnh báo: Tablet đang ở mức tồn kho thấp! Hiện tại còn: {qty_tablet}')
            warning = True
            
        if not warning:
            print("Chúc mừng! Tất cả các mặt hàng đều an toàn ở mức tồn kho cao.")


# Khởi tạo tồn kho
laptop = 0
phone = 0
tablet = 0

while True:

    print("\n===== MENU QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát chương trình")

    user_choice = int(input("Nhập lựa chọn của bạn: "))

    if user_choice == 1:

        print("\n===== BÁO CÁO TỒN KHO =====")
        print(f"Laptop: {laptop}")
        print(f"Phone: {phone}")
        print(f"Tablet: {tablet}")

        print("\n===== BIỂU ĐỒ TỒN KHO =====")
        print(f"Laptop ({laptop}): {'*' * laptop}")
        print(f"Phone ({phone}): {'*' * phone}")
        print(f"Tablet ({tablet}): {'*' * tablet}")

    elif user_choice == 2:

        while True:

            print("\nBạn muốn nhập hàng nào?")
            print("1. Laptop")
            print("2. Phone")
            print("3. Tablet")

            product_choice = int(input("Nhập lựa chọn: "))

            if product_choice < 1 or product_choice > 3:
                print("Lựa chọn không hợp lệ!")
                continue

            break

        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

     
        if product_choice == 1:
            laptop += quantity

        elif product_choice == 2:
            phone += quantity

        elif product_choice == 3:
            tablet += quantity

        print("Nhập kho thành công!")

    elif user_choice == 3:

        while True:

            print("\nBạn muốn xuất hàng nào?")
            print("1. Laptop")
            print("2. Phone")
            print("3. Tablet")

            product_choice = int(input("Nhập lựa chọn: "))

            if product_choice < 1 or product_choice > 3:
                print("Lựa chọn không hợp lệ!")
                continue

            break

        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

        if product_choice == 1:

            if quantity > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= quantity
                print("Xuất kho thành công!")

        elif product_choice == 2:

            if quantity > phone:
                print("Không đủ hàng!")
            else:
                phone -= quantity
                print("Xuất kho thành công!")

        elif product_choice == 3:

            if quantity > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= quantity
                print("Xuất kho thành công!")

    elif user_choice == 4:

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    elif user_choice == 5:

        print("Đã thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
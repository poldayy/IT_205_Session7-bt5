raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

is_running = True

while is_running:

    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    # Chức năng 1
    if choice == "1":

        print("\nDỮ LIỆU GỐC:")
        print(raw_batch)

    # Chức năng 2
    elif choice == "2":

        products = raw_batch.split(";")

        valid_count = 0
        total_count = len(products)

        print("\nMÃ SP      XUẤT XỨ    NĂM SX    SERIAL    TRẠNG THÁI")
        print("-" * 60)

        for product in products:

            product = product.strip().upper()

            parts = product.split("-")

            product_type = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"

            print(
                f"{product_type:<10}"
                f"{country:<11}"
                f"{year:<10}"
                f"{serial:<10}"
                f"{status}"
            )

        print()
        print(
            f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_count} sản phẩm."
        )

    # Chức năng 3
    elif choice == "3":

        search_serial = input(
            "Nhập 2 số cuối của serial cần tìm: "
        ).strip()

        products = raw_batch.split(";")

        found = False

        for product in products:

            product = product.strip().upper()

            parts = product.split("-")

            product_type = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial.isdigit():
                status = "Pass"
            else:
                status = "Lỗi Serial - Reject"

            if serial[-2:] == search_serial:

                print("\nTHÔNG TIN SẢN PHẨM")
                print("Loại SP:", product_type)
                print("Xuất xứ:", country)
                print("Năm SX:", year)
                print("Serial:", serial)
                print("Trạng thái:", status)

                found = True

        if found == False:
            print("Không tìm thấy sản phẩm phù hợp")

    # Chức năng 4
    elif choice == "4":

        print("Đóng ca kiểm kho. Chào tạm biệt!")
        is_running = False

    # Sai menu
    else:

        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
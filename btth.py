raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n========== MENU ==========")
    print("1. Kiểm tra dữ liệu thô")
    print("2. Chuẩn hóa thông tin thành viên")
    print("3. Tạo Email và Mã ID thành viên")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("\n--- DỮ LIỆU THÔ BAN ĐẦU ---")
        print(raw_input)

    elif choice == "2":
        info = raw_input.split(";")

        full_name = info[0].strip().title()
        birth_year = info[1].strip()

        age = 2026 - int(birth_year)

        print("\n--- THÔNG TIN THÀNH VIÊN ---")
        print(f"Họ tên   : {full_name}")
        print(f"Năm sinh : {birth_year}")
        print(f"Tuổi     : {age}")

    elif choice == "3":
        info = raw_input.split(";")

        full_name = info[0].strip().title()
        birth_year = info[1].strip()

        name_parts = full_name.split()

        last_name = name_parts[0]
        middle_name = name_parts[1]
        first_name = name_parts[2]

        email = (
            last_name[0].lower()
            + middle_name[0].lower()
            + first_name.lower()
            + "@company.com"
        )

        member_id = first_name.upper() + birth_year[-2:]

        print("\n+----------------------------------+")
        print("|        THẺ THÀNH VIÊN           |")
        print("+----------------------------------+")
        print(f"| Họ tên : {full_name}|")
        print(f"| Họ     : {last_name}|")
        print(f"| Tên đệm: {middle_name}|")
        print(f"| Tên    : {first_name}|")
        print(f"| Năm sinh: {birth_year}|")
        print(f"| Email  : {email}|")
        print(f"| Mã ID  : {member_id}|")
        print("+----------------------------------+")

    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
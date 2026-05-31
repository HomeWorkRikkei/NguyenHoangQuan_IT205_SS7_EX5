number_of_forms = int(input("Nhập số lượng phiếu đăng ký: "))

if number_of_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(number_of_forms):
        raw_data = input(f"\nNhập phiếu đăng ký thứ {i + 1}: ")

        data = raw_data.split("|")

        if len(data) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = data[0].strip().title()
        course_name = data[1].strip().title()
        student_id = data[2].strip().upper()
        email = data[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirmation_code = (
            student_id
            + "_"
            + course_name.upper().replace(" ", "-")
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")
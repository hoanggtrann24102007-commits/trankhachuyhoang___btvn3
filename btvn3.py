# phân tích 
Người dùng nhập:
Mã nhân viên (string)
Họ và tên (string)
Phòng ban (string)


# Chương trình nhập hồ sơ nhân sự

for i in range(3):

    print("\nNhân viên thứ", i + 1)

    employee_id = input("Nhập mã nhân viên: ").strip()
    full_name = input("Nhập họ tên: ").strip()
    department = input("Nhập phòng ban: ").strip()

    if employee_id == "" or full_name == "":
        print("Lỗi: Mã nhân viên hoặc Họ tên không được để trống!")
        continue
    
    print("\n===== HỒ SƠ NHÂN SỰ =====")
    print("Mã nhân viên:", employee_id)
    print("Họ tên:", full_name)
    print("Phòng ban:", department)
    print("=========================")

print("\nĐã hoàn thành nhập hồ sơ cho 3 nhân viên.")
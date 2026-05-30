students = []

while True:
    print("===== QUẢN LÝ SINH VIÊN =====")
    print("1. Thêm sinh viên mới")
    print("2. Hiển thị tất cả sinh viên")
    print("3. Cập nhật sinh viên theo ID")
    print("4. Xóa sinh viên theo ID")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            student = {
                "id": input("Nhập ID: "),
                "name": input("Nhập tên: "),
                "age": int(input("Nhập tuổi: ")),
                "gpa": float(input("Nhập GPA: "))
            }

            students.append(student)
            print("Thêm sinh viên thành công!")

        case "2":
            if not students:
                print("Danh sách sinh viên trống!")
            else:
                print("\nDANH SÁCH SINH VIÊN")
                for sv in students:
                    print(
                        f"ID: {sv['id']} | "
                        f"Tên: {sv['name']} | "
                        f"Tuổi: {sv['age']} | "
                        f"GPA: {sv['gpa']}"
                    )

        case "3":
            id_update = input("Nhập ID cần cập nhật: ")

            for sv in students:
                if sv["id"] == id_update:
                    sv["name"] = input("Tên mới: ")
                    sv["age"] = int(input("Tuổi mới: "))
                    sv["gpa"] = float(input("GPA mới: "))
                    print("Cập nhật thành công!")
                    break
            else:
                print("Không tìm thấy sinh viên!")

        case "4":
            id_delete = input("Nhập ID cần xóa: ")

            for sv in students:
                if sv["id"] == id_delete:
                    students.remove(sv)
                    print("Xóa thành công!")
                    break
            else:
                print("Không tìm thấy sinh viên!")

        case "5":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
Staff_Manager = []

id = 101

while True:
    try:
        choice = int(input("""
        ==== QUẢN LÝ NHÂN SỰ - STAFF MANAGER ====
        1. Thêm nhân viên mới
        2. Danh sách nhân viên
        3. Tìm kiem nhân viên (theo mã)
        4. Xóa nhân viên khỏi hệ thông
        5. Thoát chương trình
        nhập chức năng: 
        """))
    except:
        print("Vui lòng chọn đúng định dạng số !!!")
        continue

    match choice:
        case 1:
            while True:
                name = input("Nhập tên nhân viên: ").strip().title()

                if name == "":
                    print("Tên nhân viên không được để trống")
                    continue
                else:
                    break
            
            while True:
                try:
                    salary = float(input("Nhập mức lương của nhân viên: "))
                except:
                    print("Nhập không hợp lệ")
                    continue
                
                if salary < 0:
                    print("Mức lương phải là số dương (> 0)")
                    continue

                break
                    
            Staff_Manager.append({"id": id, "name": name, "salary": salary})

            print(f"[thông báo]: Thêm nhân viên thành công! ID: {id}")

            id += 1
        case 2:
            if len(Staff_Manager) == 0:
                print("Danh sách trống !!!")
            else:
                print("=== Danh sách nhân viên ===")
                print(f"ID | Tên nhân viên | Mức lương")
                for staff in Staff_Manager:
                    print(f"{staff["id"]} | {staff["name"]} | {staff["salary"]}")
        case 3:
            search_id = int(input("Nhập mã nhân viên cần tìm: "))
                
            check = False

            for staff in Staff_Manager:
                if search_id == staff["id"]:
                    check = True
                    print(staff)
                    break
            if not check:
                print(f"Không tìm thấy nhân viên có ID {search_id}!")
        case 4:
            search_id = int(input("Nhập mã nhân viên cần tìm: "))
            check = False

            for staff in Staff_Manager:
                if search_id == staff["id"]:
                    check = True
                    Staff_Manager.remove(staff)
                    break
            if not check:
                print(f"Không tìm thấy nhân viên để xóa!")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn đúng chức năng từ 1 đến 5 !!!")

    

    

    
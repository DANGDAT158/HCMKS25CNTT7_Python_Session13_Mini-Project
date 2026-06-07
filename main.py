parking = []
next_id = 1

while True:
    print("\n========== SMART PARKING SYSTEM ==========")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    try:
        choice = int(input("Chọn chức năng: "))
    except:
        print("ERR-01: Vui lòng nhập số từ 1 đến 5!")
        continue

    if choice == 1:

        while True:
            plate = input("Nhập biển số: ").strip()
            if plate != "":
                break
            print("ERR-02: Biển số không được để trống!")

        duplicate = False
        for car in parking:
            if car["plate"] == plate:
                duplicate = True
                break

        if duplicate:
            print("ERR-03: Biển số đã tồn tại!")
            continue

        while True:
            try:
                car_type = int(input("Loại xe (1-Xe máy, 2-Ô tô): "))
                if car_type == 1 or car_type == 2:
                    break
                else:
                    print("ERR-05: Loại xe không hợp lệ!")
            except:
                print("ERR-05: Phải nhập số!")

        while True:
            try:
                entry = int(input("Nhập giờ vào: "))
                break
            except:
                print("ERR-06: Giờ phải là số nguyên!")

        car = {
            "id": next_id,
            "plate": plate,
            "type": car_type,
            "entry_time": entry
        }

        parking.append(car)
        next_id += 1

        print("Check-in thành công!")

    elif choice == 2:

        if len(parking) == 0:
            print("ERR-07: Bãi xe đang trống!")
        else:
            print("-" * 50)
            print(f"{'ID':<5}{'Biển số':<15}{'Loại xe':<15}{'Giờ vào':<10}")
            print("-" * 50)

            for car in parking:
                if car["type"] == 1:
                    t = "Xe máy"
                else:
                    t = "Ô tô"

                print(f"{car['id']:<5}{car['plate']:<15}{t:<15}{car['entry_time']:<10}")

            print("-" * 50)

    elif choice == 3:

        while True:
            plate = input("Nhập biển số cần tìm: ").strip()
            if plate != "":
                break
            print("ERR-02: Không được để trống!")

        found = False

        for car in parking:
            if car["plate"] == plate:
                print(car)
                found = True
                break

        if found == False:
            print("ERR-04: Không tìm thấy xe!")

    elif choice == 4:

        while True:
            plate = input("Nhập biển số cần check-out: ").strip()
            if plate != "":
                break
            print("ERR-02: Không được để trống!")

        found = False

        for car in parking:

            if car["plate"] == plate:

                found = True

                while True:
                    try:
                        exit_time = int(input("Nhập giờ ra: "))
                    except:
                        print("ERR-06: Giờ phải là số!")
                        continue

                    if exit_time < car["entry_time"]:
                        print("ERR-08: Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                    else:
                        break

                hours = exit_time - car["entry_time"]

                if car["type"] == 1:
                    fee = hours * 5000
                else:
                    fee = hours * 20000

                print("\n===== HÓA ĐƠN =====")
                print("Biển số:", car["plate"])

                if car["type"] == 1:
                    print("Loại xe: Xe máy")
                else:
                    print("Loại xe: Ô tô")

                print("Giờ vào:", car["entry_time"])
                print("Giờ ra :", exit_time)
                print("Số giờ :", hours)
                print("Phí gửi:", fee, "VNĐ")

                parking.remove(car)

                print("Check-out thành công!")
                break

        if found == False:
            print("ERR-04: Không tìm thấy xe!")

    elif choice == 5:
        print("Cảm ơn đã sử dụng Smart Parking System!")
        break

    else:
        print("ERR-01: Lựa chọn không hợp lệ!")
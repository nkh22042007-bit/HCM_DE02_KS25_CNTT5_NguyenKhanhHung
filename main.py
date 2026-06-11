warehouse = [
    {
    "id": "SP001",
    "name": "chuot khong day logitech",
    "money": 250000,
    "quantity": 15,
    "safety_stock": 20,
    "total_inventory": 3750000,
    "status": "Cảnh báo"
}]

def check_id(id):
    global warehouse
    for index, item in enumerate(warehouse):
        if id == item["id"]:
            return index
    return -1

def check_status(quantity, safety_stock):
    if quantity == 0:
        return "Hết hàng"
    elif quantity < safety_stock:
        return "Cảnh báo (cần nhập hàng)"
    elif quantity > safety_stock and quantity <= safety_stock * 3:
        return "An toàn"
    else:
        return "Quá tải (Thặng dư)"

def print_warehouse():
    global warehouse
    if len(warehouse) == 0:
        print("Sô lượng kho hiện tại là 0!")
        return
    print("ID    | tên sản phẩm             | đơn giá vốn (VNĐ)     | Số lượng tồn kho  | Định mức tối thiểu    | tổng giá trị  | trạng thái ")
    for item in warehouse:
        print(f"{item["id"]} | {item["name"]:<20} | {item["money"]:<21} | {item["quantity"]:<17} | {item["safety_stock"]:<21} | {item["total_inventory"]:<13} | {item["status"]}")

def input_warehouse():
    global warehouse
    while True:
        id = input("Mời nhập mã sản phẩm: ").strip().upper()
        if len(id) == 0:
            print("mã sản phẩm không được trống!")
            continue
        index = check_id(id)
        if index != -1:
            print("mã sản phẩm đã bị trùng!")
            continue
        break
    while True:
        name = input("Nhập tên sản phẩm: ").strip().lower()
        if len(name) == 0:
            print("Tên sản phẩm không được để trống!")
            continue
        break
    while True:
        try:
            money = int(input("Nhập đơn giá vốn: "))
            if money >= 0:
                break
            else:
                print("Vui lòng nhập số lớn hơn 0!")
        except ValueError:
            print("Vui lòng nhập số nguyên!")
    while True:
        try:
            quantity = int(input("Nhập số lượng kho: "))
            if quantity >= 0:
                break
            else:
                print("Vui lòng nhập số lớn hơn 0!")
        except ValueError:
            print("Vui lòng nhập số nguyên!")
    while True:
        try:
            safety_stock = int(input("Định mức tối thiểu: "))
            if safety_stock >= 0:
                break
            else:
                print("Vui lòng nhập số lớn hơn 0!")
        except ValueError:
            print("Vui lòng nhập số nguyên!")
    total_inventory = money * quantity
    status = check_status(quantity, safety_stock)
    warehouse.append({
        "id": id,
        "name": name,
        "money": money,
        "quantity": quantity,
        "safety_stock": safety_stock,
        "total_inventory": total_inventory,
        "status": status
    })
    print("Đã thêm sản phẩm thành công!")

def update_warehouse():
    global warehouse
    while True:
        id = input("Mời nhập mã sản phẩm: ").strip().upper()
        if len(id) == 0:
            print("mã sản phẩm không được trống!")
            continue
        index = check_id(id)
        if index != -1:
            while True:
                try:
                    money = int(input("Nhập đơn giá vốn: "))
                    if money >= 0:
                        break
                    else:
                        print("Vui lòng nhập số lớn hơn 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")
            while True:
                try:
                    quantity = int(input("Nhập số lượng kho: "))
                    if quantity >= 0:
                        break
                    else:
                        print("Vui lòng nhập số lớn hơn 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")
            while True:
                try:
                    safety_stock = int(input("Định mức tối thiểu: "))
                    if safety_stock >= 0:
                        break
                    else:
                        print("Vui lòng nhập số lớn hơn 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")
            total_inventory = money * quantity
            status = check_status(quantity, safety_stock)
            warehouse[index]["money"] = money
            warehouse[index]["quantity"] = quantity
            warehouse[index]["safety_stock"] = safety_stock
            warehouse[index]["total_inventory"] = total_inventory
            warehouse[index]["status"] = status
            print("Đã cập nhập thành công!")
            return
        print("Không tìm thấy mã sản phẩm!")


def delete_warehouse():
     global warehouse
     while True:
        id = input("Mời nhập mã sản phẩm: ").strip().upper()
        if len(id) == 0:
            print("mã sản phẩm không được trống!")
            continue
        index = check_id(id)
        if index != -1:
            while True:
                value = input("Bạn có chắc muốn xóa sản phẩm này ra khỏi danh sách (Y/N)? ").strip().upper()
                if value == "Y":
                    warehouse.pop(index)
                    return
                elif value == "N":
                    print("Sản phẩm này đã không xóa khỏi danh sách!")
                    return
                else:
                    print("Vui lòng chọn lại (Y/N)!")

def search_warehouse():
    global warehouse
    while True:
        try:
            chosse = int(input("1. Tìm chính xác theo mã ID\n2. Tìm gần đúng theo tên sản phẩm\nLựa chọn của bạn: "))
            match chosse:
                case 1:
                    while True:
                        id = input("Mời nhập mã sản phẩm: ").strip().upper()
                        if len(id) == 0:
                            print("mã sản phẩm không được trống!")
                            continue
                        index = check_id(id)
                        if index != -1:
                            print("ID    | tên sản phẩm             | đơn giá vốn (VNĐ)     | Số lượng tồn kho  | Định mức tối thiểu    | tổng giá trị  | trạng thái ")
                            print(f"{warehouse[index]["id"]} | {warehouse[index]["name"]:<20} | {warehouse[index]["money"]:<21} | {warehouse[index]["quantity"]:<17} | {warehouse[index]["safety_stock"]:<21} | {warehouse[index]["total_inventory"]:<13} | {warehouse[index]["status"]}")
                            return
                        else:
                            print("Không tìm thấy mã sản phẩm!")
                            return
                case 2:
                    while True:
                        name = input("Nhập tên sản phẩm: ").strip().lower()
                        if len(name) == 0:
                            print("Tên sản phẩm không được để trống!")
                            continue
                        break
                    for item in warehouse:
                        if item["name"] == name:
                            print("ID    | tên sản phẩm             | đơn giá vốn (VNĐ)     | Số lượng tồn kho  | Định mức tối thiểu    | tổng giá trị  | trạng thái ")
                            print(f"{item["id"]} | {item["name"]:<20} | {item["money"]:<21} | {item["quantity"]:<17} | {item["safety_stock"]:<21} | {item["total_inventory"]:<13} | {item["status"]}")
                            return
                    print("Không tìm thấy tên sản phẩm!")
                case _:
                    print("Vui lòng chọn 1 -2!")
        except ValueError:
            print("Vui lòng nhập số nguyên")


def statistical_warehouse():
    global warehouse
    count_1 = 0
    count_2 = 0
    count_3 = 0
    count_4 = 0
    for item in warehouse:
        if check_status(item["quantity"], item["safety_stock"]) == "Hết hàng":
            count_1 += 1
        elif check_status(item["quantity"], item["safety_stock"]) == "Cảnh báo (cần nhập hàng)":
            count_2 += 1
        elif check_status(item["quantity"], item["safety_stock"]) == "An toàn":
            count_3 += 1
        else:
            count_4 += 1
    print(f"""
        Số lượng mặt hàng theo từng trạng thái
        Hết hàng: {count_1}
        Cảnh báo (cần nhập hàng): {count_2}
        An toàn: {count_3}
        Quá tải (Thặng dư): {count_4}
""")

while True:
    print("""
        1. Hiển thị danh sách kho hàng
        2. khai báo sản phẩm mới
        3. Cập nhập số lượng và giá vốn
        4. Xóa sản phẩm khỏi danh mục
        5. Tìm kiếm sản phẩm
        6. Thông kê trạng thái kho hàng
        7. Thoát chương trình         
        """)
    while True:
        try:
            choice = int(input("Lựa chọn của bạn: "))
            if choice >= 1 and choice <= 7:
                break
            else:
                print("Vui lòng chọn từ 1 - 7!")
        except ValueError:
            print("Vui lòng nhập số nguyên!")
    match choice:
        case 1:
            print_warehouse()
        case 2:
            input_warehouse()
        case 3:
            update_warehouse()
        case 4:
            delete_warehouse()
        case 5:
            search_warehouse()
        case 6:
            statistical_warehouse()
        case 7:
            print("Thoát chương trình!")
            break
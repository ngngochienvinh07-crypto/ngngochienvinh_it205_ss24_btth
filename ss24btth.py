class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]
def show_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")
    print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | Trạng thái")
    print("-" * 60)
    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code:<8} | {drink.name:<20} | {drink.price:<10} | {status}")
def add_drink():
    while True:
        code = input("Nhập mã món: ")
        if not code:
            print("Mã không được rỗng!")
            continue
        for drink in menu:
            if drink.code == code:
                print("Mã món đã tồn tại trong hệ thống!")
                return
        break
    while True:
        name = input("Nhập tên món: ")
        if not name:
            print("Tên không được rỗng!")
            continue
        break
    while True:
        try:
            price = float(input("Nhập giá bán: "))
            if price <= 0:
                print("Giá bán không hợp lệ!")
                continue
        except ValueError:
            print("Giá bán không hợp lệ!")
            continue
        break
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")
def update_status():
    while True:
        code = input("Nhập mã món cần cập nhật: ")
        if not code:
            print("Mã không được rỗng!")
            continue
        is_none = None
        for index, drink in enumerate(menu):
            if drink.code == code:
                is_none = index
                break
        if is_none is None:
            print("Không tìm thấy món có mã này!")
            continue
        break
    for drink in menu:
        if drink.code == code:
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status}")
            return
while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")
    try:
        choice = input("Chọn chức năng (1-4): ")
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        continue
    match choice:
        case "1":
            show_menu()
        case "2":
            add_drink()
        case "3":
            update_status()
        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")
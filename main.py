import logging

logging.basicConfig(
    filename='pos.log',
    filemode='a',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


def show_menu():
    print("\n--- THỰC ĐƠN ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


def add_to_order(order):
    print("\n--- THÊM MÓN ---")

    drink_code = input("Nhập mã: ").strip().upper()

    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        print("Mã không hợp lệ!")
        return

    try:
        quantity = int(input("Nhập số lượng: "))

        if quantity <= 0:
            logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
            print("Số lượng phải > 0!")
            return

        order.append({
            "code": drink_code,
            "name": DRINK_MENU[drink_code]["name"],
            "price": DRINK_MENU[drink_code]["price"],
            "quantity": quantity
        })

        logging.info(f"Added {quantity} of {drink_code} to order")

        print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']}")

    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        print("Vui lòng nhập số hợp lệ!")


def calculate_total(order):
    total = 0
    for item in order:
        total += item["price"] * item["quantity"]
    return total


def view_order(order):
    if not order:
        print("Giỏ hàng trống!")
        return

    print("\n--- GIỎ HÀNG ---")
    print("Mã | Tên | Giá | SL | Thành tiền")

    total = 0

    for item in order:
        money = item["price"] * item["quantity"]
        total += money

        print(f"{item['code']} | {item['name']} | "
              f"{item['price']:,} | {item['quantity']} | {money:,}")

    print("-" * 40)
    print(f"Tổng: {total:,} VNĐ")


def checkout(order):
    if not order:
        print("Giỏ hàng trống!")
        return order

    total = calculate_total(order)

    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền: {total:,} VNĐ")

    confirm = input("Xác nhận (y/n): ").lower()

    if confirm == "y":
        print("Thanh toán thành công")
        logging.info("Checkout successful")
        order.clear()

    elif confirm == "n":
        print("Đã hủy thanh toán")

    else:
        print("Lựa chọn không hợp lệ")

    return order


while True:
    print("""
========== HIGHLANDS POS ==========
1. Xem menu
2. Thêm món
3. Xem giỏ
4. Thanh toán
5. Thoát
===================================
""")

    try:
        choice = int(input("Chọn (1-5): "))
    except ValueError:
        logging.error("ValueError - Invalid menu input")
        print("Nhập số hợp lệ!")
        continue

    match choice:
        case 1:
            show_menu()

        case 2:
            add_to_order(current_order)

        case 3:
            view_order(current_order)

        case 4:
            current_order = checkout(current_order)

        case 5:
            logging.info("Cashier logged out. System shutdown.")
            print("Thoát chương trình")
            break

        case _:
            print("Sai lựa chọn")
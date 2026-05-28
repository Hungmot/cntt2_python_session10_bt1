cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

def view_cart():
    if not cart_items:
        print("Giỏ hàng trống.")
        return
    print("{:<10} {:<25} {:<10} {:<15}".format("Ma SP", "Ten SP", "So luong", "Don gia"))
    total_quantity = 0
    total_price = 0
    for item in cart_items:
        print("{:<10} {:<25} {:<10} {:<15}".format(item[0], item[1], item[2], item[3]))
        total_quantity += item[2]
        total_price += item[2] * item[3]
    print(f"Tong so luong: {total_quantity}")
    print(f"Tong tien: {total_price} VND")

def add_product():
    product_id = input("Nhap ma san pham: ")
    name = input("Nhap ten san pham: ")
    try:
        quantity = int(input("Nhap so luong: "))
        price = int(input("Nhap don gia: "))
    except ValueError:
        print("So luong va don gia phai la so nguyen.")
        return
    if quantity <= 0 or price < 0:
        print("Loi: So luong phai >0 va don gia >=0.")
        return
    for item in cart_items:
        if item[0] == product_id:
            item[2] += quantity
            print("Da cap nhat so luong san pham ton tai.")
            return
    cart_items.append([product_id, name, quantity, price])
    print("Da them san pham moi.")

def update_quantity():
    product_id = input("Nhap ma san pham can cap nhat: ")
    try:
        new_quantity = int(input("Nhap so luong moi: "))
    except ValueError:
        print("So luong phai la so nguyen.")
        return
    if new_quantity <= 0:
        print("Loi: So luong phai >0.")
        return
    for item in cart_items:
        if item[0] == product_id:
            item[2] = new_quantity
            print("Da cap nhat so luong.")
            return
    print("Ma san pham khong ton tai trong gio hang.")

def remove_product():
    product_id = input("Nhap ma san pham can xoa: ")
    for item in cart_items:
        if item[0] == product_id:
            cart_items.remove(item)
            print("Da xoa san pham.")
            return
    print("Ma san pham khong ton tai trong gio hang.")

def main():
    while True:
        print("\n--- MENU ---")
        print("1. Xem chi tiet gio hang va Tong tien")
        print("2. Them san pham moi hoac Tang so luong")
        print("3. Cap nhat so luong san pham")
        print("4. Xoa san pham khoi gio hang")
        print("5. Thoat chuong trinh")
        choice = input("Nhap lua chon (1-5): ")
        if choice == "1":
            view_cart()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_quantity()
        elif choice == "4":
            remove_product()
        elif choice == "5":
            print("Thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le. Vui long nhap tu 1-5.")

if __name__ == "__main__":
    main()

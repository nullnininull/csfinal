
from pathlib import Path
from datetime import datetime
from tkinter import Tk, messagebox
from math import isfinite

# ข้อมูลเมนูอาหาร
menu = {
    "Strawberry Cake": 89,
    "Pudding": 55,
    "Latte": 65,
    "Croissant": 75
}

# ตะกร้าอาหาร
cart = {}


# Function 1: แสดงเมนูอาหาร
def show_menu():
    print("\n====== LITTLE BITES CAFE ======")

    for number, (name, price) in enumerate(menu.items(), 1):
        print(f"{number}. {name} - {price} Baht")


# Function 2: เพิ่มอาหารลงตะกร้า
def add_to_cart():
    show_menu()

    choice = input("Select food: ")
    names = list(menu)

    if choice not in [str(i) for i in range(1, len(names) + 1)]:
        messagebox.showerror("Error", "Invalid food number!")
        return

    name = names[int(choice) - 1]

    cart[name] = cart.get(name, 0) + 1

    print(f"{name} added to basket!")

    show_history()


# Function 3: ลบอาหารออกจากตะกร้า
def remove_from_cart():
    if not cart:
        messagebox.showwarning("Warning", "Your basket is empty!")
        return

    names = list(cart)

    for number, name in enumerate(names, 1):
        print(f"{number}. {name} x{cart[name]}")

    choice = input("Select food to remove: ")

    if choice not in [str(i) for i in range(1, len(names) + 1)]:
        messagebox.showerror("Error", "Invalid food number!")
        return

    name = names[int(choice) - 1]

    cart[name] -= 1

    if cart[name] == 0:
        del cart[name]

    show_history()


# Function 4: คำนวณยอดรวม
def calculate_total():
    total = 0

    for name, quantity in cart.items():
        total += menu[name] * quantity

    return total


# Function 5: แสดงรายการในตะกร้า
def show_history():
    print("\n========== BASKET ==========")

    if not cart:
        print("Your basket is empty.")

    for name, quantity in cart.items():
        print(f"{name} x{quantity}: {menu[name] * quantity} Baht")

    print(f"Total: {calculate_total()} Baht")


# Function 6: ชำระเงิน
def checkout():
    total = calculate_total()

    if total == 0:
        messagebox.showwarning(
            "Warning",
            "Please select food first!"
        )
        return

    show_history()

    try:
        payment = float(input("Enter payment amount: "))

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid amount!"
        )
        return

    if not isfinite(payment) or payment < 0:
        messagebox.showerror(
            "Error",
            "Please enter a valid amount!"
        )
        return

    if payment < total:
        messagebox.showwarning(
            "Warning",
            "Not enough money!"
        )
        return

    change = payment - total

    if show_receipt(payment, change):
        clear_cart()


# Function 7: สร้างและแสดงใบเสร็จ
def show_receipt(payment, change):
    now = datetime.now()

    receipt = "LITTLE BITES CAFE\n"
    receipt += "-------------------------\n"
    receipt += f"Date: {now:%d/%m/%Y %H:%M:%S}\n"
    receipt += "-------------------------\n"

    for name, quantity in cart.items():
        price = menu[name] * quantity
        receipt += f"{name} x{quantity}: {price} Baht\n"

    receipt += "-------------------------\n"
    receipt += f"Total: {calculate_total():.2f} Baht\n"
    receipt += f"Paid: {payment:.2f} Baht\n"
    receipt += f"Change: {change:.2f} Baht\n"
    receipt += "-------------------------\n"
    receipt += "Thank you for your order!"

    try:
        filepath = save_receipt(receipt)

    except OSError:
        messagebox.showerror(
            "Error",
            "Could not save receipt. Basket retained."
        )
        return False

    messagebox.showinfo(
        "Receipt",
        receipt + f"\n\nSaved to:\n{filepath}"
    )

    return True


# Function 8: ล้างตะกร้า
def clear_cart():
    cart.clear()
    print("Basket cleared!")


# Function 9: บันทึกใบเสร็จลงไฟล์
def save_receipt(receipt_text):
    folder = Path(__file__).resolve().parent / "receipts"

    folder.mkdir(exist_ok=True)

    filename = datetime.now().strftime(
        "receipt_%Y%m%d_%H%M%S_%f.txt"
    )

    filepath = folder / filename

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(receipt_text)

    return filepath


# ==========================
# Main Program
# ==========================

if __name__ == "__main__":

    # ซ่อนหน้าต่างหลักของ Tkinter
    root = Tk()
    root.withdraw()

    try:
        show_menu()

        while True:
            print("\n========== OPTIONS ==========")
            print("1. Add food")
            print("2. Remove food")
            print("3. View basket")
            print("4. Checkout")
            print("5. Clear basket")
            print("0. Exit")

            choice = input("Select option: ")

            if choice == "1":
                add_to_cart()

            elif choice == "2":
                remove_from_cart()

            elif choice == "3":
                show_history()

            elif choice == "4":
                checkout()

            elif choice == "5":
                clear_cart()

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                messagebox.showerror(
                    "Error",
                    "Invalid option!"
                )

    finally:
        root.destroy()

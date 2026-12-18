# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 2
# Question No : 2.1 (driver script)
# Title       : Modular Retail Inventory & Billing System
# ===============================================================
"""Driver script. Uses billing_utils (helper module), math and datetime."""

import math
from datetime import datetime

import billing_utils as bu


def load_demo_cart(cart, inventory):
    for item_id, qty in [("P101", 2), ("P102", 3), ("P105", 4), ("P106", 1), ("P108", 2)]:
        ok, msg = bu.add_to_cart(cart, inventory, item_id, qty)
        print("  " + msg)


def show_cart(cart):
    if not cart:
        print("  Cart is empty.")
        return
    print(f"\n{'ID':<6}{'Item':<26}{'Qty':>4}{'Amount':>12}")
    for line in cart:
        print(f"{line['id']:<6}{line['name']:<26}{line['qty']:>4}{line['gross']:>12.2f}")
    subtotal = math.fsum(line["net"] for line in cart)
    print(f"  Running subtotal (after promo): Rs. {subtotal:.2f}")


def main():
    inventory = bu.build_inventory()
    cart = []
    print(f"Retail Billing System | {datetime.now().strftime('%d-%b-%Y %H:%M')}")
    while True:
        print("\n1. Show inventory  2. Add item  3. View cart  4. Checkout  5. Load demo cart  0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            bu.show_inventory(inventory)
        elif choice == "2":
            item_id = input("  Item ID: ")
            try:
                qty = int(input("  Quantity: "))
            except ValueError:
                print("  [!] Quantity must be a whole number.")
                continue
            print("  " + bu.add_to_cart(cart, inventory, item_id, qty)[1])
        elif choice == "3":
            show_cart(cart)
        elif choice == "4":
            if not cart:
                print("  Cart is empty - add items first.")
                continue
            customer = input("  Customer name (Enter for Walk-in): ").strip() or "Walk-in Customer"
            print()
            print(bu.generate_invoice(cart, customer))
            cart.clear()
        elif choice == "5":
            load_demo_cart(cart, inventory)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  [!] Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")

# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 2
# Question No : 2.1 (helper module)
# Title       : billing_utils - helper functions for the retail billing system
# ===============================================================
"""Helper module: inventory, cart handling, tiered discounts, GST and invoice text."""

import math
from datetime import datetime

# Tiered discount on the cart subtotal: (minimum subtotal, discount %)
DISCOUNT_TIERS = [(5000, 15), (2000, 10), (1000, 5), (0, 0)]

# Sets used for promo analysis
PROMO_CATEGORIES = {"Beverages", "Snacks"}
PROMO_ITEMS = {"P105", "P108"}
PROMO_ITEM_DISCOUNT = 5  # extra % off on promo items


def build_inventory():
    """Nested dictionary: item_id -> {name, category, price, stock, gst}."""
    return {
        "P101": {"name": "Basmati Rice 5kg", "category": "Grocery", "price": 520.0, "stock": 40, "gst": 5},
        "P102": {"name": "Toor Dal 1kg", "category": "Grocery", "price": 160.0, "stock": 60, "gst": 5},
        "P103": {"name": "Sunflower Oil 1L", "category": "Grocery", "price": 145.0, "stock": 50, "gst": 5},
        "P104": {"name": "Notebook A4 (Pack of 6)", "category": "Stationery", "price": 240.0, "stock": 100, "gst": 12},
        "P105": {"name": "Cold Drink 2L", "category": "Beverages", "price": 95.0, "stock": 80, "gst": 18},
        "P106": {"name": "Bluetooth Earphones", "category": "Electronics", "price": 1299.0, "stock": 15, "gst": 18},
        "P107": {"name": "LED Bulb 9W", "category": "Electronics", "price": 120.0, "stock": 70, "gst": 12},
        "P108": {"name": "Namkeen Mix 400g", "category": "Snacks", "price": 110.0, "stock": 90, "gst": 12},
    }


def round_money(value):
    """Round half up to 2 decimals using math.floor."""
    return math.floor(value * 100 + 0.5) / 100


def show_inventory(inventory):
    print(f"\n{'ID':<6}{'Item':<26}{'Category':<13}{'Price':>9}{'Stock':>7}{'GST%':>6}")
    print("-" * 67)
    for item_id, d in inventory.items():
        print(f"{item_id:<6}{d['name']:<26}{d['category']:<13}{d['price']:>9.2f}{d['stock']:>7}{d['gst']:>6}")


def _make_line(item_id, details, qty):
    gross = details["price"] * qty
    promo_discount = 0.0
    if item_id in PROMO_ITEMS:
        promo_discount = round_money(gross * PROMO_ITEM_DISCOUNT / 100)
    return {
        "id": item_id, "name": details["name"], "category": details["category"],
        "price": details["price"], "qty": qty, "gst": details["gst"],
        "gross": gross, "promo_discount": promo_discount, "net": gross - promo_discount,
    }


def add_to_cart(cart, inventory, item_id, qty):
    """Add qty of item_id to the cart (a list of dicts). Returns (ok, message)."""
    item_id = item_id.strip().upper()
    if item_id not in inventory:
        return False, f"Item '{item_id}' not found."
    if qty <= 0:
        return False, "Quantity must be a positive number."
    details = inventory[item_id]
    if qty > details["stock"]:
        return False, f"Only {details['stock']} unit(s) of {details['name']} in stock."
    details["stock"] -= qty
    for i, line in enumerate(cart):
        if line["id"] == item_id:
            cart[i] = _make_line(item_id, details, line["qty"] + qty)
            break
    else:
        cart.append(_make_line(item_id, details, qty))
    return True, f"Added {qty} x {details['name']}."


def tiered_discount_rate(subtotal):
    for minimum, rate in DISCOUNT_TIERS:
        if subtotal >= minimum:
            return rate
    return 0


def compute_totals(cart):
    gross = math.fsum(line["gross"] for line in cart)
    promo_discount = math.fsum(line["promo_discount"] for line in cart)
    subtotal = math.fsum(line["net"] for line in cart)
    rate = tiered_discount_rate(subtotal)
    tier_discount = round_money(subtotal * rate / 100)
    taxable = subtotal - tier_discount

    gst_by_slab = {}
    for line in cart:
        taxable_line = line["net"] * (1 - rate / 100)
        gst_by_slab[line["gst"]] = gst_by_slab.get(line["gst"], 0.0) + taxable_line * line["gst"] / 100
    gst_by_slab = {slab: round_money(v) for slab, v in sorted(gst_by_slab.items())}
    gst_total = math.fsum(gst_by_slab.values())

    exact_total = round_money(taxable + gst_total)
    payable = math.ceil(exact_total)
    return {
        "gross": round_money(gross), "promo_discount": round_money(promo_discount),
        "subtotal": round_money(subtotal), "tier_rate": rate, "tier_discount": tier_discount,
        "taxable": round_money(taxable), "gst_by_slab": gst_by_slab,
        "gst_total": round_money(gst_total), "exact_total": exact_total,
        "round_off": round_money(payable - exact_total), "payable": payable,
    }


def category_analysis(cart):
    """Set operations: purchased categories vs promo categories / promo items."""
    purchased = {line["category"] for line in cart}
    items_bought = {line["id"] for line in cart}
    return {
        "purchased": purchased,
        "promo_hit": purchased & PROMO_CATEGORIES,
        "non_promo": purchased - PROMO_CATEGORIES,
        "promo_missed": PROMO_CATEGORIES - purchased,
        "promo_items_bought": items_bought & PROMO_ITEMS,
    }


def generate_invoice(cart, customer="Walk-in Customer"):
    now = datetime.now()
    totals = compute_totals(cart)
    analysis = category_analysis(cart)
    w = 70
    lines = ["=" * w, "RISHIKHA RETAIL MART - TAX INVOICE".center(w), "=" * w,
             f"Invoice No : INV-{now.strftime('%Y%m%d%H%M%S')}",
             f"Date/Time  : {now.strftime('%d-%b-%Y %H:%M:%S')}",
             f"Customer   : {customer}", "-" * w,
             f"{'ID':<6}{'Item':<26}{'Qty':>4}{'Rate':>9}{'Amount':>12}{'GST%':>6}", "-" * w]
    for line in cart:
        lines.append(f"{line['id']:<6}{line['name']:<26}{line['qty']:>4}{line['price']:>9.2f}"
                     f"{line['gross']:>12.2f}{line['gst']:>6}")
        if line["promo_discount"]:
            lines.append(f"{'':<6}{'  promo discount (' + str(PROMO_ITEM_DISCOUNT) + '%)':<26}"
                         f"{'':>13}{-line['promo_discount']:>12.2f}")
    lines += ["-" * w,
              f"{'Gross amount':<50}{totals['gross']:>20.2f}",
              f"{'Promo discount':<50}{-totals['promo_discount']:>20.2f}",
              f"{'Subtotal':<50}{totals['subtotal']:>20.2f}",
              f"{'Tier discount (' + str(totals['tier_rate']) + '%)':<50}{-totals['tier_discount']:>20.2f}",
              f"{'Taxable value':<50}{totals['taxable']:>20.2f}"]
    for slab, amount in totals["gst_by_slab"].items():
        lines.append(f"{'GST @ ' + str(slab) + '% (CGST+SGST)':<50}{amount:>20.2f}")
    lines += [f"{'Round off':<50}{totals['round_off']:>20.2f}", "=" * w,
              f"{'AMOUNT PAYABLE (Rs.)':<50}{totals['payable']:>20.2f}", "=" * w,
              "Purchased categories   : " + ", ".join(sorted(analysis["purchased"])),
              "Promo categories hit   : " + (", ".join(sorted(analysis["promo_hit"])) or "None"),
              "Non-promo categories   : " + (", ".join(sorted(analysis["non_promo"])) or "None"),
              "Promo items purchased  : " + (", ".join(sorted(analysis["promo_items_bought"])) or "None"),
              "Thank you for shopping with us!", "=" * w]
    return "\n".join(lines)

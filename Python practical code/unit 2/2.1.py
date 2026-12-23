# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 2
# Question: 2.1

def calculate_bill(cart):
    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    # Tiered discount
    if subtotal >= 5000:
        discount = subtotal * 0.15
    elif subtotal >= 2000:
        discount = subtotal * 0.10
    elif subtotal >= 1000:
        discount = subtotal * 0.05
    else:
        discount = 0

    taxable_amount = subtotal - discount

    gst = taxable_amount * 0.18
    total = taxable_amount + gst

    return subtotal, discount, gst, total


def print_invoice(cart):
    subtotal, discount, gst, total = calculate_bill(cart)

    print("\n======= FINAL INVOICE =======")

    for item in cart:
        amount = item["price"] * item["quantity"]
        print(item["name"], "x", item["quantity"], "=", amount)

    print("-----------------------------")
    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("GST (18%):", gst)
    print("Total Amount:", total)
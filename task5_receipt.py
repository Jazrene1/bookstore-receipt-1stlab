# Task 5: Put it all together (15 points)
#
# Combine your work from tasks 2, 3 and 4 into one receipt program. Copy and paste
# the parts you need from your own earlier files.
#
# The first seven lines read the input for you. Do not change them.
# Example, if the input is "  juan ", " CRUZ", "intro to python", P250, 2, student and 500,
# the program must print EXACTLY these lines:
#
#     Customer: Juan Cruz
#     Book: Intro To Python x2
#     Subtotal: 500.00
#     Discount: 75.00
#     Handling fee (3%): 12.75
#     Total: 437.75
#     Paid: 500.00
#     Change: 62 pesos and 25 centavos
#
# Notes:
#   Subtotal and discount work as in tasks 3 and 4 (student 15%, teacher or staff 10%,
#   extra 50 off at 1000 or more).
#   The handling fee is 3% of the amount AFTER the discount.
#   Total = (subtotal - discount) + handling fee, all rounded to 2 decimals.
#   If the payment is not enough, the last two lines are replaced by one line:
#       Short by 25.50
#
# RULE: never put text inside input(). The grader types the answers for you.

first_name = input()
last_name = input()
book = input()
price_text = input()
qty = int(input())
customer_type = input()
payment = float(input())

# TODO: write your code below

first_name = first_name.strip().title()
last_name = last_name.strip().title()
book = book.strip().title()
customer_type = customer_type.strip().lower()

price = float(price_text.replace("P", "").replace(",", ""))
subtotal = round(price * qty, 2)

if customer_type == "student":
    discount = subtotal * 0.15
elif customer_type == "teacher" or customer_type == "staff":
    discount = subtotal * 0.10
else:
    discount = 0

if subtotal >= 1000:
    discount += 50

discount = round(discount, 2)
after_discount = round(subtotal - discount, 2)
handling_fee = round(after_discount * 0.03, 2)
total = round(after_discount + handling_fee, 2)

print(f"Customer: {first_name} {last_name}")
print(f"Book: {book} x{qty}")
print(f"Subtotal: {subtotal:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Handling fee (3%): {handling_fee:.2f}")
print(f"Total: {total:.2f}")

if payment >= total:
    print(f"Paid: {payment:.2f}")
    change_cents = round((payment - total) * 100)
    pesos = change_cents // 100
    centavos = change_cents % 100
    print(f"Change: {pesos} pesos and {centavos} centavos")
else:
    missing = round(total - payment, 2)
    print(f"Short by {missing:.2f}")
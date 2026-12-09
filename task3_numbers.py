# Task 3: Numbers (15 points)
#
# The first three lines read the input for you. Do not change them.
# price_text is typed like P250 or P1,250.50, so you must remove the "P" and any
# commas before converting it to a number.
#
# Print exactly five lines. Example, if the input is P250, 3 and 1000:
#     Subtotal: 750.00
#     Handling fee (3%): 22.50
#     Total: 772.50
#     Change: 227 pesos and 50 centavos
#     Packing: 0 box(es) and 3 loose
#
# Rules:
#   Subtotal     = price x quantity, rounded to 2 decimals
#   Handling fee = 3% of the subtotal, rounded to 2 decimals
#   Total        = subtotal + handling fee, rounded to 2 decimals
#   Change       = payment - total, rounded to 2 decimals. Show it as whole pesos and
#                  centavos. Hint: work in centavos first (change x 100), then use // and %.
#   Packing      = books go in boxes of 12. Show full boxes (quantity // 12) and the
#                  loose books left over (quantity % 12).
# Show money with 2 decimals using f"{value:.2f}".
# You may assume the payment is always enough.
#
# RULE: never put text inside input(). The grader types the answers for you.

price_text = input()
qty = int(input())
payment = float(input())

# TODO: write your code below
price = float(price_text.replace("P", "").replace(",", ""))

subtotal = round(price * qty, 2)
handling_fee = round(subtotal * 0.03, 2)
total = round(subtotal + handling_fee, 2)

change_cents = round((payment - total) * 100)
pesos = change_cents // 100
centavos = change_cents % 100

boxes = qty // 12
loose = qty % 12

print(f"Subtotal: {subtotal:.2f}")
print(f"Handling fee (3%): {handling_fee:.2f}")
print(f"Total: {total:.2f}")
print(f"Change: {pesos} pesos and {centavos} centavos")
print(f"Packing: {boxes} box(es) and {loose} loose")
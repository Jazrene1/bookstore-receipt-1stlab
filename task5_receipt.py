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

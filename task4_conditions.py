# Task 4: Conditions (25 points)
#
# Discount rules for the bookstore:
#     student            -> 15% off the subtotal
#     teacher or staff   -> 10% off the subtotal
#     any other customer -> no percentage discount
# Extra rule: if the subtotal is 1000 or more, take an additional 50 pesos off.
# Both rules can apply together (for example a student with a 1200 peso order).
#
# The customer type may be typed in any capitalisation and with extra spaces,
# so " TEACHER " counts as teacher.
#
# The first three lines read the input for you. Do not change them.
# Print exactly three lines. Example, if the input is student, 400 and 400:
#     Discount: 60.00
#     Payable: 340.00
#     Payment OK
#
# Rules:
#   Discount = percentage discount + the extra 50 if it applies, rounded to 2 decimals
#   Payable  = subtotal - discount, rounded to 2 decimals
#   Last line is "Payment OK" if the payment covers the payable amount
#   (paying the exact amount is OK). Otherwise print how much is missing:
#       Short by 25.50
#   (payable minus payment, with 2 decimals)
#
# RULE: never put text inside input(). The grader types the answers for you.

customer_type = input()
subtotal = float(input())
payment = float(input())

# TODO: write your code below

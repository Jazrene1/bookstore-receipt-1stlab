# Task 1: Bug hunt (10 points)
#
# The bookstore gives a price level based on how many copies of one book a customer buys:
#     50 copies or more   -> Wholesale
#     10 to 49 copies     -> Bulk
#     1 to 9 copies       -> Retail
#
# The program below was written by a tired classmate and it prints the wrong level
# for some inputs. There is MORE THAN ONE mistake. Run the tests, find them, and fix them.
#
# Your commit message must say what the bugs were (example: "Fix level bugs: ...").

copies = int(input())

if copies >= 50:
    print("Wholesale")
elif copies >= 10:
    print("Bulk")
else:
    print("Retail")
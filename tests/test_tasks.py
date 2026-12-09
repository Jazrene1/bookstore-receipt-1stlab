import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(script, *answers):
    """Run a student script, type the answers, return its non-empty output lines."""
    p = subprocess.run(
        [sys.executable, os.path.join(ROOT, script)],
        input="\n".join(str(a) for a in answers) + "\n",
        capture_output=True, text=True, timeout=5, cwd=ROOT,
    )
    return [line.strip() for line in p.stdout.splitlines() if line.strip()]


class Task1BugHunt(unittest.TestCase):
    def check(self, copies, level):
        self.assertEqual(run("task1_bughunt.py", copies), [level])

    def test_retail_low(self): self.check(1, "Retail")
    def test_retail_top(self): self.check(9, "Retail")
    def test_bulk_edge(self): self.check(10, "Bulk")
    def test_bulk_top(self): self.check(49, "Bulk")
    def test_wholesale_edge(self): self.check(50, "Wholesale")
    def test_wholesale_high(self): self.check(300, "Wholesale")


class Task2Strings(unittest.TestCase):
    A = ("  juan ", " CRUZ", " intro to python ", 2, "BK-2024-1234")
    B = ("ana", "lim", "notebook", 10, "12345")

    def line(self, i, a, b):
        self.assertEqual(run("task2_strings.py", *self.A)[i:i + 1], [a])
        self.assertEqual(run("task2_strings.py", *self.B)[i:i + 1], [b])

    def test_student(self): self.line(0, "Student: Cruz, Juan", "Student: Lim, Ana")
    def test_username(self): self.line(1, "Username: jcruz", "Username: alim")
    def test_book(self): self.line(2, "Book: Intro To Python x2", "Book: Notebook x10")
    def test_ref(self): self.line(3, "Ref: BK*******234", "Ref: 12345")


class Task3Numbers(unittest.TestCase):
    A = ("P250", 3, 1000)
    B = ("P85.50", 30, 3000)
    C = ("P99.99", 25, 3000)

    def line(self, i, a, b, c):
        self.assertEqual(run("task3_numbers.py", *self.A)[i:i + 1], [a])
        self.assertEqual(run("task3_numbers.py", *self.B)[i:i + 1], [b])
        self.assertEqual(run("task3_numbers.py", *self.C)[i:i + 1], [c])

    def test_subtotal(self): self.line(0, "Subtotal: 750.00", "Subtotal: 2565.00", "Subtotal: 2499.75")
    def test_fee(self): self.line(1, "Handling fee (3%): 22.50", "Handling fee (3%): 76.95", "Handling fee (3%): 74.99")
    def test_total(self): self.line(2, "Total: 772.50", "Total: 2641.95", "Total: 2574.74")
    def test_change(self):
        self.line(3, "Change: 227 pesos and 50 centavos", "Change: 358 pesos and 5 centavos",
                  "Change: 425 pesos and 26 centavos")
    def test_packing(self):
        self.line(4, "Packing: 0 box(es) and 3 loose", "Packing: 2 box(es) and 6 loose",
                  "Packing: 2 box(es) and 1 loose")


class Task4Conditions(unittest.TestCase):
    def check(self, answers, discount, payable, verdict):
        self.assertEqual(run("task4_conditions.py", *answers),
                         [f"Discount: {discount}", f"Payable: {payable}", verdict])

    def test_student(self): self.check(("student", 400, 400), "60.00", "340.00", "Payment OK")
    def test_teacher_messy_text_short_payment(self): self.check((" TEACHER ", 300, 200), "30.00", "270.00", "Short by 70.00")
    def test_staff_rounding(self): self.check(("staff", 299.99, 270), "30.00", "269.99", "Payment OK")
    def test_regular_no_discount(self): self.check(("regular", 999.99, 1000), "0.00", "999.99", "Payment OK")
    def test_extra_50_exact_payment(self): self.check(("regular", 1000, 950), "50.00", "950.00", "Payment OK")
    def test_one_centavo_short(self): self.check(("regular", 1000, 949.99), "50.00", "950.00", "Short by 0.01")
    def test_student_both_rules(self): self.check(("student", 1200, 1000), "230.00", "970.00", "Payment OK")
    def test_teacher_both_rules_short(self): self.check(("Teacher", 1500, 1000), "200.00", "1300.00", "Short by 300.00")


class Task5Receipt(unittest.TestCase):
    def test_student_receipt(self):
        self.assertEqual(run("task5_receipt.py", "  juan ", " CRUZ", "intro to python", "P250", 2, "student", 500), [
            "Customer: Juan Cruz", "Book: Intro To Python x2", "Subtotal: 500.00", "Discount: 75.00",
            "Handling fee (3%): 12.75", "Total: 437.75", "Paid: 500.00", "Change: 62 pesos and 25 centavos"])

    def test_big_order_both_discounts(self):
        self.assertEqual(run("task5_receipt.py", "ana", "lim", "calculus", "P1,250", 2, "teacher", 3000), [
            "Customer: Ana Lim", "Book: Calculus x2", "Subtotal: 2500.00", "Discount: 300.00",
            "Handling fee (3%): 66.00", "Total: 2266.00", "Paid: 3000.00", "Change: 734 pesos and 0 centavos"])

    def test_short_payment(self):
        self.assertEqual(run("task5_receipt.py", "ben", "santos", "pencil set", "P40", 3, "regular", 100), [
            "Customer: Ben Santos", "Book: Pencil Set x3", "Subtotal: 120.00", "Discount: 0.00",
            "Handling fee (3%): 3.60", "Total: 123.60", "Short by 23.60"])

    def test_rounding_case(self):
        self.assertEqual(run("task5_receipt.py", "cara", "diaz", "atlas", "P99.99", 3, "staff", 300), [
            "Customer: Cara Diaz", "Book: Atlas x3", "Subtotal: 299.97", "Discount: 30.00",
            "Handling fee (3%): 8.10", "Total: 278.07", "Paid: 300.00", "Change: 21 pesos and 93 centavos"])


if __name__ == "__main__":
    unittest.main()

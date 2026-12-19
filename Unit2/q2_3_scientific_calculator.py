# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 2 | Question: 2.3
import math


class NegativeSqrtError(ValueError):
    pass


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        if a <= 0:
            raise NegativeSqrtError("Logarithm requires a positive number")
        return math.log10(a)
    if op == "sin":
        return math.sin(math.radians(a))
    raise ValueError(f"Unsupported operation: {op}")


if __name__ == "__main__":
    history = []
    operations = [
        ("add", 10, 5),
        ("div", 10, 0),
        ("sqrt", -9),
        ("sqrt", 144),
        ("log", 1000),
        ("sin", 30),
        ("pow", 10.0, 400.0),
    ]

    for item in operations:
        try:
            result = calculate(*item)
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as exc:
            print("ERR:", item, exc)
        else:
            entry = (item, round(result, 6))
            history.append(entry)
            print("OK:", entry)
        finally:
            print("[Audit] history count =", len(history))
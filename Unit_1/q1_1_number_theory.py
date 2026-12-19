# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 1 | Question: 1.1
import math

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Placeholder  6.Exit")
    ch = input("Choice: ").strip()
    if ch not in {"1", "2", "3", "4", "5", "6"}:
        continue
    if ch == "6":
        break
    if ch == "5":
        pass
        print("Coming soon.")
        continue
    raw = input("Positive integer: ").strip()
    if not raw.isdigit() or int(raw) <= 0:
        continue
    n = int(raw)
    if ch == "1":
        is_p = n >= 2 and all(n % i != 0 for i in range(2, int(math.isqrt(n)) + 1))
        temp, d, factors = n, 2, []
        while d * d <= temp:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1
        if temp > 1:
            factors.append(temp)
        print("Prime:", is_p, "Factors:", factors)
    elif ch == "2":
        s = str(n)
        arm = sum(int(c) ** len(s) for c in s) == n
        print("Armstrong:", arm, "Palindrome:", s == s[::-1])
    elif ch == "3":
        raw2 = input("Second integer: ").strip()
        if raw2.isdigit() and int(raw2) > 0:
            m = int(raw2)
            g = math.gcd(n, m)
            print("GCD:", g, "LCM:", (n * m) // g)
    elif ch == "4":
        for i in range(1, n + 1):
            print(" " * (n - i) + "".join(str(x) for x in range(1, i + 1)) + "".join(str(x) for x in range(i - 1, 0, -1)))
# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 1
# Question No : 1.1
# Title       : Menu-Driven Number Theory Suite
# ===============================================================
"""Menu-driven console program covering:
(a) Prime factors & prime check
(b) Armstrong & Palindrome verification
(c) GCD / LCM calculation using operators
(d) Nested-loop numeric pyramid pattern
"""


def read_int(prompt, minimum=None, maximum=None):
    """Read an integer using explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting str -> int
        except ValueError:
            print("  [!] Invalid input. Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  [!] Number must be >= {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  [!] Number must be <= {maximum}.")
            continue
        return value


# ---------------------------------------------------------------
# (a) Prime factors & prime check
# ---------------------------------------------------------------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = read_int("Enter an integer (>= 2): ", minimum=2)
    state = "PRIME" if is_prime(n) else "COMPOSITE"
    print(f"  {n} is {state}.")
    factors = prime_factors(n)
    # build exponent form, e.g. 2^2 x 3 x 7
    parts = []
    for f in sorted(set(factors)):
        count = factors.count(f)
        parts.append(f"{f}^{count}" if count > 1 else str(f))
    print(f"  Prime factors : {factors}")
    print(f"  Factorisation : {n} = {' x '.join(parts)}")


# ---------------------------------------------------------------
# (b) Armstrong & Palindrome
# ---------------------------------------------------------------
def option_armstrong_palindrome():
    n = read_int("Enter a non-negative integer: ", minimum=0)
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    if total == n:
        print(f"  {n} is an Armstrong number (sum of digit^{power} = {total}).")
    else:
        print(f"  {n} is NOT an Armstrong number (sum of digit^{power} = {total}).")
    if digits == digits[::-1]:
        print(f"  {n} is a Palindrome.")
    else:
        print(f"  {n} is NOT a Palindrome (reverse = {digits[::-1]}).")


# ---------------------------------------------------------------
# (c) GCD / LCM
# ---------------------------------------------------------------
def option_gcd_lcm():
    a = read_int("Enter first positive integer  : ", minimum=1)
    b = read_int("Enter second positive integer : ", minimum=1)
    x, y = a, b
    while y != 0:          # Euclid's algorithm using the % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd   # LCM via the identity gcd * lcm = a * b
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


# ---------------------------------------------------------------
# (d) Numeric pyramid
# ---------------------------------------------------------------
def option_pyramid():
    rows = read_int("Enter number of rows (1-9): ", minimum=1, maximum=9)
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print("  ", end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


def show_menu():
    print("\n========== NUMBER THEORY SUITE ==========")
    print(" 1. Prime factors & prime check")
    print(" 2. Armstrong & Palindrome verification")
    print(" 3. GCD / LCM calculation")
    print(" 4. Numeric pyramid pattern")
    print(" 5. (Reserved for a future option)")
    print(" 0. Exit")
    print("=========================================")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (0-5): ").strip()
        if not choice.isdigit():
            print("  [!] Invalid choice. Please enter a number from 0 to 5.")
            continue
        choice = int(choice)
        if choice == 1:
            option_prime()
        elif choice == 2:
            option_armstrong_palindrome()
        elif choice == 3:
            option_gcd_lcm()
        elif choice == 4:
            option_pyramid()
        elif choice == 5:
            pass  # placeholder: future option (e.g. perfect-number checker)
            print("  This option is reserved for a future feature. Coming soon!")
        elif choice == 0:
            print("Thank you for using the Number Theory Suite. Goodbye!")
            break
        else:
            print("  [!] Choice out of range. Please pick 0-5.")
            continue


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")

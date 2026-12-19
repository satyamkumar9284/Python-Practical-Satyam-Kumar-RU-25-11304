# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 1 | Question: 1.1
# Menu-driven number theory and pattern suite.

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, divisor = [], 2
    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return sum(int(d) ** len(digits) for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd_lcm(a, b):
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd if gcd else 0
    return gcd, lcm

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Future option  0.Exit")
    choice = input("Enter choice: ").strip()
    if not choice.isdigit():
        print("Invalid choice. Enter a number.")
        continue
    choice = int(choice)

    if choice == 0:
        print("Program ended.")
        break
    elif choice == 1:
        try:
            n = int(input("Enter positive integer: "))
            if n < 1:
                raise ValueError
        except ValueError:
            print("Please enter a positive integer.")
            continue
        print("Prime:", prime_check(n))
        print("Prime factors:", prime_factors(n))
    elif choice == 2:
        try:
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                raise ValueError
        except ValueError:
            print("Please enter a non-negative integer.")
            continue
        print("Armstrong:", is_armstrong(n))
        print("Palindrome:", is_palindrome(n))
    elif choice == 3:
        try:
            a, b = map(int, input("Enter two integers separated by space: ").split())
        except ValueError:
            print("Enter exactly two integers.")
            continue
        g, l = gcd_lcm(a, b)
        print("GCD:", g, "LCM:", l)
    elif choice == 4:
        try:
            rows = int(input("Number of rows (1-9): "))
            if not 1 <= rows <= 9:
                raise ValueError
        except ValueError:
            print("Rows must be from 1 to 9.")
            continue
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == 5:
        pass  # Placeholder for a future feature.
        print("This option is reserved for future use.")
    else:
        print("Unknown choice. Try again.")

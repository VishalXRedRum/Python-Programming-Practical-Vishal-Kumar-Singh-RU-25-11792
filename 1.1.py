# Name: Vishal Kumar Singh  Roll No: RU-25-11792  Unit: 1  Question: 1.1
# Menu-driven number theory and pattern suite

while True:
    print("\n1.Prime factors and prime check  2.Armstrong  3.Palindrome")
    print("4.GCD/LCM  5.Number pattern  6.Exit")
    choice = input("Choice: ")

    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Invalid choice")
        continue
    if choice == "6":
        break

    if choice == "1":
        n = int(input("Enter a positive integer: "))
        if n <= 0:
            print("Enter a positive number")
            continue
        factors = [i for i in range(1, n + 1) if n % i == 0]
        print("Factors:", factors)
        print("Prime" if len(factors) == 2 else "Not prime")

    elif choice == "2":
        n = int(input("Enter a number: "))
        digits = str(abs(n))
        total = sum(int(d) ** len(digits) for d in digits)
        print("Armstrong" if n >= 0 and total == n else "Not Armstrong")

    elif choice == "3":
        value = input("Enter a number or word: ")
        print("Palindrome" if value == value[::-1] else "Not palindrome")

    elif choice == "4":
        a = int(input("First number: "))
        b = int(input("Second number: "))
        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y
        gcd = x
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd, "LCM:", lcm)

    elif choice == "5":
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    else:
        pass

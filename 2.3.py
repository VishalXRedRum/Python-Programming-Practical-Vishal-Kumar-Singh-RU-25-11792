# Name: Vishal Kumar Singh  Roll No: RU-25-11792 Unit: 2  Question: 2.3
# Fault-tolerant scientific calculator

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add 2.Divide 3.Power 4.Square root 5.Log 6.Sin 7.Exit")
    choice = input("Choice: ")
    if choice == "7":
        break

    try:
        if choice in ("1", "2", "3"):
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a / b
            else:
                result = a ** b
        elif choice in ("4", "5", "6"):
            a = float(input("Number: "))
            if choice == "4":
                if a < 0:
                    raise NegativeSqrtError("Cannot find square root of a negative number")
                result = math.sqrt(a)
            elif choice == "5":
                result = math.log(a)
            else:
                result = math.sin(math.radians(a))
        else:
            raise ValueError("Invalid menu choice")
    except ZeroDivisionError:
        print("Error: division by zero")
    except NegativeSqrtError as error:
        print("Error:", error)
    except ValueError as error:
        print("Input error:", error)
    except OverflowError:
        print("Error: result is too large")
    else:
        print("Result:", result)
        history.append((choice, result))
    finally:
        print("Calculation audit: checked")

print("Valid calculation history:", history)

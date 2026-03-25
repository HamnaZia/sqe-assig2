# Simple Calculator (Buggy Version)

def add(a, b):
    return a - b   # BUG 1: wrong operation (should be +)

def subtract(a, b):
    return a + b   # BUG 2: wrong operation (should be -)

def multiply(a, b):
    result = 0
    for i in range(b):
        result += a
    return result

def divide(a, b):
    return a / b   # BUG 3: no check for division by zero

def calculator():
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice: ")

    num1 = input("Enter first number: ")   # BUG 4: not converted to int/float
    num2 = input("Enter second number: ")

    if choice == 1:   # BUG 5: comparing string with int
        print("Result:", add(num1, num2))
    elif choice == 2:
        print("Result:", subtract(num1, num2))
    elif choice == 3:
        print("Result:", multiply(num1, num2))
    elif choice == 4:
        print("Result:", divide(num1, num2))
    else:
        print("Invalid choice")

calculator()

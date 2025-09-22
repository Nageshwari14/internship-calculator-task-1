import math

# --- Basic Operations ---
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return " Error! Division by zero."
    return a / b

def modulus(a, b):
    if b == 0:
        return " Error! Modulus by zero."
    return a % b

def power(a, b):
    return a ** b

def floor_division(a, b):
    if b == 0:
        return " Error! Division by zero."
    return a // b

def square_root(a):
    if a < 0:
        return " Error! Square root of negative number."
    return math.sqrt(a)


# --- Main Program ---
history = []  # To store past calculations

while True:
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    print("6. Power (x^y)")
    print("7. Floor Division")
    print("8. Square Root")
    print("9. Show History")
    print("10. Exit")

    choice = input("Enter choice (1-10): ")

    if choice == '10':
        print(" Exiting... Goodbye!")
        break

    elif choice == '9':  # Show history
        if not history:
            print(" No calculations yet.")
        else:
            print("\n--- Calculation History ---")
            for h in history:
                print(h)
        continue

    # Square root needs only one number
    if choice == '8':
        num = float(input("Enter a number: "))
        result = square_root(num)
        print("Result:", result)
        history.append(f"√{num} = {result}")
        continue

    # For other operations, take two numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        result = add(num1, num2)
        history.append(f"{num1} + {num2} = {result}")
    elif choice == '2':
        result = subtract(num1, num2)
        history.append(f"{num1} - {num2} = {result}")
    elif choice == '3':
        result = multiply(num1, num2)
        history.append(f"{num1} * {num2} = {result}")
    elif choice == '4':
        result = divide(num1, num2)
        history.append(f"{num1} / {num2} = {result}")
    elif choice == '5':
        result = modulus(num1, num2)
        history.append(f"{num1} % {num2} = {result}")
    elif choice == '6':
        result = power(num1, num2)
        history.append(f"{num1} ^ {num2} = {result}")
    elif choice == '7':
        result = floor_division(num1, num2)
        history.append(f"{num1} // {num2} = {result}")
    else:
        result = " Invalid choice! Try again."

    print("Result:", result)

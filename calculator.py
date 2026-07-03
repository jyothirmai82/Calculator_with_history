import os
History_File = "history.txt"
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b
def modulus(a, b):
    return a % b
def power(a, b):
    return a ** b
def save_history(expression):
    with open(History_File, "a") as file:
        file.write(expression + "\n")
def show_history():
    if not os.path.exists(History_File):
        print("\nNo history found.\n")
        return
    with open(History_File, "r") as file:
        history = file.readlines()

    if len(history) == 0:
        print("\nHistory is empty.\n")
    else:
        print("\n========== HISTORY ==========")
        for line in history:
            print(line.strip())
        print("-"*20)

def clear_history():
    open(History_File, "w").close()
    print("\nHistory cleared successfully!\n")

while True:
    print("\n===== CALCULATOR WITH HISTORY =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Show History")
    print("8. Clear History")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "9":
        print("Thank you for using Calculator!")
        break
    elif choice in ["1","2","3","4","5","6"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == "1":
            result = add(num1, num2)
            expression = f"{num1} + {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
        elif choice == "2":
            result = subtract(num1, num2)
            expression = f"{num1} - {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
        elif choice == "3":
            result = multiply(num1, num2)
            expression = f"{num1} * {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
        elif choice == "4":
            result = divide(num1, num2)
            expression = f"{num1} / {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
        elif choice == "5":
            result = modulus(num1, num2)
            expression = f"{num1} % {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
        elif choice == "6":
            result = power(num1, num2)
            expression = f"{num1} ** {num2} = {result}"
            print("Result =", result)
            save_history(expression)
            input("\nPress Enter to continue...")
    elif choice == "7":
            show_history()
            input("\nPress Enter to continue...")
    elif choice == "8":
            clear_history()
            input("\nPress Enter to continue...")
    else:
            print("Invalid choice! Please try again.")
import math

def get_number_input(prompt_message):
    while True:
        user_input = input(prompt_message).strip().lower()
        if user_input == 'x':
            return None
        try:
            number = float(user_input)
            return number
        except ValueError:
            print("Invalid input. Please enter a valid number or 'x' to quit.")

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        print("bro its zero...")
        return None
    return num1 / num2

def exponent(num1, num2):
    return num1 ** num2

def square_root(num):
    if num < 0:
        print("Error: Cannot calculate the square root of a negative number.")
        return None
    return math.sqrt(num)

def logarithm(num, base):
    if num <= 0 or base <= 0 or base == 1:
        print("Error: Invalid input for logarithm. Number and base must be positive, and base cannot be 1.")
        return None
    return math.log(num, base)

def display_menu():
    print("\n--- Calculator Menu ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exponentiation (**)")
    print("6. Square Root (sqrt)")
    print("7. Logarithm (log_base)")
    print("8. Exit")
    print("-----------------------------------")

def get_operation_choice():
    while True:
        choice = input("Enter your choice (1-8): ").strip()
        if choice in ('1', '2', '3', '4', '5', '6', '7', '8'):
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")

def perform_calculation(choice):
    if choice == '8':
        print("Exiting calculator. Goodbye!")
        return False

    num1 = get_number_input("Enter the first number: ")
    if num1 is None: return True

    num2 = None
    if choice not in ('6'):
        num2 = get_number_input("Enter the second number: ")
        if num2 is None: return True

    result = None
    operation_symbol = ""

    if choice == '1':
        result = add(num1, num2)
        operation_symbol = "+"

    elif choice == '2':
        result = subtract(num1, num2)
        operation_symbol = "-"

    elif choice == '3':
        result = multiply(num1, num2)
        operation_symbol = "*"

    elif choice == '4':
        result = divide(num1, num2)
        operation_symbol = "/"

    elif choice == '5':
        result = exponent(num1, num2)
        operation_symbol = "**"

    elif choice == '6':
        result = square_root(num1)
        operation_symbol = "sqrt"

    elif choice == '7':
        base = get_number_input("Enter the base for the logarithm: ")
        if base is None: return True
        result = logarithm(num1, base)
        operation_symbol = f"log_{base}"

    if result is not None:
        if choice == '6':
            print(f"sqrt({num1}) = {result}")
        elif choice == '7':
            print(f"log_{base}({num1}) = {result}")
        else:
            print(f"{num1} {operation_symbol} {num2} = {result}")
    return True

def main():
    running = True
    while running:
        display_menu()
        choice = get_operation_choice()
        running = perform_calculation(choice)

if __name__ == "__main__":
    main()











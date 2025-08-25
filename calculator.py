def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")

def get_operation():
    operations = ['+', '-', '*', '/']
    print("Choose operation: + (add), - (subtract), * (multiply), / (divide)")
    while True:
        op = input("Enter operation: ").strip()
        if op in operations:
            return op
        else:
            print("Invalid operation! Choose from +, -, *, /.")

def calculate(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            return "Error: Division by zero!"
        return num1 / num2

def main():
    print("=== Simple Calculator ===")
    while True:
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        operation = get_operation()
        result = calculate(num1, num2, operation)
        print(f"Result: {num1} {operation} {num2} = {result}")

        choice = input("Do you want to continue? (y to continue / q to quit): ").strip().lower()
        if choice == 'q':
            print("Turning off!")
            break

if __name__ == "__main__":
    main()
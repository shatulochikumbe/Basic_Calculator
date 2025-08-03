def calculator():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter operation (+, -, *, /): ").strip()

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero is undefined.")
                return
        else:
            print(f"Error: '{operation}' is not a valid operation.")
            return

        print(f"{num1} {operation} {num2} = {result}")

    except ValueError:
        print("Error: Please enter valid numeric values.")

if __name__ == "__main__":
    calculator()